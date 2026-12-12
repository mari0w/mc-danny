"""Original animal reliefs. Two tile galleries face the same walking court."""

from world import *

NAMES = ("rat", "ox", "tiger", "hare", "dragon", "snake", "horse", "goat", "monkey", "rooster", "dog", "pig")
COATS = (
    "grey",
    "toast",
    "amber",
    "white",
    "jade",
    "leaf",
    "leather",
    "cream",
    "brown",
    "coral",
    "cinnamon",
    "peach",
)


def relief(kind, fur, index):
    m = art.Model("tile_" + kind, 2)
    b = m.box
    # Individual mosaic courses follow the circular stone surround.
    m.hoop(1.19, 0, 0.149, 0.157, "cream", 48)
    m.hoop(1.09, 0.066, 0.073, 0.092, "gold", 48)
    for i in range(-7, 8):
        w = sqrt(1.065**2 - (i * 0.137) ** 2)
        b(0, i * 0.137, -0.014, 2 * w, 0.132, 0.034, ("navy", "teal", "marine")[(i + index) % 3])
    for i in range(12):
        a = i * pi / 6
        b(0.967 * sin(a), 0.967 * cos(a), 0.054, 0.071, 0.071, 0.041, "gold", "z", 45)
    b(0, -0.48, 0.111, 0.789, 0.299, 0.105, fur)
    b(0, -0.07, 0.13, 1.072, 0.817, 0.132, fur)
    b(0, 0.303, 0.119, 0.811, 0.22, 0.118, fur)
    b(0, -0.339, 0.212, 0.628, 0.344, 0.115, "cream" if kind != "pig" else "coral")
    for s in (-1, 1):
        b(0.224 * s, 0.004, 0.219, 0.097, 0.156, 0.058, "navy")
        b(0.21 * s, 0.048, 0.253, 0.042, 0.049, 0.026, "white")
        if kind in ("rat", "monkey", "tiger"):
            for size, c, z in ((0.409, fur, 0.091), (0.24, "warm", 0.146)):
                b(
                    s * (0.611 if kind == "monkey" else 0.49),
                    0.138 if kind == "monkey" else 0.39,
                    z,
                    size,
                    size,
                    0.103,
                    c,
                    "z",
                    45,
                )
        if kind in ("ox", "goat", "dragon"):
            b(s * 0.524, 0.404, 0.17, 0.172, 0.492, 0.142, "gold", "z", -43 * s)
            b(s * 0.667, 0.625, 0.189, 0.127, 0.245, 0.149, "cream", "z", s * 17)
            b(s * 0.613, 0.084, 0.12, 0.314, 0.189, 0.131, fur, "z", s * 28)
        if kind in ("horse", "pig", "hare"):
            b(s * 0.321, 0.536, 0.086, 0.231, 0.68 if kind == "hare" else 0.38, 0.136, fur, "z", -s * 17)
            b(
                s * 0.34,
                0.6,
                0.155,
                0.1,
                0.411 if kind == "hare" else 0.19,
                0.046,
                "peach" if kind == "hare" else "wine",
                "z",
                -s * 17,
            )
        if kind == "dog":
            b(s * 0.55, 0.072, 0.168, 0.218, 0.701, 0.189, "cocoa", "z", s * 23)
        if kind == "tiger":
            for d in (0, 0.191):
                b(s * 0.445, -0.143 - d, 0.215, 0.21, 0.056, 0.045, "dark", "z", s * 21)
        if kind == "dragon":
            m.beam(0.16 * s, -0.36, 0.755 * s, -0.196, 0.298, 0.039, 0.035, "gold")
            b(0.249 * s, 0.24, 0.209, 0.293, 0.067, 0.077, "amber", "z", s * 18)
        if kind in ("pig", "horse", "ox"):
            b(0.149 * s, -0.329, 0.285, 0.075, 0.113, 0.036, "cocoa")
    if kind in ("horse", "tiger"):
        for i in (-1, 0, 1):
            b(0.187 * i, 0.343, 0.194, 0.083, 0.348 - 0.087 * abs(i), 0.062, "dark", "z", -i * 18)
    elif kind == "goat":
        b(0, -0.618, 0.19, 0.249, 0.249, 0.108, "white", "z", 45)
    elif kind == "rooster":
        for i in (-1, 0, 1):
            b(0.207 * i, 0.51 - 0.056 * abs(i), 0.113, 0.219, 0.383, 0.103, "red", "z", -21 * i)
        b(0, -0.267, 0.274, 0.293, 0.292, 0.12, "honey", "z", 45)
    elif kind == "snake":
        for i in range(6):
            b(0.31 * sin(i * pi / 3), 0.37 + i * 0.076, 0.109, 0.259, 0.133, 0.11, "lime")
        b(0, -0.566, 0.283, 0.051, 0.307, 0.052, "red")
        for s in (-1, 1):
            b(s * 0.055, -0.721, 0.274, 0.053, 0.143, 0.042, "red", "z", s * 39)
    if kind not in ("pig", "horse", "ox", "rooster", "snake"):
        b(0, -0.246, 0.286, 0.208, 0.129, 0.057, "cocoa")
    if kind == "hare":
        for s in (-1, 1):
            b(0.061 * s, -0.474, 0.297, 0.109, 0.144, 0.067, "white")


def build():
    # Leave both ends of the gallery open, maintaining a central east/west route.
    for i, kind in enumerate(NAMES):
        relief(kind, COATS[i], i)
        j = i % 6
        x = 33 + 6 * j
        s = -1 if i < 6 else 1
        z = 140 + s * (8 if j in (0, 5) else 10 if j in (1, 4) else 11)
        yaw = 0 if s < 0 else 180
        box(x - 2, -1, z, x + 2, -1, z - s * 4, "chiseled_sandstone")
        box(x - 2, 0, z, x + 2, 3, z, "smooth_sandstone")
        box(x - 2, 4, z, x + 2, 4, z, "dark_prismarine_slab")
        for a in (-2, 2):
            box(x + a, 0, z, x + a, 3, z, "quartz_pillar")
            place(x + a, 3, z - s, "sea_lantern")
            place(x + a, 0, z - s, leaves)
        display("tile_" + kind, x, 2.03, z - s * 0.62, yaw, 1, 0.66)
        text(x, 0.478, z - s * 0.565, kind.upper(), 0.89, yaw, 0.36)
        if j < 5:
            box(x + 3, 0, z, x + 3, 2, 140 + s * (10 if j < 3 else 8), leaves)
        for t in range(-1, 2):
            place(x + t, -1, z - s * 3, teal if t else lan)
    display("compass", 51, 1.95, 140, 0, 0.88)
    box(50, 0, 139, 52, 0, 141, quartz)
    place(51, 1, 140, "quartz_pillar")
    text(51, 3.24, 140, "ZODIAC GARDEN", 1.27)
