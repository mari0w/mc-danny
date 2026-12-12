"""Build a disposable preview on a checked copy. The runtime does not rebuild terrain."""

from layout import np, paths, mask, C, ground, block
from art import models
from math import hypot
import json, random
from pathlib import Path
import st

X, Z = 5000, 4800


def pos(x, y, z):
    return f"{x+X} {y} {z+Z}"


def raw(x, y, z):
    return st.block(x + X, y, z + Z)


def height(x, z):
    return int(ground[z + 6, x + 10])


def locs(mask0):
    return {(int(i) - 10, int(j) - 6) for j, i in zip(*np.where(mask0))}


rng = random.Random(5378)
ed = {}
extra = []


def setb(x, y, z, m):
    ed[x, y, z] = m


def box(x, y, z, u, v, t, m):
    for i in range(x, u + 1):
        for j in range(y, v + 1):
            for k in range(z, t + 1):
                setb(i, j, k, m)


def place(m, x, y, z, angle=0):
    sc = models[m].scale
    t = "golden_mill_sails" if m == "sails" else "harvest_" + m
    extra.append(
        "summon item_display "
        + pos(x, y, z)
        + ' {Tags:["golden_farm","'
        + t
        + '"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"harvest:'
        + m
        + '"}},item_display:"none",view_range:3.6f,Rotation:['
        + str(angle + 180)
        + "f,0f],transformation:{translation:[0f,0f,0f],scale:["
        + ",".join([str(sc) + "f"] * 3)
        + "],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}"
    )


A = "air"
B = "grass_block"
F = "farmland[moisture=7]"
W = "stripped_spruce_log"
P = "spruce_planks"
O = "oak_planks"
Q = "smooth_sandstone"
L = "light[level=13]"
pathset = {}
steps = {}
fields = {}
grade = {}
kind = {}


def paved(x, z, h, face=None):
    if block[z + 6, x + 10] == "dirt_path":
        return
    pathset[x, z] = h
    if face:
        steps[x, z] = face
    else:
        steps.pop((x, z), None)


for j, route in enumerate(paths):
    cells = locs(mask(route, 3.15 if j == 0 else 2.34))
    for x, z in sorted(cells):
        if j == 0:
            h = (
                63
                + sum(z >= a for a in [29, 30, 39, 40, 64, 65])
                + sum(x >= a for a in [74, 75])
                - (x >= 98)
            )
            face = (
                "south"
                if z in [29, 30, 39, 40, 64, 65]
                else "east" if x in [74, 75] else "west" if x == 97 else None
            )
        elif j == 1:
            lift = [77, 83, 89, 95, 101, 105, 109]
            h = 63 + sum(x >= a for a in lift) if z <= 32 else 70
            face = "east" if x in lift and z <= 32 else None
        else:
            lift = [31, 38, 46, 51, 64, 71, 78, 84]
            h = 63 + sum(x >= a for a in lift) if z > 64 else 63
            face = "east" if x in lift and z > 64 else None
        paved(x, z, h, face)
for x in range(77, 98):
    for z in range(70, 90):
        if (x - 87) ** 2 / 100 + (z - 81) ** 2 / 56 <= 1 or (x - 88) ** 2 + (z - 76) ** 2 < 32:
            if x != 97:
                paved(x, z, 71)
for x in range(96, 99):
    for z in range(79, 83):
        paved(x, z, 70 if x == 98 else 71, "west" if x == 97 else None)
for z in range(13, 22):
    for x in range(38 if z <= 16 else 41, 47 if z <= 16 else 44):
        paved(x, z, 63)
for x, z in sorted(locs(C > 0)):
    if (x, z) not in pathset:
        fields[x, z] = 61 + 2 * int(C[z + 6, x + 10])


def around(x, z):
    return [(x - 1, z), (x + 1, z), (x, z - 1), (x, z + 1)]


# Firm turf borders keep irrigation enclosed, and cap the retaining walls.
grade.update(fields)
grade.update(pathset)
rim = {}
for (x, z), h in sorted(grade.items()):
    for i, k in around(x, z):
        if (i, k) in grade or block[k + 6, i + 10] not in (
            "grass_block",
            "dandelion",
            "poppy",
            "cornflower",
            "oxeye_daisy",
            "azure_bluet",
            "allium",
        ):
            continue
        if height(i, k) < 62 or height(i, k) > 73:
            continue
        rim[i, k] = max(rim.get((i, k), 0), h)
