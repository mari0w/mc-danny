"""Read-only checks on a staged release or the checked-in world."""

import sys, io, subprocess, math, json, zlib, gzip, tempfile
from pathlib import Path
from collections import Counter, defaultdict
from zipfile import ZipFile
import build as b
from terrain import repo, base, nbt
from animate import STEPS, frame
from check import walk, sight
from models import assets, species

target = Path(sys.argv[1]) if len(sys.argv) > 1 else repo


def old(p):
    return subprocess.check_output(["git", "-C", str(repo), "show", base + ":" + p])


def chunks(buf):
    for i in range(1024):
        off = int.from_bytes(buf[4 * i : 4 * i + 3], "big") * 4096
        if not off:
            continue
        n = int.from_bytes(buf[off : off + 4], "big")
        assert 1 < n < 4096 * buf[4 * i + 3] and buf[off + 4] == 2
        yield i, buf[off + 5 : off + 4 + n]


def decode(buf):
    return nbt.read(zlib.decompress(buf))[1]


def props(tag):
    if isinstance(tag, str):
        return tag, {}
    if "" in tag:
        return tag[""][1], {}
    return tag["id"][1], {k: v[1] for k, v in tag.get("properties", (10, {}))[1].items()}


def packcheck():
    name = "resourcepacks/resources.zip"
    with ZipFile(target / name) as z, ZipFile(io.BytesIO(old(name))) as prev:
        assert z.testzip() == None
        assert len(z.namelist()) == len(set(z.namelist()))
        for k in prev.namelist():
            assert z.read(k) == prev.read(k)
        for k, data in assets():
            assert z.read("assets/shanhai/" + k) == data, k
        for s in species:
            for j in range(4):
                r = json.loads(z.read(f"assets/shanhai/items/{s}_{j}.json"))["model"]["model"]
                geo = json.loads(z.read("assets/" + r.replace(":", "/models/") + ".json"))
                assert geo["elements"]
                assert (
                    "assets/" + geo["textures"]["coat"].replace(":", "/textures/") + ".png" in z.namelist()
                )
    level = nbt.read(gzip.decompress((target / "level.dat").read_bytes()))[1]
    enabled = level["Data"][1]["DataPacks"][1]["Enabled"][1][1]
    assert enabled.pop() == "file/Shanhai-Data.zip"
    assert level == nbt.read(gzip.decompress(old("level.dat")))[1]
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "data.zip"
        b.pack(b.anchors, f)
        with ZipFile(f) as expect, ZipFile(target / "datapacks/Shanhai-Data.zip") as z:
            assert z.namelist() == expect.namelist()
            for k in z.namelist():
                assert z.read(k) == expect.read(k)
            for j in range(STEPS):
                active = z.read(f"data/shanhai/function/active/{j}.mcfunction").decode()
                assert active.count("run data merge entity @s") == len(b.anchors)
                assert all("if entity @a[distance=..58]" in l for l in active.splitlines())
            assert not any(
                v in z.read(k)
                for k in z.namelist()
                for v in (b"summon ", b"setblock ", b"kill ", b"forceload ")
            )


