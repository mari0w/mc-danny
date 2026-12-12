"""Low-rise service rooms. Coordinates are relative to the palace."""

from park import *

# Buildings go on the verge. The third column is the connection to the walkway.
SITES = [
    ("Guest Services", -60, 337, -60, 351),
    ("Family Care", 55, 330, 39, 343),
    ("Garden Rest", -137, 140, -132, 158),
    ("Restrooms", -265, 55, -263, 35),
    ("Restrooms", -133, -148, -132, -130),
    ("Garden Rest", 6, -182, 0, -162),
    ("Restrooms", 212, -170, 204, -172),
    ("Restrooms", 357, 151, 350, 170),
    ("First Aid", 277, 215, 291, 219),
    ("Restrooms", 149, 307, 146, 319),
    ("Garden Rest", 74, 83, 65, 86),
]


def fixture(item, facing, style=0):
    return f"nina_mc_mod:street_{item}[facing={facing},style={style},lit=false]"


def door(x, z):
    for y, half in enumerate(("lower", "upper")):
        place(x, y, z, f"birch_door[facing=north,hinge=left,half={half},open=false,powered=false]")


def install():
    for name, x, z, j, k in SITES:
        wc = name == "Restrooms"
        rest = name == "Garden Rest"
        w = 4 if wc else 5 if rest else 6
        # Do not plough straight through the rooms when the road is behind them.
        if k < z:
            side = -1 if j < x else 1
            pivot = x + side * (w + 4)
            path((x, z + 7), (pivot, z + 7), 2)
            path((pivot, z + 7), (pivot, k), 2)
            path((pivot, k), (j, k), 2)
        else:
            path((x, z + 7), (j, k), 2)
        prepare(x, z, w + 1, 6, quartz)
        box(x - w, 5, z - 4, x + w, 5, z + 4, cream)
        for i in range(4):
            box(x - w - 1, 6 + i, z - 5 + i, x + w + 1, 6 + i, z + 5 - i, teal if i else "dark_prismarine")
        for s in (-1, 1):
            for a in (-1, 1):
                box(x + w * s, 0, z + a * 4, x + w * s, 5, z + a * 4, "quartz_pillar")
                place(x + s * 2, 5, z + a * 2, lan)
            display("beacon", x + s * (w - 1), 0, z + 5)
        text(x, 4.18, z + 4.61, name, 1.48, 0, 0.85)
        if rest:
            for s in (-1, 1):
                for dz in (-2, 2):
                    place(x + 3 * s, 0, z + dz, fixture("cozy_seat", "west" if s > 0 else "east"))
            continue
        walls(x, z, 0, w, 4, 5, "white_terracotta")
        for s in (-1, 1):
            box(x + s * w, 3, z - 2, x + s * w, 3, z + 2, "white_stained_glass")
            box(x + s * w, 0, z + 4, x + s * w, 4, z + 4, "quartz_pillar")
            box(x + s * w, 0, z - 4, x + s * w, 4, z - 4, "quartz_pillar")
        if wc:
            door(x, z + 4)
            place(x, 0, z - 3, "nina_mc_mod:toilet[color=original,facing=south,style=1]")
            for s in (-1, 1):
                box(x + s * 2, 0, z - 3, x + s * 2, 2, z - 2, "smooth_quartz")
        else:
            box(x - 1, 0, z + 4, x + 1, 2, z + 4, air)
            display("arcade_arch", x, 0, z + 4.51, 0, 0.91)
            box(x - 2, 0, z - 1, x + 1, 0, z - 1, "birch_planks")
            if name == "Guest Services":
                place(x - 2, 1, z - 1, fixture("books_fixtures", "south", 1))
                for a in range(-4, 5, 2):
                    place(x + a, 0, z - 3, "barrel[facing=south,open=false]")
                    place(x + a, 1, z - 3, "barrel[facing=south,open=false]")
                place(x - 5, 0, z + 1, "cartography_table")
                place(x + 4, 0, z + 2, fixture("cozy_seat", "west"))
                continue
            for a in (-2, 0):
                place(x + a, 1, z - 1, fixture("pharmacy_goods", "south", 0 if a else 3))
            for a in (-2, 0, 2):
                place(x + a, 0, z - 3, "barrel[facing=south,open=false]")
            for a, part in ((1, "head"), (2, "foot")):
                place(x - 5, 0, z + a, "white_bed[facing=north,occupied=false,part=" + part + "]")
            place(x - 3, 0, z + 2, fixture("cozy_seat", "east"))
        place(x + w - 1, 0, z + 1, "nina_mc_mod:washbasin[color=original,facing=west,flowing=false,style=2]")
        place(x + w, 2, z + 1, "light_gray_stained_glass")


def storefronts():
    wares = [
        "bakery_goods",
        "florist_goods",
        "dessert_goods",
        "books_fixtures",
        "toy_goods",
        "tea_goods",
        "market_goods",
        "books_fixtures",
        "dessert_goods",
        "toy_goods",
        "books_fixtures",
        "cafe_goods",
    ]
    for k, product in enumerate(wares):
        s = 1 if k >= 6 else -1
        z = 244 + 18 * (k % 6)
        front = "west" if s > 0 else "east"
        for t in (-1, 1):
            if k:
                for i in (3, 5):
                    place(
                        29 * s,
                        1,
                        z + t * i,
                        fixture(product, front, i % 3 if product != "books_fixtures" else 1),
                    )
            box(29 * s, 0, z + 3 * t, 29 * s, 0, z + 6 * t, "stripped_birch_wood")
            if k == 6:
                box(31 * s, 0, z + 3 * t, 31 * s, 2, z + 6 * t, "barrel[facing=west,open=false]")
            # Stone window boxes sit clear of the entrance and stairs.
            box(15 * s, 0, z + 4 * t, 15 * s, 0, z + 6 * t, "moss_block")
            for off in (4, 5, 6):
                place(15 * s, 1, z + t * off, "pink_tulip" if k % 2 else "white_tulip")
        if k == 3:
            for a in (-5, 0, 5):
                display("clock", 31.4 * s, 2.15, z + a, 90 * s, 0.61)
        if k == 10:
            place(31 * s, 0, z, "jukebox[has_record=false]")
        if k == 7:
            display("telescope", 30 * s, 0, z + 1, 90 * s)
