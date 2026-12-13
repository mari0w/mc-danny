import itertools
import random

import region
from terrain import footprint, get, ground

occ = footprint("Moss-Quay.zip", "moss_quay")
base = {(x, z) for x, y, z in occ}
rng = random.Random(6238)
pick = rng.choice


def ir(a, b):
    return range(a, b + 1)


blocks = {}
decor = []


def world(x, y, z):
    return 5000 + x, y, 4700 + z


def old(p):
    return get(*p)


def g(x, z):
    return ground(5000 + x, 4700 + z)


def at(x, y, z):
    p = world(x, y, z)
    return blocks[p] if p in blocks else old(p)


def put(x, y, z, b):
    p = world(x, y, z)
    assert p not in occ, (p, b)
    assert 4 <= x <= 45 and 39 <= z <= 65 and 58 <= y <= 74, (x, y, z, b)
    blocks[p] = b


def box(x, y, z, u, h, v, b):
    for a in ir(x, u):
        for j in ir(y, h):
            for k in ir(z, v):
                put(a, j, k, b() if callable(b) else b)


def col(x, z, y, h, b):
    box(x, y, z, x, h, z, b)


def beam(x, y, z, w, h, l, b):
    decor.append((5000 + x, y, 4700 + z, w, h, l, b))


def fence(ways, b="oak"):
    return (
        b
        + "_fence["
        + ",".join(
            i + "=" + ("true" if i[0] in ways else "false") for i in ["east", "north", "south", "west"]
        )
        + "]"
    )


def stair(b, f):
    return b + "_stairs[facing=" + f + "]"


def slab(b, t="bottom"):
    return b + "_slab[type=" + t + "]"


def leaf():
    return pick(
        [
            "azalea_leaves[persistent=true]",
            "flowering_azalea_leaves[persistent=true]",
            "oak_leaves[persistent=true]",
            "azalea_leaves[persistent=true]",
        ]
    )


def gravel():
    return pick(
        ["packed_mud"] * 12 + ["rooted_dirt", "coarse_dirt", "mud_bricks", "packed_mud", "packed_mud"]
    )


def stone():
    return pick(
        [
            "mossy_cobblestone",
            "andesite",
            "mossy_stone_bricks",
            "stone_bricks",
            "cobblestone",
            "tuff",
            "moss_block",
        ]
    )


def grass():
    return pick(["grass_block"] * 7 + ["moss_block"])


def flat(x, z, y, m):
    h = g(x, z)
    if h < y - 1:
        col(x, z, h + 1, y - 1, "dirt")
    if h > y:
        col(x, z, y + 1, h, "air")
    for j in ir(h + 1, h + 2):
        if j > y and at(x, j, z) in ("tall_grass", "short_grass", "poppy", "dandelion", "water", "bush"):
            put(x, j, z, "air")
    put(x, y, z, m)


def timber():
    return pick(["oak_planks"] * 6 + ["stripped_oak_wood[axis=x]", "spruce_planks"])


def lamp(x, z, base=63):
    put(x, base + 1, z, "stripped_spruce_log")
    put(x, base + 2, z, "lantern")


def span(x, z, r=1):
    return {(x + i, z + j) for i in ir(-r, r) for j in ir(-r, r)}


def pathset(nodes, r=1):
    pts = set()
    for (x, z), (u, v) in itertools.pairwise(nodes):
        n = max(abs(u - x), abs(v - z))
        for i in range(n + 1):
            a, b = round(x + i * (u - x) / n), round(z + i * (v - z) / n)
            pts.update(span(a, b, r))
    return pts


axis = [(25, 60), (25, 59), (24, 56), (24, 46), (23, 45)]
west = [(25, 59), (20, 59), (15, 58), (11, 56), (9, 54), (8, 51), (8, 49), (11, 46), (17, 45), (23, 45)]
east = [(25, 59), (31, 58), (34, 56), (34, 53), (35, 50), (35, 48), (33, 46), (30, 45), (25, 45), (23, 45)]
gate = [(23, 45), (21, 44), (20, 41)]
paths = set().union(*(pathset(a) for a in [axis, west, east, gate]))
paths.update({(x, z) for x in ir(24, 27) for z in ir(60, 62)})
paths.update({(x, z) for x in ir(34, 36) for z in ir(54, 57)})
paths.update({(x, z) for x in ir(29, 34) for z in ir(47, 48)})
paths.update({(x, z) for x in ir(15, 17) for z in ir(45, 46)})
paths.discard((23, 61))
paths.discard((26, 61))
paths.update({(x, 61) for x in ir(24, 27)})
pond = set()
for z, a, b in [
    (47, 13, 14),
    (48, 12, 18),
    (49, 11, 19),
    (50, 10, 20),
    (51, 10, 21),
    (52, 11, 27),
    (53, 11, 28),
    (54, 13, 20),
    (55, 16, 19),
]:
    for x in ir(a, b):
        if (x, z) not in paths or 22 <= x <= 26 and z in (52, 53):
            pond.add((x, z))
