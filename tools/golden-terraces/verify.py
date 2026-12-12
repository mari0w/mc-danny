from build import pathset, ed, A, L, steps, around, fields, water, grade, edited, extra, st
from collections import deque

floor = {}
for x, z in pathset:
    y = pathset[x, z]
    if all(ed.get((x, y + j, z), A) in [A, L] for j in (1, 2)):
        floor[x, z] = y
dirs = dict(east=(1, 0), west=(-1, 0), south=(0, 1), north=(0, -1))


def reach(s):
    q = deque([s])
    seen = {s}
    while q:
        a = q.popleft()
        for b in around(*a):
            if b not in floor or b in seen:
                continue
            if floor[b] != floor[a]:
                lo, hi = sorted([a, b], key=floor.get)
                if floor[hi] - floor[lo] != 1 or dirs.get(steps.get(hi)) != (
                    hi[0] - lo[0],
                    hi[1] - lo[1],
                ):
                    continue
            q.append(b)
            seen.add(b)
    return seen


seen = reach((42, 15))

assert len(edited) == 15706
assert len(water) == 128
assert sum(m.startswith("summon ") for m in extra) == 25
assert {
    (98, 80),
    (101, 47),
    (88, 76),
    (84, 76),
    (42, 15),
    (45, 51),
    (81, 100),
    (115, 23),
    (87, 10),
} <= seen
assert sum(p not in water for p in fields) == 4085
for (x, z), h in fields.items():
    if (x, z) not in water:
        assert any(grade[a, b] == h and max(abs(x - a), abs(z - b)) <= 4 for a, b in water)
# Compare the generated patch to the actual world embedded in this checkout.
st.region = (st.repo / st.region_file).read_bytes()
st.chunk.cache_clear()
st.section.cache_clear()
for x, y, z, m in edited:
    assert st.block(x, y, z) == m.split("[")[0], (x, y, z, m, st.block(x, y, z))
print("OK: village links, pier, stairs, mill, irrigation and saved block types")

# Every frame schedules the next frame once. Reload clears all old schedules.
import json
from zipfile import ZipFile

pack = st.repo / "datapacks/golden_terraces/data/harvest/function"
load = (pack / "load.mcfunction").read_text().splitlines()
assert len(load) == 17 and load[-1] == "schedule function harvest:rotor0 1t replace"
for j in range(16):
    assert f"schedule clear harvest:rotor{j}" in load
    schedule, turn = (pack / f"rotor{j}.mcfunction").read_text().splitlines()
    assert schedule == f"schedule function harvest:rotor{(j+1)%16} 20t replace"
    assert "tag=golden_mill_sails,limit=1" in turn and "distance=..145" in turn
with ZipFile(st.repo / "resourcepacks/resources.zip") as z:
    from art import models, paint

    assert z.read("assets/harvest/textures/item/enamel.png") == paint()
    for name, m in models.items():
        path = f"assets/harvest/models/item/{name}.json"
        assert json.loads(z.read(path))["elements"] == m.parts
        assert (
            json.loads(z.read(f"assets/harvest/items/{name}.json"))["model"]["model"]
            == f"harvest:item/{name}"
        )
print("OK: asset references, models, texture, schedule and reload")
