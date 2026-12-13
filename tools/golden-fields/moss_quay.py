import random

import region
from terrain import get, ground

rng = random.Random(7250)
pick = rng.choice
X, Y, Z = 5012, 62, 4798


def ir(a, b):
    return range(a, b + 1)


def world(x, y, d):
    return (X + x, Y + y, Z - d)


def old(p):
    return get(*p)


def ht(x, d):
    return ground(X + x, Z - d) - Y


blocks = {}
decor = []


def put(x, y, d, b):
    assert 0 <= x <= 35 and 0 <= d <= 36, (x, y, d, b)
    blocks[world(x, y, d)] = b


def at(x, y, d):
    p = world(x, y, d)
    return blocks[p] if p in blocks else old(p)


def empty(x, y, d):
    return at(x, y, d) in ("air", "short_grass", "tall_grass", "bush")


def box(a, y, c, b, H, e, m):
    for h in ir(y, H):
        for d in ir(c, e):
            for x in ir(a, b):
                put(x, h, d, m() if callable(m) else m)


def pillar(x, d, y, h, m):
    box(x, y, d, x, h, d, m)


def trim(x, y, d, w, h, dep, b):
    decor.append((X + x + 0.5, Y + y, Z - d + 0.5, w, h, dep, b))


def rock():
    return pick(
        ["stone_bricks"] * 8
        + ["andesite", "mossy_cobblestone", "mossy_stone_bricks", "cracked_stone_bricks", "stone"]
    )


def greenstone():
    return pick(
        ["mossy_stone_bricks"] * 4 + ["stone_bricks"] * 3 + ["mossy_cobblestone", "andesite", "tuff_bricks"]
    )


def wall():
    return pick(
        [
            "calcite",
            "smooth_quartz",
            "smooth_quartz",
            "bone_block",
            "smooth_sandstone",
            "quartz_block",
            "white_terracotta",
        ]
    )


def plank():
    return pick(["spruce_planks"] * 7 + ["oak_planks", "stripped_spruce_wood[axis=x]"])


def moss():
    return pick(
        ["moss_block"] * 7 + ["mossy_cobblestone", "mossy_stone_bricks", "azalea_leaves[persistent=true]"]
    )


def foliage():
    return pick(
        ["oak_leaves[persistent=true]"] * 4
        + ["azalea_leaves[persistent=true]"] * 2
        + ["flowering_azalea_leaves[persistent=true]"]
    )


def stoneedge():
    return pick(["stone_brick"] * 5 + ["mossy_stone_brick", "andesite"])


def slab(b, t="bottom"):
    return b + "_slab[type=" + t + "]"


def stair(b, f, t="bottom"):
    return b + "_stairs[facing=" + f + ",half=" + t + "]"


def panel(b, f):
    return b + "_trapdoor[open=true,facing=" + f + "]"


def fence(axis, b="spruce"):
    return (
        b
        + "_fence["
        + {
            "x": "west=true,east=true",
            "d": "south=true,north=true",
            "n": "north=true",
            "s": "south=true",
            "e": "east=true",
            "w": "west=true",
            "o": "waterlogged=false",
        }[axis]
        + "]"
    )


def lamp(x, y, d, n=0):
    for t in range(n):
        put(x, y - t, d, "iron_chain")
    put(x, y - n, d, "lantern[hanging=true]")


def posts(x, y, d):
    put(x, y, d, "stripped_spruce_log")
    put(x, y + 1, d, "lantern")


def cascade(x, y, d, n):
    for k in range(n):
        if not empty(x, y - k, d):
            break
        put(x, y - k, d, "cave_vines[berries=false]" if k == n - 1 else "cave_vines_plant[berries=false]")


def stems(x, y, d, n, side):
    for k in range(n):
        if not empty(x, y - k, d):
            break
        put(x, y - k, d, "vine[" + side + "=true]")


def door(x, y, d, f):
    for i in [0, 1]:
        hinge = "left" if (i == 1) == (f in ("south", "east")) else "right"
        for k, half in enumerate(["lower", "upper"]):
            put(
                x + (i if f in ["north", "south"] else 0),
                y + k,
                d + (i if f in ["east", "west"] else 0),
                f"spruce_door[half={half},hinge={hinge},facing={f}]",
            )


S = "stripped_spruce_log"
D = "dark_oak_log"
O = "oak_log"


def beam(a, y, c, b, e, t=S):
    box(a, y, c, b, y, e, t + ("[axis=x]" if c == e else "[axis=z]"))


for x in ir(0, 35):
    for d in ir(1, 35):
        if x >= 22 and 25 <= d <= 34:
            for y in ir(2, 13):
                if at(x, y, d).endswith(("_leaves", "_log")):
                    put(x, y, d, "air")
        if (
            (2 <= x <= 22 and 15 <= d <= 31)
            or (1 <= x <= 11 and 9 <= d <= 16)
            or (11 <= x <= 22 and 9 <= d <= 20)
        ):
            for y in ir(1, 13):
                if not empty(x, y, d) or at(x, y, d) != "air":
                    put(x, y, d, "air")


def support(x, d, h, mat=rock, cap=None):
    base = ht(x, d)
    for j in ir(min(base, h), max(h, base) + 2):
        if j > h and at(x, j, d) in ["tall_grass", "short_grass", "bush", "grass_block", "dirt"]:
            put(x, j, d, "air")
    pillar(x, d, min(base if at(x, base, d) == "air" else base + 1, h), h, mat)
    if cap:
        put(x, h, d, cap)


for x in ir(2, 22):
    for d in ir(16 if x <= 12 else 19, 30):
        support(x, d, 5, rock, plank())