grade.update(rim)
# Place covered source blocks on each terrace. Hydration reaches four cells in both axes.
water = set()
for h in [63, 65, 67, 69, 71]:
    zone = {p for p, v in fields.items() if v == h}
    allowed = {
        p
        for p, v in grade.items()
        if v == h
        and p not in pathset
        and all(grade.get(n, 0) >= h and n not in steps for n in around(*p))
    }
    cover = {
        p: {(p[0] + a, p[1] + b) for a in range(-4, 5) for b in range(-4, 5)} & zone for p in allowed
    }
    left = zone.copy()
    while left:
        p = max(allowed, key=lambda p: (len(cover[p] & left), p not in fields, -p[0], -p[1]))
        if not cover[p] & left:
            print("isolated corners", sorted(left))
            for v in left:
                rim[v] = fields.pop(v)
            break
        water.add(p)
        left -= cover[p]
for p, h in sorted(grade.items()):
    x, z = p
    g = height(x, z)
    assert g >= 62 and g <= 74, (p, g)
    low = min([grade.get(n, height(*n)) for n in around(x, z)] + [h - 1])
    if block[z + 6, x + 10] == "water":
        continue
    for y in range(min(g + 1, h - 1), h):
        if raw(x, y, z) in (
            "air",
            "tall_grass",
            "short_grass",
            "grass_block",
            "fern",
            "poppy",
            "dandelion",
        ):
            setb(x, y, z, "dirt")
    for y in range(max(h - 3, low + 1), h):
        if raw(x, y, z) in (
            "air",
            "dirt",
            "grass_block",
            "short_grass",
            "tall_grass",
            "stone",
            "dandelion",
            "poppy",
            "fern",
        ):
            setb(
                x,
                y,
                z,
                rng.choice(
                    ["andesite", "cobblestone", "mossy_cobblestone", "stone_bricks", "dirt", "dirt"]
                ),
            )
    box(x, h + 1, z, x, max(h + 2, g + 2), z, A)
    if p in water:
        setb(x, h, z, "oak_slab[type=top,waterlogged=true]")
        setb(x, h + 1, z, "yellow_carpet" if p in fields else "moss_carpet")
    elif p in fields:
        setb(x, h, z, F)
        setb(x, h + 1, z, "wheat[age=7]")
    elif p in pathset:
        if p in steps:
            m = "andesite_stairs[facing=" + steps[p] + "]"
        else:
            m = rng.choice(["dirt_path"] * 6 + ["coarse_dirt", "packed_mud", "dirt_path", "dirt_path"])
        setb(x, h, z, m)
    else:
        setb(x, h, z, B)
        if rng.random() < 0.26:
            setb(
                x,
                h + 1,
                z,
                rng.choice(["short_grass"] * 6 + ["poppy", "oxeye_daisy", "cornflower", "dandelion"]),
            )
# Lake platform and access paths
for z in range(13, 22):
    for x in range(38 if z <= 16 else 41, 47 if z <= 16 else 44):
        setb(x, 63, z, O if x not in [38, 46] and z != 13 else P)
for x in (38, 46):
    for z in (13, 16):
        y = 62
        while raw(x, y, z) in ["water", "seagrass", "tall_seagrass"]:
            setb(x, y, z, W)
            y -= 1
        box(x, 63, z, x, 64, z, W)
        setb(x, 65, z, "lantern")
    for z in [14, 15]:
        setb(x, 64, z, "spruce_fence[north=true,south=true]")
for x in [39, 40, 44, 45]:
    setb(x, 64, 16, "spruce_stairs[facing=south]")
for x in (39, 45):
    setb(x, 64, 13, "spruce_fence[east=true,west=true]")
# One post every 13–19 blocks and a pool of warm light.
lamps = []
for j, a in enumerate(paths):
    length = np.r_[0, np.cumsum(np.linalg.norm(a[1:] - a[:-1], axis=1))]
    for k, d in enumerate(np.arange(10, length[-1] - 3, 15 if j == 0 else 20)):
        x, z = a[np.argmin(abs(length - d))]
        opts = [
            p
            for p in rim
            if p not in water
            and 1.5 < hypot(x - p[0], z - p[1]) < 3.6
            and hypot(p[0] - 87, p[1] - 80) > 11
            and p[1] > 17
            and all(hypot(p[0] - i, p[1] - t) > 8 for i, t in lamps)
        ]
        if not opts:
            continue
        u, v = min(opts, key=lambda p: (abs(hypot(x - p[0], z - p[1]) - 2.55), p))
        lamps.append((u, v))
        y = grade[u, v] + 1
        setb(u, y, v, "barrier")
        setb(u, y + 1, v, L)
        place("lamp", u + 0.5, y, v + 0.5)