pond.update([(26, 51), (27, 51), (27, 54), (28, 54), (28, 52), (26, 54), (21, 52), (21, 53), (22, 51)])
pond -= {(x, z) for x, z in pond if (x, z) in paths and not (22 <= x <= 26 and 51 <= z <= 54)}
margin = set().union(*(span(*p) for p in pond)) - pond
for x, z in sorted(margin):
    if (x, z) in paths:
        continue
    if get(*world(x, 62, z)) == "water" or g(x, z) < 63:
        flat(x, z, 62, stone() if rng.random() < 0.48 else "grass_block")
    else:
        flat(x, z, 63, grass())
for x, z in sorted(pond):
    if g(x, z) >= 62:
        floor = 60 if 13 <= x <= 19 and 49 <= z <= 53 else 61
        flat(x, z, floor, pick(["clay", "gravel", "stone", "mud"]))
        col(x, z, floor + 1, 62, "water")
    for y in [63, 64, 65]:
        if at(x, y, z) in ("dirt", "grass_block", "short_grass", "tall_grass", "poppy", "dandelion"):
            put(x, y, z, "air")
for x, z in sorted(paths):
    if (x, z) in pond:
        continue
    if z in (61, 62):
        flat(x, z, z + 3, stair("stone_brick", "south"))
    elif z == 40:
        flat(x, z, 63, stair("mud_brick", "south"))
    elif z == 41:
        flat(x, z, 63, "packed_mud")
    else:
        flat(x, z, 63, gravel())
    for y in ir(64, 66):
        if at(x, y, z) in ["oak_leaves", "acacia_leaves", "tall_grass", "short_grass"]:
            put(x, y, z, "air")
for x in ir(22, 26):
    for z in ir(50, 54):
        put(x, 63, z, "spruce_log[axis=z]" if x in (22, 26) else "oak_planks")
        if x in (22, 26):
            if z in (50, 54):
                put(x, 62, z, "spruce_log")
                lamp(x, z)
            else:
                put(x, 64, z, fence("ns", "spruce"))
for z in ir(48, 55):
    for x in [21, 27]:
        if (x, z) not in paths and (x, z) not in pond and g(x, z) < 63:
            flat(x, z, 63, "grass_block")
for x, z in [
    (12, 49),
    (12, 52),
    (14, 50),
    (17, 53),
    (18, 49),
    (19, 52),
    (16, 51),
    (21, 51),
    (27, 53),
    (11, 51),
]:
    if (x, z) in pond:
        put(x, 63, z, "lily_pad")


def lotus(x, z, hue):
    for dx, dz in [(0.23, 0), (-0.23, 0), (0, 0.23), (0, -0.23)]:
        beam(x + 0.36 + dx, 63.09, z + 0.36 + dz, 0.28, 0.105, 0.28, hue + "_concrete")
    for dx, dz in [(0.125, 0.125), (-0.125, 0.125), (0.125, -0.125), (-0.125, -0.125)]:
        beam(x + 0.415 + dx, 63.16, z + 0.415 + dz, 0.17, 0.14, 0.17, hue + "_wool")
    beam(x + 0.42, 63.265, z + 0.42, 0.16, 0.09, 0.16, "yellow_concrete")


for x, z, t in [(12, 52, "pink"), (17, 53, "white"), (18, 49, "pink"), (14, 50, "pink")]:
    assert at(x, 63, z) == "lily_pad"
    lotus(x, z, t)
for x, z in [(12, 51), (17, 50), (20, 52)]:
    if at(x, 61, z) == "water":
        put(x, 61, z, "sea_pickle[pickles=3,waterlogged=true]")
for x, z in [(10, 49), (11, 53), (14, 54), (19, 48), (20, 54), (19, 54), (21, 50)]:
    if (x, z) in paths or (x, z) in pond:
        continue
    if any(at(x + i, 62, z + j) == "water" for i, j in [(1, 0), (-1, 0), (0, 1), (0, -1)]):
        flat(x, z, 62, "grass_block")
        col(x, z, 63, pick([63, 64, 64, 65]), "sugar_cane")
for x, z in [(12, 53), (13, 54), (20, 49), (21, 54), (10, 52), (19, 55), (16, 48), (27, 55)]:
    if (x, z) not in paths | pond and at(x, 63, z) != "sugar_cane":
        flat(x, z, 62, stone())
        put(x, 63, z, slab(pick(["mossy_cobblestone", "andesite", "mossy_stone_brick"])))
for x in ir(14, 18):
    for z in ir(46, 47):
        if (x, z) in pond:
            continue
        flat(x, z, 63, "spruce_planks" if z == 47 else "oak_planks")