for x in ir(3, 10):
    for d in ir(4, 16):
        if d < 9 and not 4 <= x <= 9:
            continue
        for y in ir(-1, 0):
            if at(x, y, d) != "water":
                put(x, y, d, "water")
        for y in ir(1, 4):
            if at(x, y, d) != "air":
                put(x, y, d, "air")
for x in ir(1, 12):
    for d in ir(9, 16):
        put(x, 5, d, plank())
        if x in [1, 2, 10, 11, 12] or d == 16:
            support(x, d, 1, greenstone, "spruce_planks")
        if x in [1, 12] or d == 16:
            pillar(x, d, 2, 4, greenstone)
        if d in (9, 15) and x in (1, 2, 10, 11, 12):
            pillar(x, d, 1, 4, rock if x in (1, 12) else D)
        if d == 9 and 3 <= x <= 9:
            put(x, 4, d, "dark_oak_log[axis=x]")
            if x in (3, 9):
                put(x, 3, d, stair("stone_brick", "west" if x == 3 else "east", "top"))
for x in (1, 12):
    for d in [11, 12, 13]:
        put(x, 3, d, "iron_bars[north=true,south=true]")
for x in (3, 9):
    lamp(x, 4, 13)
for x in ir(13, 23):
    for d in ir(10, 19):
        if d <= 11 and x == 13:
            continue
        support(x, d, 5, greenstone, plank() if x < 21 else rock())
for x in ir(16, 20):
    for d in ir(0, 5):
        put(x, 1, d, plank())
for x in ir(10, 16):
    for d in ir(6, 8):
        put(x, 1, d, plank())
for d in ir(6, 9):
    for x in ir(16, 20):
        y = d - 4
        pillar(x, d, 1, y - 1, "spruce_planks")
        put(x, y, d, stair("spruce", "north") if 16 < x < 20 else "stripped_spruce_log")
        if x in (16, 20):
            put(x, y + 1, d, fence("d"))
for x in (16, 20):
    for d in [0, 5, 9]:
        pillar(x, d, ht(x, d) + 1, 2 if d != 9 else 6, "spruce_log")
        if d in (5, 9):
            put(x, (3 if d == 5 else 7), d, "lantern")
    put(x, 2, 1, fence("d"))
    put(x, 2, 4, fence("d"))
for x in [10, 13]:
    pillar(x, 6, ht(x, 6) + 1, 2, D)
    put(x, 3, 6, "lantern")
for x in [11, 12, 14, 15]:
    put(x, 2, 6, fence("x"))
for x in ir(13, 15):
    put(x, 6, 12, fence("x"))
for x in [15, 21]:
    for d in ir(10, 15):
        if x == 15 and d in (13, 14):
            continue
        put(x, 6, d, fence("d"))
    posts(x, 6, 10)
    posts(x, 6, 15)
for x in ir(13, 15):
    for d in ir(13, 15):
        put(x, 5, d, plank())
for x in (1, 12):
    for d in (9, 15):
        pillar(x, d, 5, 10, D)
        put(x, 6, d, "stone_bricks")
        put(x, 9, d, S)
for d in (9, 15):
    for x in ir(2, 11):
        if d == 9:
            put(x, 6, d, fence("x", "oak"))
        put(x, 10, d, "spruce_log[axis=x]")
        if x in (2, 11):
            put(x, 9, d, stair("spruce", "west" if x == 2 else "east", "top"))
for x in (1, 12):
    for d in ir(10, 14):
        put(x, 10, d, "spruce_log[axis=z]")
        if not (x == 12 and d >= 13):
            put(x, 6, d, fence("d", "oak"))
for x in [1, 12]:
    for d in [11, 14]:
        if x == 12 and d == 14:
            continue
        pillar(x, d, 7, 9, "spruce_fence")
for x in [4, 9]:
    lamp(x, 9, 9, 1)
for x in ir(0, 13):
    for d in ir(8, 15):
        outer = x in (0, 13) or d == 8
        put(x, 10, d, slab("spruce", "top") if outer else "spruce_planks")
        if not outer:
            put(x, 11, d, "moss_block" if d >= 11 else "moss_carpet")
            if d >= 11 and rng.random() < 0.36:
                put(x, 12, d, pick(["moss_carpet", "short_grass", "azalea", "flowering_azalea"]))
for x in ir(2, 11):
    if x not in (4, 9) and x in (2, 3, 10, 11):
        put(x, 6, 9, "oak_leaves[persistent=true]")
for x, d in [(1, 10), (12, 10)]:
    pillar(x, d, 1, 3, greenstone)
for x in (1, 11):
    lamp(x, 4, 8) if False else None
    put(x, 5, 8, slab("spruce", "top"))
    lamp(x, 4, 8)
for x in (10, 11):
    for d in (9, 10):
        pillar(x, d, 2, 3, "air")
for x in (10, 11):
    put(x, 4, 9, "spruce_log[axis=x]")
for d in [12, 13, 14]:
    put(11, 2, d, "barrel[facing=west]")