for x, z, yaw in [(29, 59, 135), (66, 48, 120), (90, 24, 90), (63, 85, 160)]:
    x, z = min((p for p in fields if p not in water), key=lambda p: hypot(x - p[0], z - p[1]))
    h = fields.pop((x, z))
    setb(x, h, z, "hay_block")
    setb(x, h + 1, z, "barrier")
    place("straw", x + 0.5, h + 1, z + 0.5, yaw)
# Hollow mill. The masonry steps in twice; the lower doorway remains three blocks tall.
for y in range(71, 87):
    r = 4.48 if y <= 76 else 3.93 if y <= 81 else 3.35
    for i in range(-4, 5):
        for j in range(-4, 5):
            d = hypot(i, j)
            if d > r:
                continue
            x, z = 88 + i, 76 + j
            wall = any(hypot(u, v) > r for u, v in around(i, j))
            m = A
            if y == 71:
                m = "stone_bricks" if wall else O
            elif y == 86:
                m = P
            elif wall:
                m = "white_concrete"
                if y == 72:
                    m = "stone_bricks"
                if y in (76, 81, 85):
                    m = P
                if abs(i) == abs(j):
                    m = W
                if (i == 0 or j == 0) and y in (74, 75, 78, 79, 83, 84):
                    m = "light_blue_stained_glass"
                if i == -4 and abs(j) <= 1 and y <= 75:
                    m = A if j == 0 and y < 75 else W
            setb(x, y, z, m)
for x, z in [(86, 74), (86, 78), (90, 78), (90, 74)]:
    box(x, 72, z, x, 75, z, W)
for z in [75, 77]:
    setb(83, 72, z, "stone_brick_wall")
    setb(83, 73, z, "lantern")
box(83, 75, 74, 83, 75, 78, "spruce_stairs[facing=east]")
for z in [75, 76, 77]:
    setb(91, 72, z, "barrel[facing=west]")
for z, item in [(75, "wheat_seeds 64"), (76, "iron_hoe"), (77, "bread 12")]:
    extra.append("item replace block " + pos(91, 72, z) + " container.0 with " + item)
setb(91, 73, 76, "lantern")
setb(88, 72, 73, "crafting_table")
setb(88, 73, 73, "grindstone")
setb(87, 72, 73, "hay_block")
setb(89, 72, 73, "hay_block")
box(87, 72, 79, 89, 72, 79, "spruce_slab[type=top]")
setb(89, 73, 79, "potted_poppy")
for y in (76, 81):
    box(86, y, 76, 90, y, 76, "stripped_spruce_log[axis=x]")
    setb(88, y - 1, 76, "lantern[hanging=true]")
place("cap", 88.5, 87, 76.5)
place("sails", 84.3, 85, 72.7, 132)
place("cart", 91.5, 72, 84.5, 0)
for x, z in [(83, 84), (84, 84), (84, 85), (94, 79), (93, 79)]:
    setb(x, 72, z, "hay_block")
setb(84, 73, 84, "hay_block")
setb(83, 73, 84, "lantern")
from collections import Counter

edited = [
    (x + X, y, z + Z, m)
    for (x, y, z), m in sorted(ed.items(), key=lambda kv: kv[0][1])
    if raw(x, y, z) != m
]
print(
    len(edited),
    "edits",
    len(water),
    "water",
    len(lamps),
    "lamps",
    Counter(y for (x, y, z, m) in edited if m.startswith("wheat")),
)
print("original", Counter(raw(x - X, y, z - Z) for x, y, z, m in edited))

if __name__ == "__main__":
    # Export only. Do not install this function or rebuild on world load.
    cmds = [f"setblock {x} {y} {z} {m} strict" for x, y, z, m in edited] + extra
    Path("preview.mcfunction").write_text("\n".join(cmds) + "\n")
    Path("changes.json").write_text(json.dumps(edited))