for i in range(3):
    put(
        17 - i,
        64,
        47,
        "nina_mc_mod:street_bench_three[style=0,facing=south,color=walnut,lit=true,part=" + str(i) + "]",
    )
for x in (14, 18):
    lamp(x, 47)
for x in (23, 28):
    for z in (61, 62):
        flat(x, z, z + 3, "mossy_stone_bricks")
        put(x, z + 4, z, leaf())
    put(x, 66, 62, "stripped_spruce_log")
    put(x, 67, 62, "lantern")
for x in ir(29, 33):
    for z in ir(47, 51):
        if (x, z) != (31, 50):
            flat(x, z, 63, timber())
        for y in ir(64, 66):
            if at(x, y, z) == "oak_leaves":
                put(x, y, z, "air")
for x in ir(27, 35):
    for z in ir(47, 53):
        for y in ir(67, 71):
            r = ((x - 31.0) ** 2 + 1.25 * (z - 50.0) ** 2 + 2.1 * (y - 68.0) ** 2) ** 0.5
            if r <= 3.65 + rng.uniform(-0.4, 0.4) and at(x, y, z) not in ["oak_log", "oak_wood"]:
                put(
                    x,
                    y,
                    z,
                    pick(
                        ["oak_leaves[persistent=true]"] * 6
                        + ["azalea_leaves[persistent=true]", "birch_leaves[persistent=true]"]
                    ),
                )
for x, z in [(29, 49), (33, 49), (31, 52)]:
    put(x, 67, z, "oak_wood")
    put(x, 66, z, "lantern[hanging=true]")
for x in (30, 32):
    put(
        x,
        64,
        48,
        "nina_mc_mod:dining_stool[color=walnut,facing=" + ("east" if x == 30 else "west") + ",style=9]",
    )
put(
    31,
    64,
    48,
    "nina_mc_mod:dining_table[color=original,facing=north,style=4,length_edge=single,width_edge=single]",
)
beam(31.375, 65.0, 48.38, 0.25, 0.23, 0.25, "terracotta")
beam(31.455, 65.22, 48.46, 0.075, 0.17, 0.075, "green_concrete")
beam(31.38, 65.36, 48.38, 0.24, 0.16, 0.24, "pink_wool")
for x in (31.15, 31.73):
    beam(x, 65.0, 48.38, 0.13, 0.115, 0.13, "white_concrete")
    beam(x + 0.018, 65.114, 48.4, 0.09, 0.012, 0.09, "brown_terracotta")
for x in ir(36, 44):
    for z in ir(53, 59):
        flat(x, z, 63, timber())
        edge = x in (36, 44) or z in (53, 59)
        if edge:
            put(x, 64, z, pick(["stone_bricks", "mossy_stone_bricks", "andesite", "stone_bricks"]))
            for y in ir(65, 67):
                put(x, y, z, "glass")
        if x in (36, 44) and z in (53, 59):
            col(x, z, 64, 67, "stripped_oak_log")
        if z in (53, 59):
            put(x, 67, z, "stripped_spruce_log[axis=x]")
        h = 70 - abs(z - 56)
        if z not in (53, 59):
            put(x, h, z, "glass" if x not in (36, 44) else stair("oak", "south" if z < 56 else "north"))
            if x in (36, 44):
                for y in ir(68, h - 1):
                    put(x, y, z, "glass")
                put(x, h - 1, z, "stripped_oak_wood")
        if z == 56:
            put(x, h, z, "stripped_spruce_log[axis=x]")
for x in (36, 44):
    for z in (54, 57):
        if x == 36:
            col(x, z, 64, 66, "stripped_oak_log")
    box(x, 66, 54, x, 66, 57, "stripped_oak_log[axis=z]")
for z in [55, 56]:
    for y in (64, 65):
        put(
            36,
            y,
            z,
            "oak_door[half="
            + ("lower" if y == 64 else "upper")
            + ",hinge="
            + ("right" if z == 55 else "left")
            + ",facing=west,open=true]",
        )
for z in (54, 57):
    put(35, 66, z, slab("spruce", "top"))
    put(35, 65, z, "lantern[hanging=true]")
for x in (38, 40, 42):
    for z in (54, 55, 57, 58):
        h = 70 - abs(z - 56)
        beam(x + 0.412, h - 0.02, z - 0.03, 0.176, 1.11, 1.06, "stripped_oak_log")
for z in (53, 59):
    beam(36, 65.96, z - 0.025, 9, 0.09, 1.05, "stripped_oak_log")
for x in [38, 42]:
    put(x, 69, 56, "iron_chain")
    put(x, 68, 56, "iron_chain")
    put(x, 67, 56, "lantern[hanging=true]")