put(11, 3, 13, "lantern")
for x in ir(20, 35):
    for d in ir(4, 33):
        r = ((x - 27) / 8.35) ** 2 + ((d - 20) / 14.65) ** 2
        if r > 1.03 or (x <= 22 and d >= 10) or d >= 32:
            continue
        k = min(10, round(1.25 + 11.15 * (1 - r)))
        if (x >= 24 and x <= 32 and 19 <= d <= 27) or (x < 28 and 16 <= d <= 19):
            k = 10
        if x in (23, 24) and d < 12:
            k = min(5, k)
        if d >= 29:
            k = min(k, max(1, 10 - (d - 28) * 2))
        if x >= 33:
            k = min(k, 8 - (x - 33) * 2)
        if x == 20 and d <= 9:
            continue
        if k <= 0:
            continue
        g = ht(x, d)
        m = max(g, k)
        for y in ir(g + 1, m):
            put(x, y, d, "dirt" if y < m - 2 else greenstone())
        if x >= 24 and 19 <= d <= 27 and k == 10:
            put(x, m, d, "grass_block")
        elif m > g:
            put(
                x, m, d, pick(["grass_block"] * 3 + ["moss_block", "mossy_stone_bricks", "mossy_cobblestone"])
            )
        for y in ir(m + 1, m + 3):
            if at(x, y, d) in ("short_grass", "tall_grass", "bush"):
                put(x, y, d, "air")
        if m > g and k < 10 and rng.random() < 0.48 and not (x <= 26 and d >= 10):
            material = pick(
                [
                    "azalea",
                    "flowering_azalea",
                    "moss_carpet",
                    "azalea_leaves[persistent=true]",
                    "short_grass",
                    "lily_of_the_valley",
                    "pink_tulip",
                    "fern",
                    "white_tulip",
                ]
            )
            if material in [
                "azalea",
                "flowering_azalea",
                "short_grass",
                "lily_of_the_valley",
                "pink_tulip",
                "fern",
                "white_tulip",
            ]:
                put(x, m, d, "grass_block")
            put(x, m + 1, d, material)
for x in ir(23, 25):
    for d in ir(9, 19):
        h = min(10, 5 + max(0, d - 11))
        pillar(x, d, 1, h - 1, greenstone)
        pillar(x, d, h + 1, 11, "air")
        put(x, h, d, stair("spruce", "north") if d in ir(12, 16) else "spruce_planks")
for d in ir(10, 18):
    h = min(10, 5 + max(0, d - 11))
    for x in [22, 26]:
        if d < 12 and x == 22:
            continue
        pillar(x, d, 2, h, greenstone)
        put(x, h, d, S)
        put(x, h + 1, d, fence("d"))
        if d in (12, 17):
            posts(x, h + 1, d)
for x in (20, 21, 22):
    for d in (10, 11):
        put(x, 5, d, "spruce_planks")
        pillar(x, d, 6, 8, "air")
for x in ir(21, 25):
    put(x, 6, 9, fence("x"))
    support(x, 9, 5, greenstone, "spruce_log[axis=x]")
for x in (21, 25):
    posts(x, 6, 9)
for x in ir(23, 32):
    for d in ir(19, 28):
        pillar(x, d, 2, 9, greenstone if x in [23, 32] or d in (19, 28) else "dirt")
        put(x, 10, d, "grass_block")
        pillar(x, d, 11, 12, "air")
        if d == 19 and x >= 26 or d == 28:
            put(x, 11, d, fence("x", "oak"))
        if x == 32:
            put(x, 11, d, fence("d", "oak"))
        if x in (26, 29, 32) and d in (19, 28):
            put(x, 11, d, "stripped_oak_log")
        if d in (19, 28) and x == 32:
            put(x, 12, d, "lantern")
        if d in (22, 23) or x == 24:
            put(x, 10, d, pick(["rooted_dirt", "coarse_dirt", "packed_mud", "oak_planks"]))
for d in ir(19, 28):
    for x in (22, 23):
        put(x, 10, d, "spruce_planks")
for x, d in [(26, 21), (26, 25), (30, 20), (31, 22), (31, 26), (25, 27), (30, 27)]:
    put(x, 11, d, pick(["flowering_azalea", "pink_tulip", "white_tulip", "azalea", "cornflower"]))
for d in [24, 25, 26]:
    put(25, 11, d, stair("spruce", "west"))
    put(26, 11, d, "azalea_leaves[persistent=true]")
for x, d in [(25, 27), (25, 23)]:
    put(x, 11, d, "spruce_trapdoor[open=true,facing=" + ("north" if d == 27 else "south") + "]")
pillar(29, 23, 11, 17, O)
for x, d in [(28, 23), (29, 24), (30, 23), (29, 22)]:
    pillar(x, d, 11, pick([11, 12, 12]), "oak_wood")
