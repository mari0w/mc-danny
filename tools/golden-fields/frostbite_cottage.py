import math
import random

import region
from terrain import column, short

rng = random.Random(97831)
pick = rng.choice


def ir(a, b):
    return range(a, b + 1)


X, Y, Z = 4988, 63, 4866
blocks = {}
decor = []


def world(x, y, d):
    return (X + x, Y + y, Z - d)


def put(x, y, d, b):
    blocks[world(x, y, d)] = b


def area(x1, y1, d1, x2, y2, d2, b):
    for x in ir(x1, x2):
        for y in ir(y1, y2):
            for d in ir(d1, d2):
                put(x, y, d, b)


def trim(x, y, d, w, h, depth, b):
    decor.append((X + x + 0.5, Y + y, Z - d + 0.5, w, h, depth, b))


def slab(b, t="bottom"):
    return b + "_slab[type=" + t + "]"


def stair(b, f, t="bottom"):
    return b + "_stairs[facing=" + f + ",half=" + t + "]"


def shutter(b, f):
    return b + "_trapdoor[open=true,facing=" + f + "]"


def detail_slab(b):
    return b + "_trapdoor[half=top]"


def hanging(x, y, d, length=0):
    for i in range(length):
        put(x, y - i, d, "iron_chain")
    put(x, y - length, d, "lantern[hanging=true]")


def pickwall(x, y, d):
    if y <= 1:
        return pick(["bricks"] * 6 + ["granite", "polished_granite"])
    if y == 2:
        return pick(["smooth_sandstone"] * 3 + ["polished_diorite", "white_terracotta", "smooth_quartz"])
    if y in (3, 8, 10, 11, 16, 17, 18):
        return pick(["smooth_quartz"] * 4 + ["calcite", "diorite", "quartz_block", "white_concrete"])
    return pick(["smooth_quartz"] * 8 + ["quartz_block", "white_concrete", "calcite"])


def floor(x, d, y):
    return ("spruce_planks" if (x + d) % 8 else "stripped_spruce_wood[axis=x]") if y == 0 else "oak_planks"


def side(a):
    return "west" if a < 0 else "east"


def opp(f):
    return {"west": "east", "east": "west", "south": "north", "north": "south"}[f]


def rx(x, d):
    return math.hypot(x - 13, d - 7)


def circle(x, d, r=7.58):
    return rx(x, d) <= r


def edge(x, d, r=7.58):
    return circle(x, d, r) and not all(circle(x + i, d + j, r) for i, j in [(1, 0), (-1, 0), (0, 1), (0, -1)])


def solidbase(x, d):
    _a, _b, c, g = column(X + x, Z - d)
    assert g in ["grass_block", "stone", "dirt"], (x, d, c, g)
    for y in ir(c + 1 - Y, -1):
        put(x, y, d, "stone_bricks")
    for y in ir(1, max(c + 1 - Y, 1)):
        if short(region.block(*world(x, y, d))) != "air":
            put(x, y, d, "air")
    for y in [0, 9]:
        put(x, y, d, floor(x, d, y))


for x in ir(-5, 5):
    for d in ir(0, 14):
        solidbase(x, d)
        if abs(x) == 5 or d in (0, 14):
            for y in ir(0, 9 if abs(x) == 5 else [20, 19, 17, 15, 13, 11][abs(x)]):
                b = pickwall(x, y, d)
                if abs(x) == 5 and d in (0, 14):
                    b = "stone_bricks" if y <= 2 else "polished_diorite" if y < 5 else "calcite"
                put(x, y, d, b)
for x in ir(6, 20):
    for d in ir(0, 14):
        if not circle(x, d):
            continue
        solidbase(x, d)
        if edge(x, d):
            for y in ir(0, 18):
                b = pickwall(x, y, d)
                if y == 9:
                    b = "stripped_spruce_wood"
                if (abs(x - 13), abs(d - 7)) in [(6, 4), (4, 6), (7, 2), (2, 7)]:
                    b = "stone_bricks" if y == 2 else "quartz_pillar" if y in [4, 5, 6, 12, 13, 14, 15] else b
                put(x, y, d, b)
        if not edge(x, d) and (x - 13) ** 2 + (d - 7) ** 2 > 27:
            for y in [0, 9]:
                put(x, y, d, "dark_oak_planks" if y == 0 else "spruce_planks")
for y in [0, 9]:
    for x in (5, 6):
        for d in ir(5, 9):
            put(x, y, d, "stripped_dark_oak_log[axis=z]")
            for i in ir(1, 6):
                b = (
                    "air"
                    if i < 5 or i == 5 and 5 < d < 9
                    else (
                        "stripped_spruce_log[axis=z]"
                        if i == 6
                        else stair("spruce", "south" if d == 5 else "north", "top")
                    )
                )
                put(x, y + i, d, b)
        for d in (4, 10):
            area(x, y + 1, d, x, y + 6, d, "stripped_spruce_log")
for side_x in (-5, 5):
    for d in (3, 11):
        if side_x > 0:
            continue
        area(side_x, 4, d - 1, side_x, 6, d + 1, "light_blue_stained_glass")
        area(-6, 3, d - 1, -6, 3, d + 1, slab("spruce", "top"))
        area(-6, 7, d - 1, -6, 7, d + 1, stair("spruce", "east"))
        for j in [-2, 2]:
            area(-6, 4, d + j, -6, 6, d + j, shutter("oak", "west"))
        for j in [-1, 1]:
            put(-6, 4, d + j, "potted_red_tulip")