for z in (54, 58):
    for x in ir(37, 43):
        if z == 58 and x == 40:
            continue
        put(
            x,
            64,
            z,
            "barrel[facing=" + ("north" if z == 58 else "south") + "]"
            if x in [37, 43]
            else slab("spruce", "top"),
        )
        put(
            x,
            65,
            z,
            "potted_"
            + pick(
                [
                    "cornflower",
                    "oxeye_daisy",
                    "red_tulip",
                    "fern",
                    "pink_tulip",
                    "azalea_bush",
                    "allium",
                    "flowering_azalea_bush",
                    "blue_orchid",
                ]
            ),
        )
    for x in (37, 38, 42, 43):
        put(x, 66, z, slab("oak", "top"))
        put(x, 67, z, pick(["potted_fern", "potted_dandelion", "potted_pink_tulip", "potted_red_tulip"]))
for z, b in [(55, "crafting_table"), (56, "barrel[facing=west]"), (57, "composter[level=4]")]:
    put(43, 64, z, b)
put(43, 65, 56, "potted_azalea_bush")
put(43, 65, 55, "lantern")
put(40, 64, 58, "water_cauldron[level=3]")
for x, z in [(36, 52), (39, 52), (43, 52), (44, 52), (44, 60), (36, 60), (35, 59), (45, 59), (45, 54)]:
    flat(x, z, 63, "grass_block")
    put(x, 64, z, leaf())
for x, z, y in [
    (35, 53, 67),
    (36, 52, 67),
    (37, 52, 67),
    (35, 54, 68),
    (36, 54, 69),
    (37, 54, 69),
    (35, 58, 68),
    (35, 59, 67),
    (36, 58, 69),
    (44, 53, 68),
    (44, 59, 68),
    (44, 52, 67),
    (43, 52, 67),
]:
    put(x, y, z, "flowering_azalea_leaves[persistent=true]")
for x, z in [(35, 53), (36, 52), (44, 52), (35, 59)]:
    for y in (65, 66):
        put(
            x,
            y,
            z,
            "azalea_leaves[persistent=true]" if y == 65 else "flowering_azalea_leaves[persistent=true]",
        )
    if at(x, 64, z) == "air":
        put(x, 64, z, "oak_leaves[persistent=true]")
for x, z in [(35, 58), (35, 53), (37, 52), (42, 52)]:
    if at(x, 64, z) == "air":
        put(x, 64, z, "composter[level=8]")
        put(x, 65, z, "flowering_azalea")
for x in (10, 11, 16, 17, 22, 27, 31, 32, 34, 35):
    if x in (10, 11):
        continue
    z = 42 if x not in (31, 32, 34, 35) else 43
    if (x, z) not in paths:
        flat(x, z, 63, "grass_block")
for z, a, b in [(42, 8, 18), (42, 23, 32), (43, 33, 38)]:
    for x in ir(a, b):
        if (x, z) in paths:
            continue
        flat(x, z, 63, grass())
        if x in (8, 18, 23, 32, 38):
            lamp(x, z)
        elif x in (9, 10, 14, 15, 16, 25, 26, 29, 30, 34, 35, 37):
            put(x, 64, z, leaf())
        else:
            put(x, 64, z, fence("ew"))
for x, z in [(7, 43), (7, 44), (7, 45), (39, 43), (40, 44), (11, 43), (16, 43), (27, 43), (29, 43), (24, 41)]:
    if (x, z) in paths:
        continue
    flat(x, z, 63, grass())
    put(x, 64, z, leaf())
for x, z in [(10, 56), (31, 59), (20, 57), (9, 47), (36, 46), (39, 60), (14, 56), (28, 56)]:
    if (
        (x, z) not in paths
        and (x, z) not in pond
        and at(x, 64, z) in ("air", "short_grass", "dandelion", "poppy")
    ):
        flat(x, z, 63, "mossy_stone_bricks")
        lamp(x, z)
for x, z in [(30, 50), (32, 50), (29, 51), (33, 51)]:
    if at(x, 64, z) == "air":
        put(x, 64, z, "potted_" + pick(["red_tulip", "oxeye_daisy", "cornflower", "fern"]))
for x in ir(23, 31):
    if (x, 42) not in paths:
        h = g(x, 42)
        if h < 62:
            col(x, 42, h + 1, 62, "dirt")
        if (x, 41) not in paths and h < 63 and (x, 41) not in [(24, 41), (26, 41), (29, 41)]:
            flat(x, 41, 62, grass())
            put(x, 63, 41, leaf())
for x, z in [
    (8, 46),
    (11, 53),
    (20, 56),
    (12, 56),
    (13, 59),
    (16, 60),
    (22, 61),
    (29, 61),
    (33, 59),
    (35, 57),
    (30, 53),
    (36, 45),
    (8, 52),
    (26, 48),
    (37, 60),
    (44, 51),
    (6, 49),
    (6, 53),
    (11, 44),
    (21, 47),
    (8, 56),
    (17, 56),
    (31, 43),
]:
    if (x, z) in pond | paths or (x + 5000, z + 4700) in base or (36 <= x <= 44 and 52 <= z <= 59):
        continue
    if (
        at(x, 64, z) in ("air", "short_grass", "tall_grass")
        and at(x, 65, z) not in ["lantern", "oak_leaves"]
        and at(x, 63, z) not in ["water", "lily_pad"]
    ):
        flat(x, z, 63, "stone_bricks")
        lamp(x, z)