for x, d, hgt in [(27, 23, 15), (30, 21, 16), (31, 24, 15), (28, 25, 17), (29, 20, 15)]:
    for i in range(4):
        px, pd = round(29 + (x - 29) * i / 3), round(23 + (d - 23) * i / 3)
        put(px, hgt + i // 2 - 1, pd, "oak_wood")
        put(px, hgt + i // 2, pd, "oak_wood")
for cx, cd, cy, sz in [
    (29, 23, 18.3, 3.6),
    (26.3, 23, 16.8, 2.7),
    (29.5, 20.2, 16.7, 2.95),
    (31.5, 23.7, 17, 2.9),
    (28, 25.1, 17.4, 3),
    (27.4, 21.4, 18.5, 2.25),
]:
    for x in ir(23, 35):
        for d in ir(17, 29):
            for y in ir(14, 21):
                radius = ((x - cx) ** 2 + (d - cd) ** 2 + 1.78 * (y - cy) ** 2) ** 0.5
                if radius < sz + rng.uniform(-0.38, 0.38) and not at(x, y, d).startswith("oak_"):
                    put(
                        x,
                        y,
                        d,
                        pick(
                            ["oak_leaves[persistent=true]"] * 5
                            + ["azalea_leaves[persistent=true]", "birch_leaves[persistent=true]"]
                        ),
                    )
for x, d in [(26, 20), (31, 20), (33, 24), (27, 26)]:
    y = next((i for i in ir(14, 19) if "leaves" in at(x, i, d)), 17)
    put(x, y, d, "oak_wood")
    lamp(x, y - 1, d, 1)
for x, d in [(34, 18), (34, 25), (32, 15), (30, 12), (28, 10), (24, 7), (21, 6), (30, 9)]:
    y = next(
        (
            i
            for i in range(10, 0, -1)
            if not empty(x, i, d)
            and at(x, i, d) not in ("water", "fern", "azalea", "flowering_azalea", "moss_carpet")
        ),
        0,
    )
    put(x, y, d, greenstone())
    put(x, y + 1, d, slab("mossy_stone_brick"))
for x, d in [(22, 5), (23, 5), (25, 6), (26, 6), (28, 7), (30, 9), (31, 10), (2, 7), (1, 8), (13, 5)]:
    if d < 7 and x < 16:
        continue
    if at(x, 0, d) == "water" and empty(x, 1, d):
        support(x, d, 0, "stone", "grass_block")
        if any(at(x + i, 0, d + j) == "water" for i, j in [(1, 0), (-1, 0), (0, 1), (0, -1)]):
            pillar(x, d, 1, pick([1, 2, 3]), "sugar_cane")
for x, d in [
    (1, 3),
    (2, 4),
    (9, 3),
    (11, 1),
    (14, 3),
    (21, 1),
    (23, 3),
    (25, 4),
    (28, 4),
    (28, 6),
    (33, 8),
    (32, 7),
    (34, 12),
    (35, 18),
    (34, 14),
]:
    if at(x, 0, d) == "water" and empty(x, 1, d):
        put(x, 1, d, "lily_pad")
for x in ir(2, 22):
    for d in ir(16 if x <= 12 else 19, 30):
        inside = (3 <= x < 12 and 17 <= d < 30) or (3 <= x < 22 and 20 <= d < 30)
        if not inside:
            for y in ir(6, 15):
                m = rock() if y == 6 else wall()
                if y in (10, 15):
                    m = "spruce_log[axis=" + ("x" if d in [16, 19, 30] else "z") + "]"
                put(x, y, d, m)
        else:
            put(x, 10, d, "oak_planks")
            if (x + d) % 11 == 0:
                put(x, 5, d, "stripped_spruce_wood[axis=x]")
for x, d in [
    (2, 16),
    (2, 23),
    (2, 30),
    (12, 16),
    (12, 19),
    (22, 19),
    (22, 25),
    (22, 30),
    (7, 30),
    (14, 30),
    (19, 30),
]:
    pillar(x, d, 6, 15, "dark_oak_log")
    for y in [6, 11]:
        put(x, y, d, "stone_bricks")
for x in [4, 10]:
    for y in ir(11, 17):
        put(x, y, 16, S)
for x in [14, 19]:
    pillar(x, 19, 6, 15, S)
for x in [7, 13, 19]:
    beam(x, 9, 20, x, 29)
for d in [20, 28]:
    beam(3, 9, d, 21, d)


def window(x, d, f, y, w=3, flowers=True):
    dx, dd = {"south": (0, -1), "north": (0, 1), "west": (-1, 0), "east": (1, 0)}[f]

    def pos(i, j, k):
        return (x + i * abs(dd) + dx * k, y + j, d + i * abs(dx) + dd * k)

    r = w // 2
    for i in ir(-r, r):
        for j in (0, 1):
            put(*pos(i, j, 0), "glass" if i else "light_gray_stained_glass")
        put(
            *pos(i, 2, 1),
            stair("spruce", {"south": "north", "north": "south", "east": "west", "west": "east"}[f]),
        )
        put(*pos(i, -1, 1), "spruce_planks" if flowers else slab("spruce", "top"))
        if flowers:
            put(*pos(i, -1, 2), panel("spruce", f))
            put(
                *pos(i, 0, 1), pick(["azalea", "flowering_azalea", "potted_white_tulip", "potted_pink_tulip"])
            )
    for i in [-r - 1, r + 1]:
        for j in (0, 1):
            put(*pos(i, j, 1), panel("dark_oak", f))
    if dd:
        for i in [-0.53, 0.53] if w > 1 else [0]:
            trim(x + i - 0.065, y, d + dd * 0.62 + 0.06, 0.13, 2, 0.12, "spruce_planks")
        trim(x - w / 2, y + 1.12, d + dd * 0.62 + 0.06, w, 0.12, 0.12, "oak_planks")
    else:
        trim(x + dx * 0.62 - 0.06, y, d + 0.07, 0.12, 2, 0.14, "spruce_planks")
        trim(x + dx * 0.62 - 0.06, y + 1, d + w / 2, 0.12, 0.12, w, "oak_planks")


for y in (7, 12):
    for x in (5, 10, 17):
        window(x, 30, "north", y, 3)
    window(2, 20, "west", y)
    if y == 12:
        window(2, 26, "west", y)
    if y == 12:
        window(22, 27, "east", y, 1, False)
window(7, 16, "south", 13, 3, False)
for x, m in [(6, "potted_red_tulip"), (7, "potted_oxeye_daisy"), (8, "potted_pink_tulip")]:
    put(x, 13, 15, m)
    put(x, 12, 15, "spruce_planks")
    put(x, 12, 14, panel("spruce", "south"))
window(16, 19, "south", 12, 3)
for x in (5, 10):
    window(x, 16, "south", 7, 1, False)
door(7, 6, 16, "south")
door(16, 6, 19, "south")
door(13, 6, 30, "north")
door(22, 11, 22, "east")
for x in (15, 18):
    pillar(x, 18, 6, 8, S)
    put(x, 6, 18, "stone_bricks")
    put(x, 9, 18, stair("dark_oak", "north", "top"))
    put(x, 9, 17, slab("spruce", "top"))
    lamp(x, 8, 17)
for x in [16, 17]:
    put(x, 8, 19, "glass")
    put(x, 9, 18, slab("spruce", "top"))
for x in [20, 21]:
    for y in [7, 8, 12, 13]:
        put(x, y, 19, "glass")
for x in (12, 13, 14, 15):
    for d in ir(31, 35):
        y = 5 if d <= 32 else 4 if d == 33 else 3
        support(x, d, y, rock, stair("stone_brick", "south") if d in (32, 33) else "stone_bricks")
        if x in (12, 15) and d == 31:
            posts(x, y + 1, d)
for x, d in [(4, 15), (11, 15), (13, 17), (15, 20), (21, 18), (23, 21), (23, 24), (12, 31), (15, 31)]:
    y = 14 if x == 23 else 9
    put(x, y, d, slab("spruce", "top"))
    lamp(x, y - 1, d)
for x in ir(13, 22):
    put(x, 10, 18, "spruce_log[axis=x]")
    if x in (13, 21):
        put(x, 9, 18, stair("spruce", "west" if x == 13 else "east", "top"))
for d in ir(19, 30):
    put(23, 10, d, "spruce_log[axis=z]")
    if d not in (22, 23):
        put(23, 11, d, fence("d", "oak"))
for x in ir(13, 21):
    put(x, 15, 18, "spruce_log[axis=x]")
for d in ir(16, 30):
    if d not in [19, 23, 27, 30]:
        continue
    beam(3, 15, d, 11, d)
for x in ir(3, 11):
    for d in ir(17, 29):
        if at(x, 15, d) == "air":
            put(x, 15, d, "spruce_planks")
for x in ir(12, 21):
    for d in ir(20, 29):
        put(x, 15, d, "spruce_planks")


def roofdetail(x, y, d):
    if y < 16 or not empty(x, y + 1, d):
        return
    if rng.random() < 0.44:
        b = pick(
            ["moss_carpet"] * 6
            + [
                "pale_moss_carpet",
                "short_grass",
                "flowering_azalea",
                "azalea",
                "pink_petals[flower_amount=3]",
                "wildflowers[flower_amount=2]",
            ]
        )
        if b not in ("moss_carpet", "pale_moss_carpet"):
            put(x, y, d, "moss_block")
        put(x, y + 1, d, b)


left = [23, 22, 20, 18, 17, 16, 15]
right = [21, 21, 20, 19, 18, 17, 16, 15]
for x in ir(1, 23):
    for d in ir(15, 31):
        k = abs(x - 7)
        l = abs(d - 24)
        h1 = left[k] if k <= 6 else 0
        h2 = right[l] if l <= 7 and x >= 7 else 0
        height = max(h1, h2)
        if not height:
            continue
        tip = d in (15, 31) and h1 >= h2 or x == 23 or (k == 6 and h1 >= h2) or l == 7 and h2 > h1
        if d == 15 and k <= 5 or d == 31 and k <= 5:
            face = 16 if d == 15 else 30
            for y in ir(15, h1 - 1):
                b = S if k in (0, 3) else wall()
                if y == 16:
                    b = "spruce_log[axis=x]"
                put(x, y, face, b)
        if x == 23 and l <= 5:
            for y in ir(15, h2 - 1):
                put(22, y, d, S if l in (0, 3) else wall())
        if tip:
            if h1 >= h2 and k in [1, 2, 3, 4, 5] and d in (15, 31):
                f = "east" if x < 7 else "west"
                for y in ir(left[k + 1], height - 1):
                    put(x, y, d, rock())
                put(x, height, d, stair(stoneedge(), f))
            elif x == 23 and 1 < l <= 6:
                put(x, height - 1, d, rock())
                put(x, height, d, stair(stoneedge(), "north" if d < 24 else "south"))
            else:
                put(x, height, d, rock() if height == 15 or k == 0 or l == 0 else slab(stoneedge()))
            if height == 15:
                put(
                    x,
                    height - 1,
                    d,
                    stair(
                        "spruce",
                        "east" if x == 1 else "west" if x in (13, 23) else "north" if d < 24 else "south",
                        "top",
                    ),
                )
        else:
            for y in ir(15, height - 1):
                if y >= height - 2:
                    put(x, y, d, "spruce_planks" if y == height - 2 else moss())
            put(x, height, d, moss())
            roofdetail(x, height, d)
for x in [2, 12]:
    put(x, 15, 15, rock())
for d in [15, 31]:
    put(7, 23, d, "stone_bricks")
    put(7, 24, d, "stone_bricks")
    put(7, 25, d, slab("stone_brick"))
    for k in (1, 2, 3, 4, 5):
        for x in (7 - k, 7 + k):
            put(x, left[k] - 2, d, "spruce_log[axis=z]" if k in (1, 4) else "stripped_spruce_wood")
    put(7, 20, d, "oak_fence")
    lamp(7, 19, d)
    for x in (5, 9):
        put(x, 17, d, "oak_fence")
        put(x, 16, d, stair("spruce", "west" if x == 5 else "east", "top"))
    for x in (6, 8):
        put(x, 17, d, stair("spruce", "east" if x == 6 else "west"))
    put(7, 18, d, "stripped_spruce_wood")
for x in [3, 11]:
    put(x, 15, 15, "dark_oak_log[axis=z]")
    put(x, 14, 15, "oak_fence")
    lamp(x, 13, 15)
for x, d in [(5, 25), (5, 26)]:
    pillar(x, d, 19, 24, rock)
    put(x, 25, d, "bricks")
    put(x, 26, d, "campfire[lit=true]")
    for dx, dd, f in [(1, 0, "east"), (-1, 0, "west"), (0, -1, "south"), (0, 1, "north")]:
        if dx == 0 and d + dd in (25, 26):
            continue
        put(x + dx, 26, d + dd, panel("spruce", f))
        put(x + dx, 25, d + dd, slab("brick", "top"))
for x in ir(17, 21):
    for d in ir(20, 24):
        edge = x in (17, 21) or d in (20, 24)
        corner = x in (17, 21) and d in (20, 24)
        for y in ir(15, 27):
            if not edge:
                b = "air" if y < 27 else "spruce_planks"
                if y == 22:
                    b = "spruce_planks"
            elif y <= 22:
                b = rock()
            else:
                b = D if corner else wall()
                if not corner and y in (24, 25):
                    b = "light_gray_stained_glass"
                if y == 27:
                    b = "spruce_planks"
            put(x, y, d, b)
for y in ir(11, 22):
    put(19, y, 23, "ladder[facing=south]")
    put(19, y, 24, "stone_bricks")
for d in ir(20, 24):
    if d in (21, 23):
        put(21, 21, d, "glass")
        put(17, 21, d, "glass")
        put(21, 25, d, "oak_fence")
        put(17, 25, d, "oak_fence")
for x in (18, 20):
    put(x, 24, 20, "spruce_fence")
    put(x, 25, 20, "spruce_fence")
    put(x, 21, 20, "glass")
for x in ir(16, 22):
    for d in ir(19, 25):
        dx, dz = abs(x - 19), abs(d - 22)
        ring = max(dx, dz)
        if ring == 3:
            put(x, 27, d, slab("spruce", "top"))
            if dx == 0 or dz == 0:
                put(x, 27, d, "stripped_spruce_wood")
            if dx == 3 and dz == 3:
                put(x, 27, d, "dark_oak_planks")
                lamp(x, 26, d, 2)
        elif ring == 2:
            put(x, 27, d, "spruce_planks")
            if min(dx, dz) == 2:
                put(x, 28, d, greenstone())
            else:
                put(x, 28, d, moss())
            if min(dx, dz) <= 1:
                put(x, 29, d, slab("mossy_stone_brick"))
        elif ring == 1:
            pillar(x, d, 28, 29, greenstone)
            put(x, 30, d, slab("mossy_cobblestone") if dx == dz else moss())
        else:
            pillar(x, d, 28, 31, greenstone)
            put(x, 32, d, "dark_oak_log")
            put(x, 33, d, "spruce_fence")
            put(x, 34, d, "oak_fence")
for x in ir(17, 21):
    put(x, 22, 19, "spruce_planks")
    put(x, 23, 19, fence("x", "oak"))
    if x in (17, 21):
        put(x, 21, 19, stair("dark_oak", "north", "top"))
        put(x, 23, 19, "stripped_oak_log")
        put(x, 24, 19, "oak_fence")
        put(x, 25, 19, "oak_fence")
        put(x, 26, 19, "stripped_spruce_wood")
put(19, 23, 20, "air")
put(19, 24, 20, "air")
lamp(19, 26, 21, 1)
for x, d, n in [(1, 9, 4), (12, 9, 4), (9, 9, 3), (7, 9, 1), (3, 9, 2), (11, 9, 3)]:
    put(x, 10, 8, foliage())
    stems(x, 9, 8, n, "north")
for x, d, n in [
    (2, 16, 5),
    (12, 16, 4),
    (21, 18, 3),
    (14, 18, 3),
    (1, 17, 2),
    (21, 20, 2),
    (1, 25, 3),
    (22, 26, 3),
]:
    if d == 16:
        put(x, 15, 15, foliage())
        stems(x, 14, 15, n, "north")
    elif d == 18:
        put(x, 15, 17, foliage())
        stems(x, 14, 17, n, "north")
    elif x == 21 and d == 20:
        put(21, 27, 19, foliage())
        stems(21, 26, 19, n, "north")
    else:
        a = x + 1 if x == 22 else x - 1
        put(a, 15, d, foliage())
        stems(a, 14, d, n, "west" if x == 22 else "east")
for x, d in [
    (1, 8),
    (12, 8),
    (12, 11),
    (14, 11),
    (14, 10),
    (22, 8),
    (24, 8),
    (25, 8),
    (21, 8),
    (27, 11),
    (28, 12),
]:
    if d == 8 and x < 14:
        continue
    y = next((i for i in range(6, 0, -1) if not empty(x, i, d) and "fence" not in at(x, i, d)), 0)
    if x < 16:
        put(x, 5, d, "grass_block")
        put(x, 6, d, pick(["pink_tulip", "white_tulip", "flowering_azalea"]))
    elif x > 20:
        y = max(1, y)
        put(x, y, d, "grass_block")
        put(x, y + 1, d, pick(["pink_tulip", "white_tulip", "flowering_azalea", "lilac[half=lower]"]))
        if "lilac" in at(x, y + 1, d):
            put(x, y + 2, d, "lilac[half=upper]")
for x, d in [(6, 9), (3, 9), (10, 9)]:
    put(x, 6, d, "grass_block")
    put(x, 7, d, pick(["oxeye_daisy", "pink_tulip", "lily_of_the_valley"]))
    put(x, 6, d - 1, panel("spruce", "south"))
for x in [2, 10]:
    for d in [10, 14]:
        if x == 10:
            continue
        put(x, 6, d, "spruce_planks")
        put(x, 7, d, "potted_azalea_bush")
for d in (12, 13):
    for x in (5, 6):
        put(x, 6, d, "oak_planks")
        put(x, 7, d, "spruce_trapdoor")
put(6, 7, 12, "potted_fern")
for x, f in [(4, "east"), (7, "west")]:
    for d in (12, 13):
        put(x, 6, d, "nina_mc_mod:dining_stool[facing=" + f + ",color=sand,style=6]")
for x in (4, 5):
    for k in range(1, 6):
        d = 21 + k
        y = 5 + k
        put(x, y, d, stair("spruce", "north"))
        if k > 1:
            put(x, y - 1, d, "spruce_planks")
        if k >= 2:
            for t in ir(y + 1, 12):
                put(x, t, d, "air")
        if k == 1:
            put(x, 9, d, "air")
for d in ir(22, 26):
    put(6, d - 16, d, fence("d"))
    if d < 26:
        put(6, 11, d, fence("d"))
    put(3, d - 16, d, fence("d"))
    if d < 26:
        put(3, 11, d, fence("d"))
for x in (4, 5):
    put(x, 11, 22, fence("x"))


def mod(x, y, d, b, f, params=""):
    put(x, y, d, "nina_mc_mod:" + b + "[facing=" + f + params + "]")


def chair(x, y, d, f, c="sage"):
    mod(x, y, d, "dining_stool", f, ",color=" + c + ",style=6")


def sofa(x, y, d, f, col):
    dx, dd = {"west": (0, 1), "east": (0, -1), "north": (1, 0), "south": (-1, 0)}[f]
    for p in range(3):
        mod(x + p * dx, y, d + p * dd, "modern_sofa", f, ",color=" + col + ",style=0,seats=3,part=" + str(p))


def book(x, y, d, n=3):
    pillar(x, d, y, y + n - 1, "bookshelf")
    put(x, y + n, d, slab("spruce"))


for x, d in [(7, 20), (9, 27), (14, 24), (19, 27)]:
    lamp(x, 9, d, 1)
    lamp(x, 14, d, 1)
lamp(18, 9, 21, 1)
lamp(6, 9, 13, 1)
for d in ir(17, 25):
    for x in [7, 8]:
        put(x, 6, d, "brown_carpet" if d in (17, 25) else "green_carpet")
for d in ir(20, 29):
    for x in [13, 14]:
        put(x, 6, d, "green_carpet" if d in (20, 29) else "white_carpet")
for x in ir(9, 12):
    put(
        x,
        6,
        29,
        "barrel[facing=south]"
        if x == 9
        else "smoker[facing=south]"
        if x == 11
        else "nina_mc_mod:kitchen_cabinet[facing=south,color=sage,style=0,type=single]",
    )
    if x == 10:
        mod(x, 7, 29, "cooktop", "south")
    if x == 12:
        put(x, 7, 29, "lantern")
for d in [26, 27, 28]:
    mod(10, 6, d, "dining_table", "west", ",color=original,style=4,length_edge=single,width_edge=single")
    if d != 27:
        chair(9, 6, d, "east")
        chair(11, 6, d, "west", "sand")
put(3, 6, 29, "crafting_table")
put(4, 6, 29, "barrel[facing=south]")
put(4, 7, 29, "lantern")
for d in [18, 19, 20]:
    put(3, 6, d, stair("spruce", "west"))
for x in (8, 9, 10):
    put(
        x,
        6,
        22,
        "nina_mc_mod:dining_table[facing=south,color=original,style=4,length_edge=single,width_edge=single]"
        if x == 10
        else "air"
        if x == 9
        else "green_carpet",
    )
put(11, 6, 17, "barrel[facing=west]")
put(11, 7, 17, "lantern")
for x in (16, 20):
    book(x, 6, 29, 3)
for x in ir(17, 19):
    pillar(x, 29, 6, 9, "bricks")
    put(x, 8, 28, slab("dark_oak", "top"))
    put(x, 6, 27, slab("polished_andesite"))
    if x != 18:
        pillar(x, 28, 6, 7, rock)
        put(x, 9, 28, "lantern")
put(18, 6, 28, "campfire")
put(18, 7, 28, "iron_bars[east=true,west=true]")
put(18, 9, 28, "bricks")
for x in ir(16, 20):
    for d in ir(22, 26):
        put(x, 6, d, "white_carpet" if x in (16, 20) or d in (22, 26) else "green_carpet")
for x in ir(17, 19):
    put(x, 6, 24, slab("dark_oak"))
sofa(17, 6, 22, "north", "sage")
sofa(21, 6, 23, "west", "sand")
for x, d in [(15, 21), (20, 20), (21, 28)]:
    put(x, 6, d, "stripped_oak_log")
    put(x, 7, d, "lantern" if x == 15 else "potted_fern")
for x in (7, 8):
    for d, part in [(17, "head"), (18, "foot")]:
        put(x, 11, d, "green_bed[part=" + part + ",facing=south]")
for x in (6, 9):
    put(x, 11, 17, "barrel[facing=north]")
    put(x, 12, 17, "lantern")
for x in (3, 4):
    for y, half in [(11, "lower"), (12, "upper")]:
        mod(x, y, 17, "wardrobe", "north", ",style=1,color=cream,half=" + half)
for x in ir(7, 11):
    for d in ir(20, 24):
        put(x, 11, d, "white_carpet" if x in (7, 11) else "lime_carpet")
for x in (9, 10):
    mod(x, 11, 29, "study_desk", "south", ",color=original,style=0,lit=true")
    chair(x, 11, 28, "north")
for x in (3, 6, 12, 15, 19, 20):
    book(x, 11, 29, 3)
for d in ir(24, 27):
    book(21, 11, d)
for x in ir(15, 18):
    for d in ir(25, 27):
        put(x, 11, d, "cyan_carpet" if x in (15, 18) else "white_carpet")
put(17, 11, 27, "enchanting_table")
put(16, 11, 28, "lectern[facing=south]")
put(20, 11, 20, "chest[facing=north]")
put(20, 12, 20, "air")
sofa(14, 11, 23, "east", "sage")
mod(16, 11, 20, "piano", "north")
chair(16, 11, 21, "south")
put(12, 11, 20, "barrel[facing=north]")
put(12, 12, 20, "lantern")
for y in (14, 18, 21):
    put(18, y, 24, "ochre_froglight")
for d in (16, 22, 27):
    for y in (6, 11):
        if empty(3, y, d):
            put(3, y, d, "light[level=11]")
for d in (23, 27):
    put(10, 9, d, "light[level=12]")
for d in ir(3, 7):
    for x in (14, 15):
        put(x, 1, d, plank())
        pillar(x, d, 2, 4, "air")
for d in (3, 4, 5):
    pillar(16, d, 2, 4, "air")
    put(16, 1, d, "spruce_planks")
pillar(14, 3, ht(14, 3) + 1, 2, D)
put(14, 3, 3, "lantern")
for x in (1,):
    for d in (26, 27):
        for y in ir(3, 10):
            if old(world(x, y, d)) == "acacia_log":
                blocks.pop(world(x, y, d), None)
for (ix, iy, iz), m in list(blocks.items()):
    x, y, d = ix - X, iy - Y, Z - iz
    if m == "grass_block" and at(x, y + 1, d).split("[")[0] in (
        "oak_log",
        "oak_wood",
        "stripped_oak_log",
        "stripped_spruce_log",
        "stone_bricks",
        "mossy_cobblestone",
        "mossy_stone_bricks",
        "grass_block",
        "spruce_stairs",
        "stone",
        "andesite",
        "moss_block",
        "tuff_bricks",
        "dirt",
    ):
        put(x, y, d, "rooted_dirt")
for d in ir(28, 31):
    for x in (23, 24, 25):
        if d == 28 and x == 23:
            put(x, 11, d, "stripped_oak_log")
for x, y, d in [(23, 11, 28), (26, 11, 28), (32, 11, 28)]:
    put(x, y, d, "stripped_oak_log")
for x in [23, 24]:
    put(x, 11, 28, fence("x", "oak"))
for x in [19, 20]:
    put(x, 6, 13, "grass_block")
    put(x, 7, 13, "white_tulip" if x == 19 else "pink_tulip")
    put(x, 6, 12, panel("spruce", "south"))
for d in [13, 14]:
    put(22, 6, d, "flowering_azalea_leaves[persistent=true]")
for x in ir(6, 8):
    put(x, 12, 15, "grass_block")
    put(x, 13, 15, ["pink_tulip", "oxeye_daisy", "red_tulip"][x - 6])
    put(x, 12, 14, panel("dark_oak", "south"))
for x in [15, 16, 17]:
    put(x, 11, 18, "grass_block")
    put(x, 12, 18, ["white_tulip", "pink_tulip", "oxeye_daisy"][x - 15])
for x in (3, 4, 9, 10):
    if x != 9:
        put(x, 11, 10, "flowering_azalea_leaves[persistent=true]")
for x, d in [(4, 20), (11, 19), (12, 21), (10, 17), (15, 19), (16, 20), (11, 24), (18, 25), (9, 27)]:
    y = max(
        left[abs(x - 7)] if abs(x - 7) <= 6 else 0, right[abs(d - 24)] if x >= 7 and abs(d - 24) <= 7 else 0
    )
    if (
        y
        and at(x, y, d)
        in ("mossy_cobblestone", "moss_block", "mossy_stone_bricks", "azalea_leaves[persistent=true]")
        and at(x, y + 1, d) in ("moss_carpet", "air", "short_grass")
    ):
        put(x, y, d, "moss_block")
        put(x, y + 1, d, "pink_petals[flower_amount=4]" if (x + d) % 2 else "wildflowers[flower_amount=4]")
for x in [19, 20]:
    put(x, 6, 13, "grass_block")
for d in (24, 25, 26):
    for x in [25]:
        put(x, 10, d, "rooted_dirt")
for x, d in [(24, 8), (25, 8), (22, 8)]:
    for y in ir(1, 7):
        if (
            at(x, y, d) == "grass_block"
            and not empty(x, y + 1, d)
            and at(x, y + 1, d).split("[")[0]
            not in (
                "lilac",
                "azalea",
                "flowering_azalea",
                "white_tulip",
                "pink_tulip",
                "lily_of_the_valley",
                "fern",
                "short_grass",
            )
        ):
            put(x, y, d, "moss_block")
for p, b in list(blocks.items()):
    if b == old(p) and (b in ("water", "air", "dirt", "stone") or not region.block(*p).get("properties")):
        del blocks[p]
for p in blocks:
    assert old(p) in (
        "water",
        "short_grass",
        "air",
        "dirt",
        "grass_block",
        "sand",
        "gravel",
        "clay",
        "stone",
        "tall_grass",
        "seagrass",
        "tall_seagrass",
        "acacia_leaves",
        "acacia_log",
        "bush",
        "granite",
        "andesite",
        "diorite",
    ), (p, old(p))
name = "Moss-Quay.zip"
ns = "moss_quay"
title = "苔湾水屋 · 麦田北湖"
paused = "苔湾水屋暂缓施工，场地有人、未加载或地形已变。"
dependencies = ["west_bay_flowers", "wheatfield_falls"]
display_tag = "quay_joinery"
players = []
finish = []
players.append(
    "execute if entity @a[x=5012,y=58,z=4762,dx=35,dy=41,dz=36] run return run function moss_quay:pause"
)
guards = set(blocks)
for x in ir(2, 22):
    for d in ir(16 if x <= 12 else 19, 30):
        for y in ir(6, 16):
            guards.add(world(x, y, d))
for x in ir(3, 9):
    for d in ir(3, 16):
        for y in ir(0, 4):
            guards.add(world(x, y, d))
finish.append('summon minecraft:spruce_boat 5020.25 62.75 4785.50 {Tags:["quay_boat"],Rotation:[0f,0f]}')