for d in [0, 14]:
    f = "south" if not d else "north"
    p = 1 if not d else -1
    out = d - p
    for y in [9] if d == 0 else [3, 10]:
        area(-1, y, d, 1, y + 2, d, "light_blue_stained_glass")
        put(0, y + 3, d, "light_blue_stained_glass")
        for a in [-1, 1]:
            area(2 * a, y, out, 2 * a, y + 1, out, shutter("oak", f))
            put(a, y + 2, out, stair("oak", side(-a), "top"))
            put(a, y + 3, out, stair("oak", side(-a)))
        put(0, y + 4, out, slab("oak"))
        area(-1, y - 1, out, 1, y - 1, out, slab("spruce", "top"))
        put(-1, y, out, "potted_spruce_sapling")
        put(1, y, out, "potted_azalea_bush")
        for a in [-0.51, 0.51]:
            trim(a - 0.065, y, out + 0.63 * p, 0.13, 2.91, 0.12, "spruce_planks")
        trim(-1.5, y + 1.77, out + 0.63 * p, 3, 0.13, 0.12, "oak_planks")


def window(x, d, f, base):
    ux, ud = {"east": (1, 0), "south": (0, -1), "north": (0, 1)}[f]

    def loc(a, y, ds, b):
        put(x + ux * ds + a * abs(ud), base + y, d + ud * ds + a * ux, b)

    for a in ir(-2, 2):
        if abs(a) == 2:
            for k in ir(3, 5):
                loc(a, k, 1, shutter("oak", f))
            loc(
                a,
                6,
                1,
                stair("spruce", "west" if a == 2 else "east")
                if not ux
                else stair("spruce", "south" if a == 2 else "north"),
            )
            continue
        for k in ir(3, 5):
            loc(a, k, 0, "light_blue_stained_glass")
        loc(a, 6, 1, stair("oak", opp(f)))
        loc(a, 2, 1, "spruce_planks")
        loc(a, 2, 2, shutter("dark_oak", f))
        loc(a, 3, 1, "flowering_azalea" if a == 0 else "azalea")
    for a in [-2, 2]:
        loc(
            a,
            2,
            1,
            shutter("dark_oak", ("east" if a > 0 else "west") if not ux else ("north" if a > 0 else "south")),
        )
    for k, height in [(4.18, 0.17), (5.64, 0.31), (5.94, 0.14)]:
        if ux:
            trim(x + 0.56, base + k, d + 0.13, 0.2, height, 3, "spruce_planks" if k < 5 else "oak_planks")
        else:
            trim(
                x - 1.5,
                base + k,
                d + 0.1 + ud * 0.65,
                3,
                height,
                0.2,
                "spruce_planks" if k < 5 else "oak_planks",
            )
    if ux:
        trim(x + 0.56, base + 3, d - 0.09, 0.18, 2.7, 0.18, "oak_planks")
    else:
        trim(x - 0.09, base + 3, d + 0.09 + ud * 0.65, 0.18, 2.7, 0.18, "oak_planks")


for base in (0, 9):
    window(13, 0, "south", base)
    window(13, 14, "north", base)
    window(20, 7, "east", base)
    for dx, dd in [(5, 5), (5, -5), (-5, 5), (-5, -5)]:
        x, d = 13 + dx, 7 + dd
        for y in (3, 4, 5):
            put(x, base + y, d, "light_blue_stained_glass")
        put(x, base + 6, d, "chiseled_quartz_block")
for x in ir(4, 22):
    for d in ir(-2, 16):
        r = rx(x, d)
        for base in (9, 18):
            if r > 9.29 or (x <= 6 and 0 <= d <= 14):
                continue
            if r < 7.6:
                if base == 18 and r >= 5.5:
                    put(x, base, d, "spruce_planks")
                continue
            if base == 9:
                put(
                    x,
                    base,
                    d,
                    pick(
                        [
                            "mossy_stone_bricks",
                            "mossy_stone_bricks",
                            "tuff_bricks",
                            "moss_block",
                            "stone_bricks",
                        ]
                    )
                    if r < 8.54
                    else pick([slab("mossy_stone_brick"), slab("tuff_brick"), slab("mossy_cobblestone")]),
                )
                if r < 8.35:
                    if rng.random() < 0.65:
                        put(
                            x,
                            10,
                            d,
                            pick(
                                [
                                    slab("mossy_stone_brick"),
                                    "moss_carpet",
                                    "mossy_stone_bricks",
                                    "azalea_leaves[persistent=true]",
                                ]
                            ),
                        )
                    if (x + d) % 3 == 0:
                        put(x, 8, d, slab("dark_oak", "top"))
            else:
                put(
                    x,
                    base,
                    d,
                    pick(
                        ["dark_prismarine", "moss_block", "dark_prismarine", "spruce_leaves[persistent=true]"]
                    )
                    if r < 8.52
                    else pick(
                        [slab("dark_prismarine"), slab("mossy_stone_brick"), "spruce_leaves[persistent=true]"]
                    ),
                )
                if r < 8.3 and (x + d) % 2 == 0:
                    put(x, 17, d, slab("dark_oak", "top"))
