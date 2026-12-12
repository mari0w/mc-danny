"""Visible set pieces for queue rooms and trackside views. No per-tick entities."""

from attractions import *


def queues():
    for k, _, x, z, *_ in indoor:
        material = dict(
            hot="cyan_terracotta",
            pirates="dark_oak_planks",
            soar="cut_sandstone",
            pan="dark_prismarine",
            pooh="stripped_oak_wood",
            buzz="blue_concrete",
        )[k]
        # Alternate the openings in the two queue lanes. The central path stays accessible.
        for s in (-1, 1):
            for i, d in enumerate((-9, -4, 1, 6)):
                left, right = (5, 11) if i % 2 else (7, 13)
                box(x + 5 * s, 0, z + d, x + 13 * s, 0, z + d, air)
                box(x + s * left, 0, z + d, x + s * right, 0, z + d, material)
                for a in (left, right):
                    place(x + s * a, 1, z + d, "lantern" if k in ("soar", "pirates", "pooh") else "end_rod")
            for a in range(2, 15):
                place(x + a * s, -1, z + 9, material)
            for d in (-6, 0, 7):
                box(x + 14 * s, 0, z + d, x + 14 * s, 11, z + d, material)
                place(x + 14 * s, 5, z + d, lan)
            if k == "hot":
                box(x + s * 4, 0, z + 4, x + s * 8, 0, z + 4, "polished_andesite")
                box(x + s * 4, 1, z + 4, x + s * 5, 1, z + 4, "black_stained_glass_pane[east=true,west=true]")
                display("dispatcher", x + 6 * s, 0, z + 3)
                display("clock", x + 8 * s, 5.63, z - 11.32, 0, 0.95)
                text(x + s * 6, 2.41, z + 4, "DISPATCH 0" + str(1 + (s > 0)), 0.88, 0)
                for a in range(7, 14, 2):
                    box(x + s * a, 0, z - 11, x + s * (a + 1), 2, z - 11, "barrel[facing=south,open=false]")
            elif k == "soar":
                for d in (-8, -3, 2, 7):
                    for h in range(5):
                        box(x + (14 - h) * s, 7 + h, z + d, x + 14 * s, 7 + h, z + d + 2, "cut_sandstone")
                    place(x + 11 * s, 9, z + d, "shroomlight")
                    display("lantern", x + 11 * s, 0, z + d + 0.6, 0, 0.81)
                display("heron", x + 5 * s, 1, z - 4, 0, 1.82)
            elif k == "pirates":
                display("telescope", x + 8 * s, 1, z + 6, 24 * s)
                display("figurehead", x + 8 * s, 1, z - 4)
                for d in (-7, 0, 6):
                    box(x + 11 * s, 0, z + d, x + 11 * s, 11, z + d, wood)
                    display("buoy", x + 11 * s, 4, z + d + 0.68)
                display("compass", x + 9 * s, 6, z - 11.43, 0, 2)
            elif k == "pan":
                display("galleon", x + 9 * s, 6.2, z + 1, 90 * s, 1.92)
                box(x + 9 * s, 7, z + 1, x + 9 * s, 11, z + 1, iron)
                display("clock", x + s * 9, 7, z - 11.43, 0, 1.4)
                for a in range(6, 13):
                    place(x + s * a, 0, z - 10, "bookshelf")
            elif k == "pooh":
                for d in (-8, 0, 7):
                    a = x + 12 * s
                    box(a, 0, z + d, a, 9, z + d, "oak_log")
                    for y, r in ((7, 2), (8, 3), (9, 3), (10, 2)):
                        disc(a, z + d, y, r, "flowering_azalea_leaves[persistent=true]")
                    for j in (-1, 1):
                        place(a + j, 6, z + d, "shroomlight")
                display("honey_pot", x + 9 * s, 1.64, z + 1)
            else:
                for d in (-6, 0, 6):
                    box(x + s * 8, 8, z + d, x + s * 8, 11, z + d, "sea_lantern")
                    display("rose", x + s * 8, 7, z + d, 0, 0.79)
                display("launch_frame", x + 9 * s, 1, z - 4, 0, 0.72)
        if k in ("pan", "soar", "buzz"):
            for a in range(-10, 11):
                for d in range(-10, 11):
                    h = (a * 73 + d * 5 + a * d * 41) % 37
                    place(x + a, 12, z + d, lan if h < 2 else "blue_concrete" if h < 4 else "black_concrete")
        if k == "soar":
            display("ranger", x + 3, 0, z + 5)
            text(x, 5.5, z, "SKY PASS", 1.53, 0)
        if k == "hot":
            display("gantry", x, 0, z + 8)
            text(x, 7.3, z + 13.54, "METRO POLICE", 1.61, 0)