for x, z in [
    (6, 49),
    (6, 50),
    (6, 51),
    (5, 54),
    (7, 54),
    (8, 55),
    (9, 56),
    (13, 56),
    (14, 56),
    (15, 56),
    (20, 56),
    (28, 56),
    (30, 56),
    (30, 55),
    (31, 54),
    (9, 47),
    (20, 48),
    (17, 56),
    (27, 48),
    (28, 49),
    (28, 51),
    (11, 55),
    (10, 55),
    (32, 53),
    (32, 52),
]:
    if (
        (x, z) in paths
        or (x, z) in pond
        or at(x, 64, z) not in ("air", "short_grass", "tall_grass", "dandelion", "poppy", "sugar_cane")
    ):
        continue
    if at(x, 62, z) == "water" or at(x, 63, z) in ("lily_pad", "sugar_cane"):
        continue
    flat(x, z, 63, "grass_block")
for x in ir(9, 43):
    for z in ir(43, 62):
        if (x, z) in paths | pond or (x + 5000, z + 4700) in base or at(x, 62, z) == "water":
            continue
        if at(x, 64, z) in ("short_grass", "tall_grass") and g(x, z) == 63:
            put(x, 64, z, "air")
            if at(x, 65, z) == "tall_grass":
                put(x, 65, z, "air")
for x, z in [
    (9, 46),
    (40, 60),
    (44, 61),
    (29, 52),
    (21, 56),
    (12, 56),
    (37, 51),
    (34, 59),
    (17, 43),
    (6, 50),
    (27, 48),
    (26, 46),
    (10, 48),
    (22, 60),
]:
    if (x, z) in paths | pond or (x + 5000, z + 4700) in base:
        continue
    if at(x, 64, z) in ("air", "short_grass", "dandelion", "poppy") and at(x, 63, z) not in (
        "water",
        "lily_pad",
        "sugar_cane",
    ):
        flat(x, z, 63, "moss_block")
        put(x, 64, z, leaf())
beds = [
    (9, 44, 2.6, 1.2),
    (15, 43, 2, 1),
    (26, 43, 2.8, 1),
    (33, 44, 1.5, 0.9),
    (37, 46, 1, 1.3),
    (6, 48, 1.4, 2),
    (6, 53, 1.8, 2.3),
    (10, 56, 1.6, 1.3),
    (12, 55, 1, 1.2),
    (16, 56, 1.9, 1),
    (20, 56, 1.7, 1),
    (14, 60, 3.8, 1.6),
    (20, 61, 2.5, 1.6),
    (22, 62, 1.2, 1.4),
    (30, 61, 2.8, 1.6),
    (34, 60, 2, 1.6),
    (33, 58, 1, 1.3),
    (39, 61, 3.5, 0.9),
    (44, 61, 1.4, 1),
    (28, 48, 1, 1.2),
    (27, 50, 1.5, 1),
    (20, 48, 1.8, 1.3),
    (10, 48, 1, 1.1),
    (28, 55, 1.3, 1.5),
    (32, 53, 1.6, 1.1),
    (33, 51, 1.1, 0.8),
    (29, 52, 1, 0.9),
    (39, 52, 3.2, 1.2),
    (44, 52, 1.2, 1.1),
    (7, 43, 1.2, 1.1),
]
flowers = [
    "pink_tulip",
    "pink_tulip",
    "allium",
    "oxeye_daisy",
    "oxeye_daisy",
    "white_tulip",
    "cornflower",
    "lily_of_the_valley",
    "azure_bluet",
    "pink_petals[flower_amount=4]",
    "wildflowers[flower_amount=3]",
    "flowering_azalea",
    "fern",
]
for bx, bz, w, h in beds:
    for x in ir(max(5, int(bx - w)), min(45, int(bx + w + 1))):
        for z in ir(max(40, int(bz - h)), min(64, int(bz + h + 1))):
            if ((x - bx) / w) ** 2 + ((z - bz) / h) ** 2 > rng.uniform(0.78, 1.5):
                continue
            if (
                (x, z) in paths | pond
                or (x + 5000, z + 4700) in base
                or 36 <= x <= 44
                and 53 <= z <= 59
                or 29 <= x <= 33
                and 47 <= z <= 51
            ):
                continue
            if at(x, 62, z) == "water" or at(x, 63, z) in ("lily_pad", "sugar_cane"):
                continue
            y = max(62, min(g(x, z), 65))
            if at(x, 63, z) in ("grass_block", "moss_block", "rooted_dirt"):
                y = 63
            if at(x, y, z) not in ("grass_block", "moss_block", "rooted_dirt", "dirt"):
                continue
            if at(x, y + 1, z) not in ("air", "short_grass", "tall_grass", "dandelion", "poppy") or at(
                x, y + 2, z
            ) not in ("air", "tall_grass"):
                continue
            if at(x, y + 2, z) == "tall_grass":
                put(x, y + 2, z, "air")
            put(x, y, z, "grass_block")
            m = pick(flowers)
            if rng.random() < 0.18 and z > 45:
                m = "peony"
            elif rng.random() < 0.17:
                m = leaf()
            if m == "peony":
                put(x, y + 1, z, "peony[half=lower]")
                put(x, y + 2, z, "peony[half=upper]")
            else:
                put(x, y + 1, z, m)