for x, d in [(10, -1), (16, -1), (19, 1), (21, 4), (21, 10), (19, 13), (16, 15), (10, 15)]:
    for y in [9, 18]:
        put(x, y, d, "mossy_stone_bricks" if y == 9 else "dark_prismarine")
        put(x, y - 1, d, "dark_oak_fence")
        hanging(x, y - 2, d)


def roofmat(y):
    if y <= 19:
        return pick(
            ["dark_prismarine"] * 4
            + ["deepslate_tiles", "mossy_cobblestone", "spruce_leaves[persistent=true]"]
        )
    if y == 20:
        return pick(
            [
                "cobbled_deepslate",
                "deepslate_emerald_ore",
                "dark_prismarine",
                "deepslate_tiles",
                "mossy_cobblestone",
            ]
        )
    if y <= 22:
        return pick(
            ["emerald_ore"] * 3
            + [
                "light_gray_glazed_terracotta[facing=" + pick(["north", "south", "east", "west"]) + "]",
                "mossy_cobblestone",
                "waxed_weathered_cut_copper",
                "mossy_stone_bricks",
            ]
        )
    if y <= 24:
        return pick(
            ["light_gray_glazed_terracotta[facing=" + pick(["north", "south", "east", "west"]) + "]"] * 3
            + ["emerald_ore", "calcite", "diorite", "snow_block", "polished_diorite"]
        )
    if y <= 29:
        return pick(["snow_block"] * 3 + ["smooth_quartz", "diorite", "calcite", "calcite"])
    return pick(["cobbled_deepslate", "polished_blackstone_bricks", "deepslate_emerald_ore"])


rings = [8.22, 7.48, 6.32, 5.62, 5.05, 4.65, 4.24, 3.77, 3.37, 2.78, 2.41, 2.13, 1.79, 1.49]
for i, r in enumerate(rings):
    y = 19 + i
    for x in ir(5, 21):
        for d in ir(-1, 15):
            radius = rx(x, d)
            if radius > r or radius < r - 1.62 and y < 30:
                continue
            if x < 7 and y < 21:
                continue
            put(x, y, d, roofmat(y))
            if radius > r - 0.82 and i < 11 and radius > rings[i + 1] and rng.random() < 0.65:
                put(
                    x,
                    y + 1,
                    d,
                    pick(
                        [
                            slab("mossy_cobblestone"),
                            slab("waxed_weathered_cut_copper"),
                            slab("dark_prismarine"),
                        ]
                    )
                    if i < 3
                    else pick(["snow[layers=2]", "snow[layers=4]", slab("quartz")]),
                )
for x in ir(9, 17):
    for d in ir(3, 11):
        r = rx(x, d)
        if r <= 3.95:
            put(
                x,
                32,
                d,
                pick([slab("dark_prismarine"), slab("mossy_stone_brick"), slab("tuff")])
                if r >= 2.95
                else pick(["dark_prismarine", "spruce_leaves[persistent=true]", "mossy_cobblestone"]),
            )
            if r < 2.8 and r >= 1.9:
                put(x, 33, d, slab("dark_prismarine"))
for y, c, r in [
    (33, 13, 1.98),
    (34, 13, 1.7),
    (35, 13, 1.53),
    (36, 13, 1.13),
    (37, 13, 0.92),
    (38, 12.55, 0.94),
    (39, 12, 0.9),
]:
    for x in ir(10, 15):
        for d in ir(5, 9):
            if math.hypot(x - c, d - 7) <= r:
                put(
                    x,
                    y,
                    d,
                    pick(
                        [
                            "dark_prismarine",
                            "mossy_cobblestone",
                            "deepslate_emerald_ore",
                            "tuff_bricks",
                            "waxed_weathered_cut_copper",
                        ]
                    ),
                )