def trackside():
    # Trace the actual spline. Keep an open 5 m corridor inside the light ribbons.
    for i, (a, h, c, yaw) in enumerate(rides["tron"]["frames"][6:42]):
        u, v = round(a), round(c)
        if i % 4 == 1:
            display("launch_frame", a, h, c, yaw, 1, 1.77)
        box(u - 1, round(h) + 6, v - 4, u + 1, round(h) + 6, v + 4, "black_concrete")
        for s in (-1, 1):
            box(u, 0, v + s * 5, u, round(h) + 6, v + s * 5, "black_concrete")
            place(u, round(h) + 3, v + s * 5, lan if i % 6 == 0 else "cyan_concrete")
    # Reflections around the river bend. Inset the light sources below the surface.
    for i, (a, h, c, yaw) in enumerate(rides["voyage"]["frames"][91:157]):
        u, v = round(a), round(c)
        for s in (-1, 1):
            if i % 8 == 0:
                display("crystal_flower", u, -0.85, v + s * 3, yaw, 1.35)
                place(u, -3, v + s * 3, lan)
            if 11 <= i <= 56:
                r = (i + 3 * s) % 7
                box(u, -2, v + s * 5, u, 6 + r // 2, v + s * 5, "mossy_cobblestone" if r == 1 else "tuff")
                if i % 8 == 0:
                    box(u, 0, v + s * 4, u, 2 + i % 3, v + s * 4, "amethyst_block")
                    place(u, 3 + i % 3, v + s * 4, lan)
        if 11 <= i <= 56:
            box(u, 7, v - 5, u, 8, v + 5, "tuff")
            if i % 7 == 0:
                for j in (-2, 0, 2):
                    place(u, 7, v + j, lan)
                    place(u, 6, v + j, "amethyst_cluster[facing=down]")
    for a in (-62, -50):
        display("crystal_flower", a, 8.9, -49, 0, 1.76)


def cast():
    for s in (-1, 1):
        display("conductor", s * 6, 0, 377)
        display("baker", s * 30, 0, 244 if s < 0 else 280, 90 * s)
    for t in (-1, 1):
        display("confection", 29, 1, 280 + t * 4, 90)
    for x, z in ((291, 268), (287, 305), (303, 50)):
        if get(x, -1, z) not in (water, air) and get(x, 0, z) == air:
            display("ranger", x, 0, z, 0, 1)
    display("conductor", -60, 0, 335)
    display("dispatcher", -324, 0, 93)
    for k, _, x, z, *_ in indoor:
        display("ranger" if k in ("soar", "pooh") else "conductor", x - 4, -38, z + 21, 0)


def install():
    import shows

    shows.performers()
    queues()
    trackside()
    cast()
    for i in range(9):
        for zz in (-57, -27):
            xx = 64 + 3 * i
            if get(xx, 1, zz) == leaves:
                place(
                    xx,
                    2,
                    zz,
                    "flowering_azalea_leaves[persistent=true]" if i % 2 else "cherry_leaves[persistent=true]",
                )
    for s in (-1, 1):
        for i in (3, 7, 11, 15):
            x = 387 + s * i
            box(x, 12, 0, x + 1, 15, 1, "sandstone")
            box(x, 5, 1, x, 5, 2, wood)
            place(x, 4, 2, "soul_lantern[hanging=true]")
    # A courtyard with individual coloured lamps beside the maze exit.
    for i in range(8):
        a = i * pi / 4
        x, z = round(97 + 4 * sin(a)), round(-56 + 4 * cos(a))
        if x < 95 or get(x, 0, z) != air:
            continue
        place(x, 0, z, "cut_sandstone")
        display("confection", x, 1, z, 45 * i, 0.85)