for x, z in [(24, 47), (13, 46), (9, 52), (20, 59), (25, 59), (34, 56), (31, 46), (40, 56)]:
    if at(x, 65, z) == "air":
        put(x, 65, z, "light[level=11]")
put(8, 63, 42, "rooted_dirt")
for z in (54, 57):
    put(35, 67, z, "spruce_planks")
    put(35, 66, z, "lantern[hanging=true]")
    put(35, 65, z, "air")
for y in (64, 65, 66):
    put(35, y, 53, "air")
put(35, 63, 53, "packed_mud")
put(33, 64, 51, "air")
put(26, 62, 54, "spruce_fence[waterlogged=true]")
for x in ir(15, 17):
    put(x, 63, 48, "oak_planks")
for x, z in [
    (20, 57),
    (20, 56),
    (36, 46),
    (29, 61),
    (33, 59),
    (26, 48),
    (21, 47),
    (17, 56),
    (31, 43),
    (22, 61),
    (28, 56),
]:
    put(x, 65, z, "air")
    put(
        x,
        64,
        z,
        leaf() if x in [17, 29, 21, 22] else pick(["pink_tulip", "allium", "oxeye_daisy", "white_tulip"]),
    )
    put(x, 63, z, "grass_block")
for x, z in [
    (6, 46),
    (5, 47),
    (6, 51),
    (6, 52),
    (6, 53),
    (7, 54),
    (7, 55),
    (8, 56),
    (9, 57),
    (10, 57),
    (11, 58),
    (12, 59),
    (13, 60),
    (14, 60),
    (15, 60),
    (16, 60),
    (17, 61),
    (18, 61),
    (19, 61),
    (20, 61),
    (21, 61),
    (22, 62),
]:
    if (x, z) in paths:
        continue
    if at(x, 65, z).endswith("_log") or at(x, 66, z).endswith("_log"):
        continue
    h = g(x, z)
    if h >= 64:
        for k in range(64, h):
            put(x, k, z, stone())
        if h >= 65:
            put(x, h - 1, z, pick(["mossy_stone_bricks", "mossy_cobblestone", "moss_block"]))
        if at(x, h + 1, z) in ("short_grass", "air", "dandelion", "poppy", "tall_grass"):
            if at(x, h + 2, z) == "tall_grass":
                put(x, h + 2, z, "air")
            put(x, h, z, "grass_block")
            put(
                x,
                h + 1,
                z,
                pick(
                    [leaf(), "flowering_azalea", "white_tulip", "pink_tulip", "oxeye_daisy", "fern", "allium"]
                ),
            )
for x, z in [
    (5, 47),
    (6, 48),
    (6, 50),
    (7, 53),
    (8, 54),
    (8, 55),
    (9, 56),
    (10, 57),
    (11, 57),
    (12, 58),
    (13, 59),
    (14, 59),
    (15, 59),
    (16, 59),
    (17, 60),
    (18, 60),
    (19, 60),
    (20, 60),
    (21, 60),
    (22, 60),
    (23, 60),
    (23, 61),
    (29, 59),
    (30, 59),
    (32, 58),
    (33, 58),
    (34, 57),
    (32, 56),
    (31, 56),
    (29, 57),
    (28, 57),
    (27, 57),
    (26, 57),
    (23, 57),
    (23, 56),
    (16, 57),
    (17, 57),
    (14, 56),
    (13, 55),
    (11, 54),
    (10, 53),
    (9, 50),
    (10, 49),
    (11, 48),
    (12, 47),
    (13, 47),
    (9, 46),
    (15, 44),
    (16, 44),
    (23, 43),
    (25, 44),
    (29, 44),
    (31, 44),
    (34, 45),
    (36, 47),
    (36, 51),
    (33, 52),
]:
    if (x, z) in [(11, 57), (23, 61)] or at(x, 64, z) == "stripped_spruce_log" or (x, z) in pond:
        continue
    if g(x, z) > 64 and (x, z) not in paths:
        continue
    if (x, z) in paths:
        paths.remove((x, z))
    if at(x, 63, z) in ("sugar_cane", "lily_pad"):
        continue
    flat(x, z, 63, "grass_block")
    if at(x, 65, z) == "lantern":
        put(x, 65, z, "air")
    put(
        x,
        64,
        z,
        pick(
            [
                "moss_carpet",
                "pink_petals[flower_amount=3]",
                "wildflowers[flower_amount=4]",
                "air",
                "air",
                "azalea",
                "oxeye_daisy",
                "air",
                "azalea",
                "grass_block" if x < 10 else "white_tulip",
            ]
        ),
    )