put(13, 35, 6, "light_gray_glazed_terracotta")
put(13, 38, 7, "waxed_weathered_cut_copper")
put(11, 39, 7, "dark_prismarine")
put(10, 39, 7, slab("dark_prismarine"))
put(10, 38, 7, "dark_prismarine")
put(9, 38, 7, "warped_fence")
put(9, 37, 7, "waxed_oxidized_copper_chain")
put(9, 36, 7, "lantern[hanging=true]")
ridge = [21, 20, 18, 16, 14, 12, 11, 10, 9]
for x in ir(-8, 8):
    k = abs(x)
    y = ridge[k]
    f = side(-x)
    for d in ir(-1, 15):
        if x >= 6 and circle(x, d, 7.58):
            continue
        if x >= 6 and 4 <= d <= 10:
            continue
        if k <= 5 and d in (0, 14):
            for yy in ir(9, y - 1):
                if (X + x, Y + yy, Z - d) not in blocks:
                    put(x, yy, d, pickwall(x, yy, d))
        if k == 5 and not (x == 5 and 4 <= d <= 10):
            area(x, 9, d, x, 11, d, "stripped_spruce_wood")
        if k == 0:
            b = "dark_prismarine"
        elif k in (1, 2):
            b = pick(["calcite", "snow_block", "smooth_quartz", "calcite", "polished_diorite"])
        elif k in (3, 4):
            b = pick(["dark_prismarine", "dark_prismarine", "waxed_oxidized_cut_copper", "prismarine_bricks"])
        else:
            b = pick(["dark_prismarine"] * 7 + ["waxed_oxidized_cut_copper"])
        put(x, y, d, b)
        if k in (1, 2, 3, 4, 5):
            put(x, y - 1, d, "spruce_planks" if k > 2 else "calcite")
            if k in (1, 2):
                put(x, y + 1, d, "snow[layers=" + pick(["2", "4", "6"]) + "]")
            elif k in (3, 4):
                put(x, y + 1, d, stair("dark_prismarine" if k == 4 else "waxed_oxidized_cut_copper", f))
            else:
                put(x, y + 1, d, stair("dark_prismarine", f))
        if k >= 6:
            put(x, y, d, stair("dark_prismarine", f))
            put(x, y - 1, d, stair("spruce", side(x), "top"))
        if k == 0:
            put(x, y + 1, d, "snow[layers=4]")
    for a in (-1, 15):
        p = 1 if a == 15 else -1
        out = a + p
        low = y if k == 8 else ridge[k + 1] + 1
        for h in ir(low - 1, y):
            put(x, h, a, "spruce_planks")
        area(x, low, out, x, y, out, "oak_planks")
        if k == 8:
            put(x, y, out, stair("oak", f))
        if k in (2, 3, 4, 5, 6, 7):
            put(x, y, out, stair("oak", f))
            put(x, low - 1, out, stair("oak", side(x), "top"))
            if k in (2, 4, 6):
                put(x, low, out, "oak_planks")
                put(
                    x,
                    low,
                    out + p,
                    "mangrove_button[face=wall,facing=" + ("north" if p > 0 else "south") + "]",
                )
        if k in (7, 8):
            put(x, y - 1, a, slab("spruce", "top"))
