"""Silhouettes and planted verges. Reserve the actual ride and parade envelopes."""

from park import *
from rides import rides
from scipy.ndimage import distance_transform_edt, binary_propagation


def skylines():
    # Ridge vents and cross gables, seen from the elevated rides as well as from the street.
    for s in (-1, 1):
        for i in range(6):
            z = 244 + i * 18
            h = next(j for j in range(20, 5, -1) if get(26 * s, j, z) != air)
            roof = get(26 * s, h, z)
            for t in range(5):
                box(19 * s, h + t, z - 5 + t, 33 * s, h + t, z + 5 - t, roof)
            box(18 * s, h + 5, z, 34 * s, h + 5, z, "dark_prismarine" if i % 2 else "polished_deepslate")
            for d in (-1, 1):
                x = (20 if i % 2 else 22) * s
                box(x - 1, h - 1, z + d * 4, x + 1, h + 1, z + d * 4, cream)
                place(x, h + 1, z + d * 4, glass)
                box(x - 1, h + 2, z + d * 4, x + 1, h + 2, z + d * 4, "dark_prismarine_slab")
            if i % 2:
                box(s * 31, h, z + 4, s * 32, h + 6, z + 5, brick)
                box(s * 31, h + 7, z + 4, s * 32, h + 7, z + 5, "polished_andesite_slab")
    # Fluted silver roofs, recessed skylights and an open ring on the theatre skyline.
    for x, z, r in [(-150, 21, 12), (-267, 100, 9), (-375, -36, 13), (-330, 86, 10)]:
        for h in range(9):
            radius = r * sqrt(1 - (h / 9) ** 2)
            disc(x, z, h + 16, radius, glass if h % 3 else quartz, ratio=0.78)
            if h % 3 == 1:
                disc(x, z, h + 16, radius + 0.34, lan, radius - 0.56, ratio=0.78)
        disc(x, z, 25, 3, "cyan_concrete")
        disc(x, z, 26, 2, lan)
        display("rose", x, 20, z + r * 0.81, 0, 1.24, 1.48)
    for x, z, r in [(-107, -276, 13), (-97, 294, 15), (438, 118, 11)]:
        for h in range(7):
            box(x - r, 16 + h, z - 8 + h, x + r, 16 + h, z + 8 - h, blue if x < 0 else "red_terracotta")
        for s in (-1, 1):
            turret(x + s * r, z + 8, 3, 20, 28, "cut_sandstone", teal, 14)
        display("clock", x, 18, z + 8.71, 0, 1.18)
    # Rooftop plant rooms and water towers at varied heights.
    for i in range(9):
        for z in (-282, -256):
            x = 162 + i * 14
            if z == -256 and x < 210:
                continue
            h = next(j for j in range(42, 7, -1) if get(x, j, z) != air)
            box(x - 3, h + 1, z - 3, x + 1, h + 2, z + 1, "light_gray_concrete")
            if i % 2:
                for u in (-1, 1):
                    for v in (-1, 1):
                        box(x + u * 2, h + 1, z + v * 2, x + u * 2, h + 4, z + v * 2, wood)
                disc(x, z, h + 5, 3.1, "spruce_planks", h=4)
                for j in (5, 8, 9):
                    disc(x, z, h + j, 3.2, teal)
                disc(x, z, h + 10, 1.5, "dark_prismarine")
            else:
                box(x - 2, h + 3, z - 1, x - 1, h + 6 + i % 4, z, brick)
                place(x - 1, h + 7 + i % 4, z, lan)
    # A rock crown above the indoor flight show. Keep the original ceiling and portals.
    for x, z, y, r in [(384, 396, 15, 8), (396, 394, 15, 8), (391, 401, 15, 7)]:
        for j in range(r * 2):
            rr = max(1.4, r * (1 - j / (r * 2)) ** 0.62)
            disc(x + round(1.4 * sin(j * 0.39)), z, y + j, rr, "tuff" if j % 3 else "andesite")
            if j % 4 == 1:
                disc(x, z, y + j, rr + 0.32, "moss_block", rr - 0.78)