for x, z in [
    (6, 45),
    (6, 46),
    (6, 49),
    (6, 52),
    (7, 56),
    (8, 57),
    (9, 58),
    (11, 59),
    (12, 60),
    (13, 61),
    (16, 61),
    (17, 62),
    (18, 62),
    (20, 62),
    (21, 62),
    (22, 63),
    (23, 63),
    (28, 63),
    (29, 62),
    (30, 62),
    (31, 62),
    (33, 61),
    (35, 60),
    (37, 61),
    (39, 61),
    (42, 60),
    (44, 60),
    (34, 44),
    (32, 44),
    (30, 44),
    (12, 43),
    (14, 43),
    (17, 43),
    (10, 44),
    (13, 45),
    (25, 43),
    (26, 43),
    (27, 43),
    (29, 43),
]:
    y = max(63, g(x, z))
    if (
        (x + 5000, z + 4700) in base
        or (x, z) in paths
        or at(x, y + 1, z) not in ("air", "short_grass", "tall_grass", "dandelion", "poppy")
        or at(x, y, z) not in ("grass_block", "dirt", "moss_block", "air", "short_grass")
    ):
        continue
    flat(x, z, y, "grass_block")
    put(x, y + 1, z, pick([leaf(), "white_tulip", "oxeye_daisy", "pink_tulip", "flowering_azalea", "allium"]))
for x, z in [
    (10, 50),
    (10, 51),
    (11, 49),
    (13, 48),
    (20, 51),
    (19, 53),
    (20, 53),
    (19, 50),
    (13, 53),
    (12, 54),
    (11, 54),
    (15, 55),
    (18, 55),
    (19, 55),
    (10, 52),
    (11, 47),
    (10, 48),
    (21, 49),
    (27, 55),
    (28, 55),
    (29, 54),
]:
    if (x, z) in paths or at(x, 63, z) in ["sugar_cane", "lily_pad", "oak_planks"]:
        continue
    if (x, z) in pond:
        if at(x, 61, z) == "water":
            put(x, 61, z, "seagrass")
        continue
    flat(x, z, 62, stone())
    if at(x, 64, z) in [
        "air",
        "fern",
        "azalea",
        "short_grass",
        "pink_petals[flower_amount=3]",
        "white_tulip",
    ]:
        put(x, 64, z, "air")
        put(
            x,
            63,
            z,
            pick(
                [
                    "moss_block",
                    "mossy_stone_brick_slab",
                    "mossy_cobblestone_slab",
                    "azalea_leaves[persistent=true]",
                ]
            ),
        )
for x, z in [(11, 48), (10, 49), (10, 53), (13, 55), (16, 56), (21, 50), (20, 54)]:
    if (
        (x, z) not in pond | paths
        and at(x, 63, z) != "lily_pad"
        and at(x, 64, z)
        in [
            "air",
            "fern",
            "azalea",
            "white_tulip",
            "pink_tulip",
            "wildflowers[flower_amount=4]",
            "short_grass",
        ]
    ):
        flat(x, z, 63, "grass_block")
        put(x, 64, z, leaf())
for x, z in [
    (16, 44),
    (29, 44),
    (15, 59),
    (20, 60),
    (8, 54),
    (32, 56),
    (34, 57),
    (19, 60),
    (12, 58),
    (17, 60),
    (36, 47),
    (36, 51),
]:
    if (x, z) not in paths and at(x, 63, z) == "grass_block":
        put(x, 64, z, leaf())
for x, z in [
    (6, 47),
    (12, 59),
    (14, 59),
    (18, 60),
    (29, 59),
    (34, 45),
    (33, 58),
    (23, 57),
    (13, 47),
    (27, 57),
]:
    if at(x, 63, z) == "grass_block":
        put(x, 64, z, "air")
for x, z in [
    (13, 56),
    (14, 57),
    (18, 58),
    (19, 59),
    (15, 46),
    (21, 45),
    (11, 46),
    (7, 50),
    (8, 51),
    (10, 55),
    (31, 57),
    (29, 58),
    (34, 53),
    (34, 54),
    (33, 45),
    (23, 55),
    (24, 49),
    (25, 47),
    (26, 60),
    (25, 58),
]:
    if at(x, 63, z) in ("packed_mud", "coarse_dirt", "mud_bricks", "rooted_dirt"):
        put(x, 63, z, pick(["tuff", "gravel", "cobblestone", "andesite"]))
