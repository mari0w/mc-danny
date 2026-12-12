"""Architecture, functional approaches and original show scenery."""

from attractions import *
import services
import hosts


def palace_and_gate():
    for side in (-1, 1):
        rot = 0 if side == 1 else 180
        display("palace_arch", 0, 0, side * 16.6, rot, 1, 2)
        for xx in (-17, -12, 12, 17):
            box(xx - 1, 0, side * 14, xx + 1, 14, side * 16, "pink_terracotta")
            display("lancet", xx, 11.8, side * 16.53, rot, 0.86)
        for i in (-1, 1):
            display("finial", side * 22, 33.9, i * 14, 0, 0.94, 2)
            display("arcade_arch", side * 14, 0, 368 + i * 6.6, 0 if i > 0 else 180, 1.16)
            for xx in (32, 43):
                display("arcade_arch", side * xx, 0, 368 + i * 6.6, 0 if i > 0 else 180, 1.16)
        display("finial", side * 22, 39.9, 0, 0, 1.08, 2)
        for zz in (-9, 0):
            for h in (0, 8):
                # Ribbed arches spanning from pillar to pillar.
                display("palace_arch", side * 8, h, zz + 4.46, 90, 0.78)
        display("finial", side * 9, 21.94, 368, 0, 0.73, 1.7)
        display("finial", side * 51, 21.94, 368, 0, 0.73, 1.7)
        for zz in (0, -9, 9):
            display("lancet", side * 21.39, 11.63, zz, -90 * side, 0.94)
        for i in range(19):
            a = pi * i / 43
            x = round(side * (9 + 42 * sin(a)))
            z = round(39 + 39 * cos(a))
            if i % 3 == 0:
                display("beacon", x, 0, z, dist=0.73)
            if i % 2 == 0 and abs(x) > 15 and z > 65:
                flower(x, z + 3, 2)
        for j in range(5):
            x = side * (17 + j * 8)
            for z in (386, 403):
                disc(x, z, -1, 3.1, "moss_block")
                disc(x, z, 0, 3.1, leaves, ri=2.3)
                for a, b in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
                    place(x + a, 0, z + b, "red_tulip" if j % 2 else "white_tulip")
    # Central golden compass medallion in a deep blue coffered ceiling.
    for h in (7, 15):
        for z in (-8, 0, 8):
            disc(0, z, h, 3.5, "blue_glazed_terracotta")
            disc(0, z, h, 3.6, gold, ri=3.1)
            display("pendant", 0, h, z, 0, 0.94)
            for a, b in ((0, 0), (-2, -1), (2, -1), (2, 1), (-2, 1)):
                place(a, h, z + b, lan)
    # South viewing stalls leave a 13-block opening in the middle.
    for s in (-1, 1):
        for dx in range(8, 26):
            z = 46 - round((dx - 8) ** 2 / 80)
            for j in (0, 2, 4):
                place(dx * s, 0, z + j, "crimson_stairs[facing=south]")
        for j in (9, 16, 24):
            display("shell_medallion", s * j, 1.68, 38, 0, 0.7)
            box(s * j, 0, 37, s * j, 2, 37, cream)