def plantings():
    # Identify remnants of cut trees. Keep every crown connected to a standing trunk.
    trunk = ID("oak_log")
    stem = A[64:77] == trunk
    for h in range(1, 10):
        gap = stem[h] & ~stem[h - 1] & (A[63 + h] == ID(air))
        if gap.any():
            A[64 + h, gap] = ID(air)
            stem[h, gap] = False
    crown = A[67:77]
    leaf_ids = [i for i, k in enumerate(palette) if "_leaves[" in k]
    foliage = np.isin(crown, leaf_ids)
    support = crown == trunk
    support[0] |= np.isin(A[66], leaf_ids)
    support[-1] |= np.isin(A[77], leaf_ids)
    live = binary_propagation(support, mask=foliage | support)
    crown[foliage & ~live] = ID(air)

    rng = random.Random(11307)
    neutral = {air, "poppy", "cornflower", "allium", "short_grass", "azure_bluet"}
    empty = np.array([k in neutral for k in palette])[A[64]]
    available = (A[63] == ID(grass)) & empty & (A[65:76].max(axis=0) == 0)
    for cells in entities.values():
        for e in cells:
            x, y, z = map(math.floor, e["Pos"][1][1])
            if 79 <= y < 96:
                available[z - Z + north, x - X + west] = False
    for ride in rides.values():
        for a, h, b, _ in ride["frames"]:
            if h < 0:
                continue
            x, z = round(a) + west, round(b) + north
            available[z - 3 : z + 4, x - 3 : x + 4] = False
    for segment in plan["roads"] + [plan["parade"]]:
        for (x, z), (u, v) in zip(segment["pointsXZ"], segment["pointsXZ"][1:]):
            steps = max(abs(u - x), abs(v - z), 1)
            for i in range(steps + 1):
                a = round(x + i * (u - x) / steps) - X + west
                b = round(z + i * (v - z) / steps) - Z + north
                available[max(0, b - 4) : b + 5, max(0, a - 4) : a + 5] = False
    room = distance_transform_edt(available)
    reserved = np.zeros_like(available)

    def reserve(x, z, r):
        i, j = x + west, z + north
        if room[j, i] < r + 1 or reserved[j - r : j + r + 1, i - r : i + r + 1].any():
            return False
        reserved[j - r : j + r + 1, i - r : i + r + 1] = True
        return True

    beds = trees = 0
    for i in range(17000):
        x, z = rng.randint(-414, 482), rng.randint(-319, 419)
        if not (-100 < x < 110 and 216 < z < 352) and i < 1800:
            r = rng.randint(4, 7)
            if not reserve(x, z, r + 1):
                continue
            disc(x, z, -1, r + 1, "moss_block")
            disc(x, z, 0, r, leaves, ri=r - 0.92, ratio=0.84)
            for k in range(5):
                a = 2 * pi * k / 5
                disc(
                    x + round(0.47 * r * sin(a)),
                    z + round(0.43 * r * cos(a)),
                    0,
                    r * 0.28,
                    "red_tulip" if beds % 2 else "pink_tulip",
                )
            place(x, 0, z, lan)
            beds += 1
            continue
        if not reserve(x, z, 4):
            continue
        # Tall cypresses along the eastern shore, flowering trees on the southern lawns.
        if x > 171 and z > 33:
            box(x, 0, z, x, 6, z, "oak_log")
            for y in range(3, 12):
                disc(x, z, y, 2.45 - 0.2 * (y - 3), leaves)
            box(x, 0, z, x, 9, z, "oak_log")
        else:
            tree(x, z, 1 if z > 0 and trees % 4 == 0 else 2 if trees % 5 == 0 else 3)
        trees += 1
    print("Added garden beds", beds, "trees", trees)


def finish():
    skylines()
    plantings()