for x in (36, 44):
    put(x, 70, 56, "oak_slab")
    put(x, 69, 56, "stripped_oak_log[axis=x]")
for x in ir(37, 43):
    put(x, 70, 56, slab("oak"))
for x, z in [(37, 53), (42, 53), (36, 54), (43, 53), (38, 59), (44, 57)]:
    if z in (53, 59):
        put(x, 68, z, pick(["azalea_leaves[persistent=true]", "flowering_azalea_leaves[persistent=true]"]))
for x in ir(36, 44):
    if x in (36, 44):
        continue
    put(x, 67, 53, "glass")
    put(x, 67, 59, "glass")
for z in (53, 59):
    beam(36, 67.53, z - 0.075, 9, 0.29, 1.15, "stripped_oak_log")
for x, z in [(36, 53), (43, 53), (36, 59), (44, 59)]:
    put(x, 67, z, "stripped_oak_log")
for x, z in [(38, 53), (40, 53), (42, 53), (38, 59), (40, 59), (42, 59)]:
    beam(x + 0.42, 65, z - 0.04, 0.16, 2.67, 1.08, "stripped_oak_log")
for x, z in [(30, 53), (22, 50), (26, 54), (26, 50), (22, 54), (20, 57)]:
    if at(x, 64, z) == "stripped_spruce_log":
        put(x, 64, z, "spruce_fence")
for x, z in [(5, 51), (10, 58), (14, 60), (21, 61)]:
    if at(x, 64, z) in ["dirt", "stone", "coarse_dirt"]:
        put(x, 64, z, "mossy_stone_bricks")
for x, z in [
    (8, 54),
    (9, 55),
    (34, 57),
    (33, 58),
    (32, 58),
    (34, 53),
    (35, 52),
    (10, 48),
    (31, 56),
    (23, 57),
    (25, 44),
    (33, 52),
    (36, 51),
]:
    put(x, 64, z, "air")
    put(x, 63, z, "packed_mud")
    paths.add((x, z))
for x in [38, 39]:
    col(x, 48, 59, 61, "stone")
    put(x, 62, 48, "dirt")
    put(x, 63, 48, "grass_block")
    put(x, 64, 48, "oxeye_daisy" if x == 39 else "pink_tulip")
for x, z, v in [
    (37, 49, "allium"),
    (39, 49, "pink_tulip"),
    (39, 50, "peony"),
    (40, 49, "flowering_azalea"),
    (41, 50, "oxeye_daisy"),
    (37, 50, "azure_bluet"),
    (40, 48, "pink_petals[flower_amount=4]"),
    (39, 47, "flowering_azalea_leaves[persistent=true]"),
    (30, 52, "lily_of_the_valley"),
    (31, 53, "white_tulip"),
    (28, 52, "pink_tulip"),
    (16, 56, "allium"),
    (10, 43, "oxeye_daisy"),
    (17, 43, "pink_tulip"),
    (24, 43, "pink_tulip"),
    (18, 56, "pink_petals[flower_amount=4]"),
    (31, 60, "pink_petals[flower_amount=3]"),
    (35, 61, "peony"),
    (29, 60, "oxeye_daisy"),
    (41, 51, "white_tulip"),
]:
    if (
        (x, z) in paths | pond
        or at(x, 63, z) not in ("grass_block", "moss_block")
        or at(x, 64, z) not in ["air", "short_grass", "dandelion", "poppy"]
        or at(x, 65, z) != "air"
    ):
        continue
    if v == "peony":
        put(x, 64, z, "peony[half=lower]")
        put(x, 65, z, "peony[half=upper]")
    else:
        put(x, 64, z, v)
for p, b in list(blocks.items()):
    if b == old(p) and (
        b in ("grass_block", "air", "dirt", "water") or not region.block(*p).get("properties")
    ):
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
        "stone",
        "tall_grass",
        "acacia_leaves",
        "oak_leaves",
        "dandelion",
        "poppy",
        "bush",
    ), (p, old(p))
name = "Moss-Garden.zip"
ns = "moss_garden"
title = "苔湾水屋 · 后花园"
paused = "后花园暂缓施工，场地有人、未加载或地形已变。"
dependencies = ["moss_quay"]
display_tag = "garden_craft"
players = []
finish = []
players.append(
    "execute if entity @a[x=5005,y=59,z=4740,dx=40,dy=14,dz=22] run return run function moss_garden:pause"
)
guards = set(blocks)
for x in ir(36, 44):
    for z in ir(53, 59):
        for y in ir(63, 70):
            guards.add(world(x, y, z))
for x, z in paths:
    for y in ir(64, 65):
        guards.add(world(x, y, z))