def bridge_and_ship():
    # Keep all changes local to the walking strip. One half block per step.
    box(290, 0, 261, 361, 13, 267, air)
    for x in range(290, 362):
        if x < 311:
            half = min(16, max(0, x - 293))
        elif x <= 340:
            half = 16 - round(4 * sin(pi * (x - 311) / 29))
        else:
            half = max(0, 16 - (x - 342))
        y = (half - 1) // 2
        deck = "spruce_slab" if half % 2 else plank
        if x < 311 or x > 340:
            box(x, -1, 263, x, y - 1, 265, wood)
        box(x, y, 263, x, y, 265, deck)
        for z in (262, 266):
            place(x, y, z, wood)
            # A continuous collision wall regardless of fence updates.
            box(x, y + 1, z, x, y + 2, z, "brown_stained_glass")
            if x % 4 == 1:
                box(x, y, z, x, y + 2, z, wood)
                place(x, y + 3, z, "lantern")
            if x in (309, 311, 339, 341):
                box(x, 0, z, x, 12, z, wood)
                place(x, 13, z, lan)
    for a, b in [((291, 264), (268, 245)), ((360, 264), (377, 245))]:
        path(a, b, 2, plank)
    # The gangway terminates at the only gap in the ship's rail.
    for x in (305, 311):
        for z in range(50, 92):
            box(x, -2, z, x, -1, z, plank)
            place(x, 0, z, "spruce_fence[north=true,south=true]")
    for x in range(305, 318):
        for z in (92, 98):
            if z == 92 and 305 < x < 311:
                continue
            h = max(0, (x - 312) // 2)
            box(x, -1, z, x, h - 1, z, plank)
            place(x, h, z, "spruce_fence[east=true,west=true]")
    for x in range(314, 351):
        for z in range(89, 102):
            if get(x, 1, z) != plank:
                continue
            if x <= 318 and 93 <= z <= 97:
                continue
            if any(get(x + dx, 1, z + dz) != plank for dx, dz in ((0, 1), (0, -1), (1, 0), (-1, 0))):
                place(x, 2, z, "spruce_fence[north=true,south=true,east=true,west=true]")
    for x in (322, 332, 342):
        for s in (-1, 1):
            line(x, 12, 95, x + s * 6, 3, 95 + s * 3, "dark_oak_fence")
            display("beacon", x + 2, 2, 95 + 3 * s)
    display("telescope", 346, 2, 95, -90, 1.06)
    display("telescope", 329, 2, 98, 0)
    display("shell_medallion", 350.53, 0, 95, -90, 1.1)
    # The planned railway toward the city is not yet connected.
    for x in range(-608, -516):
        box(x, -19, 465, x, -2, 479, stone)
        box(x, -1, 465, x, -1, 479, cream)
        for z in (465, 479):
            box(x, 0, z, x, 1, z, quartz)
    box(-608, 0, 465, -608, 1, 479, quartz)
    text(-607, 2.75, 472, "EAST BAY  →", 1.4, -90)


def avenues():
    # Light strings, oversized building blocks and striped crosswalks.
    for z in (-211, -189, -155):
        x = -232
        for s in (-1, 1):
            box(x + 7 * s, 0, z, x + 7 * s, 6, z, wood)
            place(x + 7 * s, 7, z, lan)
            display("block_tower", x + 10 * s, 0, z + 2, 0, 0.88)
        display("cable_lights", x, 6.6, z)
    for x, z in ((166, -226), (188, -232), (226, -181)):
        for j in range(-4, 5, 2):
            box(x + j, -1, z - 2, x + j, -1, z + 2, "white_concrete")
            box(x + j + 1, -1, z - 2, x + j + 1, -1, z + 2, "gray_concrete")
        display("gantry", x, 0, z - 3)
    # Stacked scale cues: tiny storefronts, regular doors, tall transoms.
    for i in range(9):
        x = 162 + i * 14
        for z in (-282, -256):
            if z == -256 and x < 210:
                continue
            display("arcade_arch", x, 0, z + 5.64, 0, 0.97)
            display("lancet", x, 8.9, z + 5.62, 0, 1.1)
            for s in (-1, 1):
                box(x + s * 3, 1, z + 5, x + s * 3, 2 + (i % 3), z + 5, "cyan_stained_glass")
                place(x + s * 3, 4 + i % 3, z + 5, lan)
            text(
                x,
                4.94,
                z + 5.79,
                ["POST", "BLOOMS", "ICE", "WATER", "BAKERY", "TRAM", "MARKET", "NEWS", "CAFÉ"][i],
                1.12,
                0,
                0.62,
            )
    # Flowing blue canopy and the covered ramp outside the ride envelope.
    for j in range(3):
        display("station_roof", -359, 5, -76 + 7 * j, 0)
    for s in (-1, 1):
        box(-359 + 4 * s, -1, -78, -359 + 4 * s, -1, -58, teal)
        for j in range(5):
            place(-359 + 4 * s, -1, -78 + 5 * j, lan)
    # Mine entrance braces, gems, and a real rock tunnel.
    frames = rides["mine"]["frames"]
    for i in range(117, 152):
        x, y, z, _ = frames[i]
        u, h, v = round(x), round(y), round(z)
        disc(u, v, h + 4, 4, "tuff", h=3)
        if i % 7 == 0:
            place(u, h + 4, v, lan)
            for s in (-1, 1):
                box(u, 0, v + 4 * s, u, h + 4, v + 4 * s, wood)
                place(u, h + 2, v + 3 * s, "emerald_block" if i % 2 else "amethyst_block")
    # Clear after adding every support so curved sections keep two full blocks.
    for a, h, c, _ in frames:
        box(
            round(a) - 1,
            math.floor(h - 0.15),
            round(c) - 1,
            round(a) + 1,
            math.floor(h + 2.7),
            round(c) + 1,
            air,
        )
    # Rapids: staggered cliff faces, suspended mist and a contained curtain of water.
    for j in range(7):
        x = 336 + j
        high = 21 - abs(j - 3) * 2
        box(x, 0, 316, x, high, 316, "cyan_stained_glass")
        box(x, 0, 315, x, high, 315, water)
        place(x, high + 1, 315, "moss_block")
        place(x, 0, 317, lan)
    for x in (335, 343):
        box(x, 0, 315, x, 22, 316, "tuff")
    for x, z in [(250, 301), (288, 303), (318, 315), (357, 319), (371, 329), (319, 372), (268, 367)]:
        river = rides["river"]["frames"]
        while min(hypot(x - a, z - c) for a, h, c, yaw in river) < 11:
            z += -1 if z < 340 else 1
        for j in range(9):
            disc(x, z, j, 6 - 0.47 * j, "moss_block" if j == 8 else "tuff" if j % 2 else "andesite")
        box(x, 9, z, x, 12, z, "oak_log")
        for y, r in ((12, 2.4), (13, 2.8), (14, 1.65)):
            disc(x, z, y, r, leaves)
    for x, z in [(60, -28), (89, -54), (75, -42)]:
        display("shell_medallion", x, 2.24, z, 0, 0.72)


def interiors():
    for k, title, x, z, model, wall, front, sound, n in indoor:
        if k == "hot":
            for off in (-15, 15):
                display("gantry", x + off, -38, z - 11)
        if k == "pirates":
            for off in (-27, 27):
                display("shell_medallion", x + off, -26, z - 30, 0, 1.83)
                display("figurehead", x + off, -38, z + 22, 0, 1.3)
        if k == "pan":
            for s in (-1, 1):
                display("clock", x + 16 * s, -26, z - 22, 0, 1.65)
                display("finial", x + 16 * s, -23, z - 24, 0, 1.32)
        if k == "pooh":
            for s in (-1, 1):
                display("block_tower", x + 20 * s, -38, z - 24, 0, 0.88)
                display("gardener", x + 17 * s, -32, z + 5, 0, 1.2)
        if k == "soar":
            for s in (-1, 1):
                display("heron_wave", x + 12 * s, -23, z, 90 * s, 2.4)
                display("heron_wave", x + 14 * s, -22, z + 2, 90 * s, 1.8)
        for s in (-1, 1):
            display("beacon", x + 7 * s, -38, z + 20)
            display("lancet" if k in ("pan", "pirates") else "compass", x + 9 * s, 7, z + 12.64, 0, 1.1)


def finish():
    palace_and_gate()
    bridge_and_ship()
    avenues()
    interiors()
    services.install()
    services.storefronts()
    path((197, 328), (197, 323), 2, plank)
    hosts.place_hosts()