for d, p in [(-2, -1), (16, 1)]:
    for a in (-1, 1):
        put(2 * a, 21, d, stair("oak", side(a), "top"))
        put(2 * a, 22, d, slab("oak"))
        put(a, 21, d, "oak_planks")
        put(a, 20, d, stair("oak", side(-a), "top"))
        for n in (4, 5):
            put(n * a, 8, d - p, stair("spruce", side(a), "top"))
            put(n * a, 9, d - p, slab("oak"))
        put(5 * a, 9, d - p, "oak_planks")
        put(5 * a, 10, d - p, stair("oak", side(a)))
        put(a, 17, d, "oak_planks")
        put(a, 16, d, stair("oak", side(a), "top"))
    put(0, 22, d, "spruce_slab")
    put(0, 21, d, "stripped_spruce_log[axis=z]")
    put(0, 20, d, "oak_planks")
    put(0, 19, d, "oak_fence")
    put(0, 18, d, "oak_fence")
    hanging(0, 17, d)
    for i in (14, 15, 16, 17, 18):
        for j in ir(-min(2, (18 - i) // 2), min(2, (18 - i) // 2)):
            put(j, i, d - 2 * p, "bricks")
    area(-1, 14, d - p, 1, 14, d - p, stair("oak", "north" if p == -1 else "south"))
    for a in [-1, 1]:
        hanging(a * 6, 7, d - p)
for a in (-1, 0):
    f = "right" if a == -1 else "left"
    for h, half in [(1, "lower"), (2, "upper")]:
        put(a, h, 0, "mangrove_door[facing=south,half=" + half + ",hinge=" + f + "]")
    put(a, 3, 0, "blue_stained_glass")
    put(a, 4, 0, "light_blue_stained_glass")
    put(a, 3, -1, "mangrove_trapdoor[half=bottom]")
    put(a, 5, 0, "mangrove_planks")
trim(-0.60, 3, -0.55, 0.20, 1.99, 0.2, "mangrove_planks")
for x in (-2, 1):
    area(x, 1, -1, x, 3, -1, "stripped_spruce_log")
    put(x, 4, -1, stair("spruce", side(x), "top"))
    put(x, 1, -2, shutter("spruce", "south"))
    put(x, 2, -2, shutter("spruce", "south"))
    put(x, 3, -2, "spruce_button[face=wall,facing=south]")
for x in ir(-4, 3):
    y = [6, 6, 5, 5, 4][int(abs(x + 0.5) + 0.5)]
    for d in (-1, -2):
        put(x, y, d, stair("spruce", side(-x - 0.5)))
        if abs(x + 0.5) < 3:
            put(x, y - 1, d, stair("dark_oak", side(x + 0.5), "top"))
    if abs(x + 0.5) == 0.5:
        put(x, y, -1, "spruce_planks")
for a in [-4, 3]:
    put(a, 2, -1, stair("polished_andesite", "north", "top"))
    put(a, 3, -1, "ochre_froglight")
    put(a, 3, -2, shutter("mangrove", "south"))
    for s in (-1, 1):
        put(a + s, 3, -1, shutter("mangrove", side(s)))
    put(a, 4, -1, "spruce_slab")
for x, d in [(-3, 11), (-4, 10), (-4, 11), (-3, 10)]:
    area(x, 14, d, x, 22, d, pick(["calcite", "quartz_bricks", "polished_diorite"]))
    put(x, 21, d, "diorite")
    put(x, 22, d, "quartz_bricks")
for x, d, high in [(-3, 11, 28), (-4, 10, 26)]:
    area(x, 23, d, x, high - 2, d, "quartz_pillar")
    put(x, high - 1, d, "diorite")
    put(x, high, d, "campfire[lit=true]")
    for xx, dd, f in [(1, 0, "east"), (-1, 0, "west"), (0, 1, "north"), (0, -1, "south")]:
        put(x + xx, high, d + dd, shutter("spruce", f))
        put(x + xx, high - 1, d + dd, slab("spruce", "top"))
for i in ir(-4, 4):
    for h in (8,):
        for d in (1, 7, 13):
            if not (i <= -2 and d == 7):
                put(i, h, d, "stripped_dark_oak_log[axis=x]")
    for d in [2, 7, 12]:
        if abs(i) <= 3:
            put(i, 14, d, "stripped_spruce_log[axis=x]")
        if abs(i) == 4:
            put(i, 14, d, "spruce_planks")
for i in ir(-4, -3):
    for d in ir(1, 12):
        h = d - 2
        if 4 <= d <= 11:
            area(i, 9, d, i, 10, d, "air")
        if h >= 1 and h <= 9:
            put(i, h, d, stair("spruce", "north"))
            if h > 1:
                put(i, h - 1, d, "spruce_planks")
            if h > 2:
                put(i, h - 2, d, stair("spruce", "south", "top"))
for d in ir(2, 11):
    h = d - 2
    if h <= 8:
        put(-2, h + 1, d, "spruce_fence[north=true,south=true]")
    if 1 <= h <= 8:
        put(-2, h, d, slab("dark_oak", "top"))
    if 4 <= d <= 10:
        put(-2, 10, d, "spruce_fence[north=true,south=true]")
for x in [-4, -3]:
    put(x, 9, 4, "spruce_planks")
    put(x, 10, 4, "spruce_fence[east=true,west=true]")
for y in (0, 9):
    for x in (10, 16):
        for d in (4, 10):
            for i in [1, 2, 3]:
                put(x, y + 9 - i, d, "iron_chain")
            put(x, y + 5, d, "lantern[hanging=true]")
    for x in ir(7, 19):
        if y == 9 and (x < 8 or x > 18):
            continue
        put(x, y + 8, 7, "stripped_spruce_log[axis=x]")
    area(13, y + 8, 1, 13, y + 8, 13, "stripped_spruce_log[axis=z]")
    for d in [4, 10]:
        area(9, y + 8, d, 17, y + 8, d, "stripped_spruce_log[axis=x]")
    hanging(13, y + 7, 7, 3)
    for x, d in [(12, 7), (14, 7), (13, 6), (13, 8)]:
        put(
            x,
            y + 5,
            d,
            "spruce_fence[north=true,south=true]" if x == 13 else "spruce_fence[east=true,west=true]",
        )
        put(x, y + 4, d, "lantern[hanging=true]")
    put(13, y + 5, 7, "stripped_spruce_wood")
    for x in ir(8, 18):
        for d in ir(2, 12):
            dist = math.hypot(x - 13, d - 7)
            if dist < 4.5:
                put(
                    x,
                    y,
                    d,
                    (
                        "dark_prismarine"
                        if dist > 3.6
                        else "stripped_birch_wood[axis=x]"
                        if dist > 2.7
                        else "spruce_planks"
                    ),
                )
    for x, d in [(8, 4), (8, 10), (18, 4), (18, 10)]:
        put(x, y, d, "ochre_froglight")
        put(x, y + 1, d, "brown_carpet")
for y in [7, 13]:
    for d in (1, 7, 13) if y == 7 else (2, 7, 12):
        hanging(0, y, d, 2 if y == 7 else 1)
for d in ir(1, 11):
    for x in [-1, 0]:
        if d not in (1,):
            put(x, 1, d, "red_carpet" if d in (2, 10) else "cyan_carpet")


def mod(x, y, d, b, f, params=""):
    put(x, y, d, "nina_mc_mod:" + b + "[facing=" + f + params + "]")


def stool(x, y, d, f, c="sage"):
    mod(x, y, d, "dining_stool", f, ",color=" + c + ",style=6")


def sofa(x, y, d, f, col="sage"):
    dx, dd = {"west": (0, 1), "east": (0, -1), "north": (1, 0), "south": (-1, 0)}[f]
    for p in range(3):
        mod(x + p * dx, y, d + p * dd, "modern_sofa", f, ",color=" + col + ",style=0,seats=3,part=" + str(p))


def candle(x, y, d, b="white"):
    put(x, y, d, b + "_candle[candles=3,lit=true]")


def book(x, y, d, h):
    area(x, y, d, x, y + h - 1, d, "bookshelf")
    put(x, y + h, d, slab("spruce"))


for x in ir(-3, 3):
    if x == -3:
        put(x, 1, 13, "crafting_table")
    elif x == -2:
        put(x, 1, 13, "smoker[facing=south]")
    elif x == 2:
        put(x, 1, 13, "water_cauldron[level=3]")
    else:
        mod(x, 1, 13, "kitchen_cabinet", "south", ",style=0,color=sage,type=single")
    if x in [-3, 3]:
        put(x, 2, 13, "lantern")
    if x == 0:
        mod(x, 2, 13, "cooktop", "south")
    if x in [-3, 3]:
        area(x, 3, 13, x, 4, 13, "barrel[facing=south]")
for d in (11, 12):
    put(4, 1, d, "barrel[facing=west]")
    put(4, 2, d, "flower_pot" if d == 12 else "potted_fern")
for d in ir(2, 4):
    mod(3, 1, d, "dining_table", "west", ",color=original,style=4,length_edge=single,width_edge=single")
    if d != 3:
        stool(2, 1, d, "east", "sand")
put(4, 1, 1, "barrel[facing=west]")
put(4, 2, 1, "lantern")
for x in ir(12, 14):
    area(x, 1, 13, x, 4, 13, "bricks")
    put(x, 4, 12, slab("dark_oak"))
    put(x, 5, 13, stair("brick", "north"))
for x in [12, 14]:
    area(x, 1, 12, x, 3, 12, "polished_andesite")
    put(x, 3, 12, stair("stone_brick", "west" if x == 12 else "east", "top"))
    put(x, 1, 11, slab("polished_andesite"))
put(13, 1, 12, "campfire[lit=true]")
put(13, 2, 12, "iron_bars[east=true,west=true]")
area(13, 3, 12, 13, 4, 12, "bricks")
area(13, 5, 13, 13, 8, 13, "bricks")
put(13, 1, 11, slab("polished_andesite"))
for x in [10, 11, 15, 16]:
    book(x, 1, 12, 4 if x in (11, 15) else 3)
for x in ir(11, 15):
    for d in ir(4, 9):
        if x in [11, 15] and d in (4, 9):
            continue
        put(x, 1, d, "cyan_carpet" if d in [4, 9] or x in [11, 15] else "white_carpet")
sofa(12, 1, 4, "north", "sage")
sofa(17, 1, 6, "west", "sand")
for x in (12, 13, 14):
    put(x, 1, 7, slab("dark_oak"))
mod(9, 1, 3, "piano", "north")
stool(9, 1, 4, "south")
for x, d in [(10, 3), (16, 3), (17, 10), (9, 10)]:
    put(x, 1, d, "stripped_spruce_log")
    put(x, 2, d, "potted_flowering_azalea_bush" if x in [17, 10] else "lantern")
for x in (-1, 0):
    for d, h in [(12, "foot"), (13, "head")]:
        put(x, 10, d, "cyan_bed[facing=north,part=" + h + "]")
for x in (-2, 1):
    put(x, 10, 13, "barrel[facing=south]")
    put(x, 11, 13, "lantern")
    for y, half in [(10, "lower"), (11, "upper")]:
        mod(x + 1 if x == 1 else x - 1, y, 1, "wardrobe", "north", ",color=cream,style=1,half=" + half)
for d in ir(5, 10):
    for x in ir(-1, 2):
        put(x, 10, d, "white_carpet" if d in [5, 10] else "light_blue_carpet")
mod(0, 10, 1, "study_desk", "north", ",color=original,style=0,lit=true")
stool(0, 10, 2, "south")
put(4, 10, 12, "chest[facing=west]")
book(4, 10, 13, 3)
book(4, 10, 2, 3)
for x in ir(10, 16):
    book(x, 10, 12 if abs(x - 13) < 3 else 11, 4 if x in [10, 11, 15, 16] else 3)
    if abs(x - 13) <= 1:
        book(x, 10, 11, 2)
for d in ir(4, 10):
    if d not in (6, 7, 8):
        book(18, 10, d, 4)
put(13, 10, 9, "enchanting_table")
put(11, 10, 9, "lectern[facing=south]")
put(15, 10, 9, "barrel[facing=south]")
put(15, 11, 9, "brewing_stand")
for x in [11, 15]:
    put(x, 10, 10, "stripped_oak_log")
    candle(x, 11, 10)
for x in ir(12, 14):
    mod(x, 10, 2, "study_desk", "north", ",lit=true,style=0,color=original")
    if x != 13:
        stool(x, 10, 3, "south")
for x in ir(11, 15):
    for d in ir(5, 7):
        put(x, 10, d, "red_carpet" if x in (11, 15) else "yellow_carpet")
sofa(17, 10, 6, "west", "sage")
for d in [4, 10]:
    put(9, 10, d, "barrel[facing=east]")
    put(9, 11, d, "lantern")
for x in ir(6, 20):
    for d in ir(0, 14):
        if not circle(x, d):
            continue
        if rx(x, d) > 5.2 and not edge(x, d) and world(x, 18, d) not in blocks:
            put(x, 18, d, "spruce_planks")
for d in [2, 12]:
    put(0, 14, d, "stripped_spruce_log[axis=x]")
for x in [-3, -2, -1, 0, 1, 2, 3]:
    for d in [-1, 15]:
        if abs(x) == 3:
            put(x, 8, d, slab("spruce", "top"))
for x in [-2, 2]:
    for d in [1, 13]:
        put(x, 7, d, stair("spruce", side(x), "top"))
for x in [-3, -4]:
    for y in ir(15, 21):
        if y >= ridge[abs(x)]:
            continue
        for d in (10, 11):
            put(x, y, d, "air")
for x in [-4, -3]:
    for d in [10, 11]:
        if world(x, 22, d) not in blocks:
            continue
        for y in ir(14, 21):
            if y < ridge[abs(x)]:
                put(x, y, d, "spruce_planks")


def old(p):
    return short(region.block(*p))


moved = []


def path(x, z, h, st=None):
    _a, _b, c, g = column(x, z)
    assert g in ("grass_block", "dirt"), (x, z, c, g)
    assert abs(c - h) <= 1, (x, z, c, h)
    for y in ir(c + 1, c + 2):
        orig = old((x, y, z))
        if orig in ("dandelion", "sunflower") and y == c + 1:
            moved.append(orig)
        if orig != "air":
            blocks[x, y, z] = "air"
    if c > h:
        blocks[x, c, z] = "air"
    blocks[x, h, z] = (
        stair("mud_brick", st)
        if st
        else pick(["packed_mud"] * 7 + ["rooted_dirt", "mud_bricks", "coarse_dirt", "gravel"])
    )


route = {}
for z in ir(4867, 4874):
    for x in ir(4986, 4988):
        route[x, z] = (63, None)
for x in ir(4987, 5001):
    for z in ir(4872, 4874):
        route[x, z] = (63 if x <= 4994 else 62, "west" if x == 4994 else None)
for z in ir(4874, 4884):
    for x in ir(4999, 5001):
        route[x, z] = (62 if z <= 4883 else 61, "north" if z == 4883 else None)
for x in (4999, 5000):
    route[x, 4885] = (61, "north")
for x, z in [
    (4989, 4871),
    (4990, 4871),
    (4985, 4872),
    (4988, 4875),
    (4998, 4875),
    (4998, 4876),
    (4997, 4875),
    (4995, 4871),
    (4992, 4875),
    (4985, 4867),
    (4989, 4867),
]:
    route[x, z] = (63 if x < 4994 else 62, None)
for k, v in route.items():
    path(*k, *v)
for x in ir(-2, 1):
    put(x, 0, -1, "polished_andesite")
    put(x, 0, -2, "stone_bricks")


def plant(x, z, b):
    _a, _n, h, g = column(x, z)
    assert g == "grass_block" and (x, z) not in route, (x, z)
    assert old((x, h + 1, z)) in ("short_grass", "air", "bush"), (x, z, old((x, h + 1, z)))
    assert (x, h + 1, z) not in blocks
    blocks[x, h + 1, z] = "sunflower[half=lower]" if b == "sunflower" else b
    if b == "sunflower":
        blocks[x, h + 2, z] = "sunflower[half=upper]"
    return h + 1


positions = [
    (x, z)
    for z in range(4877, 4874, -1)
    for x in [4996, 4995, 4994, 4993, 4992, 4991, 4990, 4989, 4988, 4987, 4986, 4985, 4984, 4997]
    if (x, z) not in route and old((x, column(x, z)[2] + 1, z)) in ["air", "short_grass"]
]
rng.shuffle(positions)
for b in moved:
    plant(*positions.pop(), b)
for x, z in [(4984, 4869), (4991, 4869), (4996, 4870), (5003, 4874)]:
    h = plant(x, z, "mossy_stone_brick_wall[up=true]")
    blocks[x, h + 1, z] = "spruce_fence"
    blocks[x, h + 2, z] = "lantern"
for x, z in [
    (4983, 4868),
    (4982, 4868),
    (4982, 4869),
    (4992, 4868),
    (4993, 4868),
    (4997, 4868),
    (4998, 4868),
    (5003, 4868),
    (5004, 4868),
    (5006, 4867),
    (5007, 4867),
    (5008, 4866),
    (5009, 4865),
    (5010, 4864),
]:
    plant(
        x,
        z,
        pick(
            [
                "azalea_leaves[persistent=true]",
                "flowering_azalea_leaves[persistent=true]",
                "spruce_leaves[persistent=true]",
            ]
        ),
    )
for x, z in [
    (4981, 4869),
    (4982, 4870),
    (4983, 4869),
    (4984, 4870),
    (4991, 4870),
    (4992, 4869),
    (4993, 4869),
    (4994, 4868),
    (4997, 4869),
    (4998, 4869),
    (4999, 4868),
    (5002, 4868),
    (5004, 4869),
    (5005, 4868),
    (5007, 4868),
    (5008, 4867),
    (5009, 4866),
    (5010, 4865),
    (4985, 4870),
    (4990, 4870),
    (4992, 4871),
]:
    plant(
        x,
        z,
        pick(["white_tulip", "cornflower", "azure_bluet", "pink_tulip", "oxeye_daisy", "lily_of_the_valley"]),
    )
for x in ir(7, 20):
    for d in ir(-1, 15):
        if edge(x, d) and not (x <= 7 and 3 <= d <= 11):
            for i, j in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                a, b = x + i, d + j
                if circle(a, b) or a <= 5 or world(a, 1, b) in blocks:
                    continue
                g = column(X + a, Z - b)[2]
                if g == 62 and old(world(a, 0, b)) in ("air", "short_grass"):
                    put(a, 0, b, pick(["bricks", "mossy_stone_bricks", "stone_bricks"]))
                if rng.random() < 0.60 and old(world(a, 1, b)) in ("air", "short_grass"):
                    put(a, 1, b, pick(["snow[layers=1]", "snow[layers=2]", "moss_carpet"]))
for x in [-6, -5, -4, -3, 2, 3, 4, 5, 6]:
    for d in (-1, -2):
        if (
            world(x, 1, d) not in blocks
            and old(world(x, 1, d)) in ("air", "short_grass")
            and column(X + x, Z - d)[2] == 63
        ):
            put(x, 1, d, "white_carpet")
for p, b in list(blocks.items()):
    if b == "air" and old(p) == "air" or b == old(p) and not region.block(*p).get("properties"):
        del blocks[p]
for p, material in blocks.items():
    assert old(p) in (
        "air",
        "short_grass",
        "dirt",
        "grass_block",
        "tall_grass",
        "dandelion",
        "sunflower",
        "bush",
        "stone",
    ), (p, old(p), material)
for x in ir(-4, 4):
    for d in ir(1, 13):
        if world(x, 1, d) not in blocks and old(world(x, 1, d)) != "air":
            put(x, 1, d, "air")
for p, b in list(blocks.items()):
    if b == "air" and old(p) == "air":
        del blocks[p]
for d in ir(4, 10):
    put(5, 15, d, "stripped_spruce_log[axis=z]")
    put(6, 15, d, "stripped_spruce_log[axis=z]")
    put(5, 16, d, "dark_prismarine")
    put(6, 16, d, "dark_prismarine")
    if d in (4, 10):
        put(5, 16, d, stair("dark_prismarine", "south" if d == 10 else "north"))
        put(6, 16, d, stair("dark_prismarine", "south" if d == 10 else "north"))
    else:
        area(6, 17, d, 6, 18, d, "stripped_spruce_wood")
        put(6, 19, d, "dark_prismarine")
        put(6, 20, d, "dark_prismarine")
        for h in ir(10, 13):
            put(5, h, d, "air")
        put(5, 14, d, stair("spruce", "north" if d == 9 else "south", "top") if d in (5, 9) else "air")
for d in (15, -1):
    for x in [-6, 6]:
        area(x, 8, d, x, 9, d, "iron_chain")
put(9, 38, 7, "warped_fence[east=true]")
for d in (0, 14):
    o = -1 if d == 0 else 15
    for i in [-1, 1]:
        put(i, 11, o, "air")
        put(i, 12, o, stair("oak", side(-i), "top"))
        put(i, 13, o, slab("oak"))
        put(2 * i, 11, o, stair("oak", side(-i), "top"))
    put(0, 13, o, "oak_planks")
    for j in [-2, 2]:
        put(j, 13, d, pickwall(j, 13, d))
for x in (-4, 3):
    put(x, 3, -1, "ochre_froglight")
    trim(x - 0.158, 3.335, -1.57, 0.32, 0.32, 0.13, "yellow_stained_glass")
for x in [-2, 1]:
    put(x, 3, -2, "mangrove_button[face=wall,facing=south]")
for x in (11, 15):
    for d in (0, 14):
        for y in [6, 15]:
            put(x, y, d, "smooth_quartz")
put(0, 19, -2, "oak_fence")
for x, z in [(4998, 4884), (5002, 4884)]:
    h = plant(x, z, "mossy_stone_brick_wall[up=true]")
    blocks[x, h + 1, z] = "spruce_fence"
    blocks[x, h + 2, z] = "lantern"
for d in (-1, 15):
    put(0, 17, d, "bricks")
for x in ir(12, 14):
    for d in (0, 14):
        for y in [3, 4, 5, 12, 13, 14]:
            put(x, y, d, "blue_stained_glass")
for x in ir(-1, 1):
    for y in ir(9, 11):
        put(x, y, 0, "blue_stained_glass")
put(0, 12, 0, "blue_stained_glass")
for x in [-3, -2, -1, 0, 1, 2]:
    if x in (-3, 2):
        continue
    put(x, 3, -1, "mangrove_trapdoor[half=bottom]")
put(13, 24, 7, "light[level=13]")
for x in (-4, 3):
    put(x, 4, -1, slab("spruce"))
    put(x, 3, -1, "ochre_froglight")
for x in [-2, 1]:
    put(x, 3, -1, "stripped_spruce_log")
for p in list(blocks):
    if blocks[p] == "air" and old(p) == "air":
        del blocks[p]
assert not any(
    old(p) not in ("air", "short_grass", "tall_grass", "grass_block", "dirt", "dandelion", "sunflower")
    for p in blocks
)
name = "Frostbite-Cottage.zip"
ns = "frostbite_cottage"
title = "霜铃小屋 · 麦田与花谷"
paused = "霜铃小屋暂缓施工，场地有人、未加载或地形已变。"
dependencies = ["west_bay_flowers", "wheatfield_falls"]
display_tag = "frostbite_joinery"
players = []
finish = []
players.append(
    "execute if entity @a[x=4979,y=61,z=4849,dx=32,dy=43,dz=20] run return run function frostbite_cottage:pause"
)
guards = set(blocks)
for x in ir(-5, 20):
    for d in ir(0, 14):
        if x <= 5 or circle(x, d):
            for y in ir(1, 17):
                guards.add(world(x, y, d))