def regioncheck(records):
    res = defaultdict(list)
    displays = {}
    diff = 0
    for x, y, z, t in records:
        res[(z // 512, x // 16 % 32 + 32 * (z // 16 % 32))].append((x, y, z, t))
    for r in (8, 9):
        for folder in ("region", "entities"):
            name = f"dimensions/minecraft/overworld/{folder}/r.10.{r}.mca"
            same = dict(chunks(old(name)))
            new = dict(chunks((target / name).read_bytes()))
            assert same.keys() <= new.keys()
            for i, raw in new.items():
                if raw == same.get(i):
                    if folder == "region":
                        assert (r, i) not in res
                    continue
                prev = decode(same[i]) if i in same else {}
                chunk = decode(raw)
                if folder == "region":
                    assert (r, i) in res
                    for k in ("block_entities", "InhabitedTime", "structures"):
                        assert chunk[k] == prev[k]
                    sec = {
                        q["Y"][1]: q["block_states"][1]
                        for q in chunk["sections"][1][1]
                        if "block_states" in q
                    }
                    for x, y, z, m in res[r, i]:
                        s = sec[y // 16]
                        pal = s["palette"][1][1]
                        bits = max(4, (len(pal) - 1).bit_length())
                        j, k = divmod(y % 16 * 256 + z % 16 * 16 + x % 16, 64 // bits)
                        v = (
                            pal[0]
                            if len(pal) == 1
                            else pal[(s["data"][1][j] >> (k * bits)) & ((1 << bits) - 1)]
                        )
                        key, properties = props(v)
                        assert key == "minecraft:" + m.split("[")[0], (x, y, z, m, v)
                        if "[" in m:
                            for item in m.split("[")[1][:-1].split(","):
                                k, exp = item.split("=")
                                if not properties and k == "facing" and exp == "north":
                                    continue  # Default state, stored as an unqualified block ID
                                assert properties.get(k) == exp, (k, exp, v, x, y, z)
                        diff += 1
                else:
                    before = {tuple(e["UUID"][1]): e for e in prev.get("Entities", (9, (10, [])))[1][1]}
                    for e in chunk["Entities"][1][1]:
                        uid = tuple(e["UUID"][1])
                        tags = e.get("Tags", (9, (8, [])))[1][1]
                        if "shanhai" not in tags:
                            orig = before.pop(uid)
                            assert e["Pos"][1][1][::2] == orig["Pos"][1][1][::2]
                            e["Pos"] = orig["Pos"]
                            assert e == orig
                        else:
                            assert uid not in displays
                            displays[uid] = (e, tags)
                    assert not before
    assert diff == len(records)
    assert len(displays) == len(b.extra)
    animals = {
        next(t for t in tags if t.startswith("sh_w")): e
        for e, tags in displays.values()
        if "sh_animal" in tags
    }
    assert len(animals) == len(b.anchors) == sum(p["num"] for p in b.D)
    labels = Counter(ent["text"][1]["text"][1] for ent, tags in displays.values() if "sh_sign" in tags)
    for s, pen in zip(species, b.D):
        label = f'{pen["name"]}  ·  {pen["num"]} 只'
        if s == "otter":
            label += "  ·  水下观察廊"
        assert labels[label] == 1, label
    perches = {
        tuple(e["Pos"][1][1]): e["transformation"][1]["scale"][1][1][1]
        for e, _ in displays.values()
        if e["id"][1] == "minecraft:item_display"
        and e["item"][1]["components"][1]["minecraft:item_model"][1] == "shanhai:perch"
    }
    assert len(perches) == sum(p["num"] for s, p in zip(species, b.D) if s in ("parrot", "toucan"))
    for i, (s, x, y, z, angle, d) in enumerate(b.anchors):
        ent = animals["sh_w" + str(i)]
        assert math.dist(ent["Pos"][1][1], (x, y, z)) < 0.01
        assert ent["item"][1]["components"][1]["minecraft:item_model"][1].startswith("shanhai:" + s + "_")
        if s in ("parrot", "toucan"):
            floor = b.pads[species.index(s)][0] + 1
            assert abs(floor + 1.77 * perches[x, floor, z] / b.models["perch"].scale - y) < 0.001
        for j in range(STEPS):
            u, v, w, *_ = frame(s, j, i, d)
            if s == "penguin" and d == 0:
                assert (u, v, w) == (0, 0, 0)
            for k in (-1, 1):
                a = math.radians(k * angle)
                xx = int(x - b.X + u * math.cos(a) + w * math.sin(a))
                zz = int(z - b.Z + w * math.cos(a) - u * math.sin(a))
                assert b.masks[species.index(s)][xx, zz], (s, xx, zz)
    group_clearance()
    print("Checked", diff, "blocks and", len(displays), "displays including", len(animals), "animals.")


def group_clearance():
    # Maximum horizontal motion of each anchor, even if adjacent groups pause at different times.
    def travel(i):
        s, *_, d = b.anchors[i]
        return max(math.hypot(u, w) for u, _, w, *_ in (frame(s, k, i, d) for k in range(STEPS)))

    initial = sum(len(poses) for _, poses in b.pads)
    clear = {"air", "short_grass", "light", "dandelion", "oxeye_daisy"}
    for i in range(initial, len(b.anchors)):
        a = b.anchors[i]
        s, x, y, z, angle, dist = a
        cx, cz = x - b.X, z - b.Z
        g = b.pads[species.index(s)][0]
        water = s in ("otter", "flamingo") or (s == "penguin" and dist > 0)
        assert any(math.dist(p, (cx, cz)) < 29 and not sight(a, p) for p in b.paths), (s, i)
        for j, (other, u, _, w, *_) in enumerate(b.anchors[:i]):
            if s == other:
                assert math.hypot(x - u, z - w) > travel(i) + travel(j) + 1.65, (s, i, j)
        # Sample the space around the moving body, including both signs of the display rotation.
        radius = {"penguin": 0.39, "otter": 1, "capybara": 0.86}.get(s, 0.75)
        for k in range(STEPS):
            u, _, w, *_ = frame(s, k, i, dist)
            for yaw in (angle, -angle, 180 + angle, 180 - angle):
                t = math.radians(yaw)
                x0 = cx + u * math.cos(t) + w * math.sin(t)
                z0 = cz + w * math.cos(t) - u * math.sin(t)
                for j in range(16):
                    xx = int(x0 + radius * math.cos(j * math.pi / 8))
                    zz = int(z0 + radius * math.sin(j * math.pi / 8))
                    assert b.masks[species.index(s)][xx, zz]
                    floor = b.get(xx, g, zz)
                    if water:
                        assert floor == "water", (s, xx, zz)
                    else:
                        assert floor in {"grass_block", "sand", "coarse_dirt", "moss_block", "snow_block"}
                    for h in range(g + 1, max(g + 3, math.ceil(y + 1.5))):
                        assert b.get(xx, h, zz).split("[")[0] in clear, (s, xx, h, zz)


if __name__ == "__main__":
    changes = b.make()
    walk()
    packcheck()
    regioncheck(changes)
