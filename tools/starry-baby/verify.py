"""Read-only regression checks on the actual saved sculpture."""

from build import edits, blocks, displays, installer, objects, st, school_site, X, Z
from look import load, repo, region, before
from zipfile import ZipFile
import json, subprocess, zlib, nbt
from io import BytesIO
from collections import deque

assert len(edits) == 586 and len(displays) == 4
assert len(installer()["apply"]) >= len(edits) + 5
load((repo / region).read_bytes())
for x, y, z, new in edits:
    assert st.block(x, y, z) == new.split("[")[0], (x, y, z, new)

# Compare the original school area, including every block touched in the first edition.
assert len(list(school_site())) == 603
for x, y, z, _, original in school_site():
    assert st.block(x, y, z) == original.split("[")[0], (x, y, z)
# Test the four-wide approaches in both directions, including a complete loop.
tiles = {"smooth_quartz", "smooth_sandstone", "cut_sandstone", "smooth_sandstone_stairs"}
pavement = {}
for x in range(X - 12, X + 9):
    for z in range(Z - 8, Z + 17):
        for y in (70, 71):
            if st.block(x, y, z) in tiles and all(
                st.block(x, y + i, z) in ("air", "light") for i in (1, 2)
            ):
                pavement[x, z] = y


def reach(start):
    q = deque([start])
    seen = {start}
    while q:
        x, z = q.popleft()
        for p in [(x + 1, z), (x - 1, z), (x, z + 1), (x, z - 1)]:
            if p in seen or p not in pavement:
                continue
            if pavement[p] != pavement[x, z]:
                lo, hi = sorted([(x, z), p], key=pavement.get)
                face = {(1, 0): "east", (0, -1): "north"}.get((hi[0] - lo[0], hi[1] - lo[1]))
                if (
                    not face
                    or blocks.get((hi[0], 71, hi[1])) != f"smooth_sandstone_stairs[facing={face}]"
                ):
                    continue
            q.append(p)
            seen.add(p)
    return seen


seen = reach((X + 1, Z + 16))
assert {(X + i, Z + 16) for i in range(4)} <= seen
assert {(X - 12, Z + i) for i in [5, 6, 7]} <= seen
assert (X - 11, Z + 4) in seen
for i in range(-4, 5):
    for side in [-5, 5]:
        assert (X + i, Z + side) in seen and (X + side, Z + i) in seen
for u in [-4, 4]:
    for v in [-4, 4]:
        assert (X + u, Z + v) in seen
print("Restored school site, both approaches and loop verified")


def prev(path):
    return subprocess.check_output(["git", "-C", str(repo), "show", before + ":" + path])


def entities(data):
    result = {}
    for i in range(0, 4096, 4):
        start = int.from_bytes(data[i : i + 3], "big") * 4096
        if not start:
            continue
        size = int.from_bytes(data[start : start + 4], "big")
        assert data[start + 4] == 2
        for e in nbt.read(zlib.decompress(data[start + 5 : start + 4 + size]))[1]["Entities"][1][1]:
            key = tuple(e["UUID"][1])
            assert key not in result
            result[key] = e
    return result


path = region.replace("/region/", "/entities/")
original = entities(prev(path))
after = entities((repo / path).read_bytes())
with_zoo = (repo / "datapacks/Shanhai-Data.zip").is_file()
# The zoo shares this region. Check the three elevation changes separately
# from the pig that moved out of the planter at the carousel.
grading = {
    "minecraft:chicken": (3, "light_gray_stained_glass"),
    "minecraft:item": (3, "light_gray_stained_glass"),
    "minecraft:sheep": (-2, "smooth_sandstone"),
} if with_zoo else {}
moved_pigs = 0
for key, ent in original.items():
    if ent == after[key]:
        continue
    assert {**ent, "Pos": after[key]["Pos"]} == after[key]
    old_pos = ent["Pos"][1][1]
    new_pos = after[key]["Pos"][1][1]
    if ent["id"][1] == "minecraft:pig":
        assert list(map(int, old_pos)) == [5214, 71, 4712]
        assert new_pos == [5208.5, 71.0, 4706.5]
        moved_pigs += 1
    else:
        dy, floor = grading.pop(ent["id"][1])
        assert new_pos == [old_pos[0], old_pos[1] + dy, old_pos[2]]
        x, y, z = map(int, new_pos)
        assert st.block(x, y - 1, z) == floor
        assert all(st.block(x, y + i, z) == "air" for i in (0, 1))
assert not grading and moved_pigs == 1
added, zoo = [], []
for key, ent in after.items():
    if key in original:
        continue
    tags = ent.get("Tags", (9, (8, [])))[1][1]
    if "shanhai" in tags:
        assert "starry_baby" not in tags
        assert ent["id"][1] in ("minecraft:item_display", "minecraft:text_display")
        zoo.append(ent)
    else:
        added.append(ent)
assert len(zoo) == (107 if with_zoo else 0)
assert len(added) == 4 and all("starry_baby" in e["Tags"][1][1] for e in added)
assert sorted(e["Rotation"][1][1][0] % 360 for e in added) == [90, 180, 212, 270]
assert all(abs(e["Pos"][1][1][2] - Z) <= 12 for e in added)
assert sum(e["Pos"][1][1] == [X + 0.5, 80.5, Z + 0.5] for e in added) == 1
path = "resourcepacks/resources.zip"
with ZipFile(BytesIO(prev(path))) as old, ZipFile(repo / path) as new:
    assert new.testzip() is None
    assert all(new.read(k) == old.read(k) for k in old.namelist())
    assert len(new.namelist()) == len(set(new.namelist()))
    for name, obj in objects.items():
        info = json.loads(new.read("assets/starrybaby/models/item/" + name + ".json"))
        assert info["elements"] == obj.parts
        for tex in info["textures"].values():
            assert "assets/" + tex.replace(":", "/textures/") + ".png" in new.namelist()
print("Verified gate, complete loop, site, assets, four static displays and all existing entities")

# Require both surfaces of adjacent folds to meet. Project the thickness onto the seam.
from math import sin, cos, radians

folds = [p for p in objects["baby"].parts if p["faces"].get("south", {}).get("texture") == "#fall"]
assert len(folds) == 5
for i, p in enumerate(folds):
    w = (p["to"][0] - p["from"][0]) * 6 / 16
    d = (p["to"][2] - p["from"][2]) * 6 / 16
    angle = radians(p["rotation"]["angle"])
    assert w * cos(angle) - d * abs(sin(angle)) > 2.70 / 5
print("Verified overlap at the blanket folds")
