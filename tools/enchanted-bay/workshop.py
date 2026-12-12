"""Ride-specific bodies and staff. Dimensions in world blocks, front at +Z."""

from world import *
from copy import deepcopy


def staff():
    # Ground to eyes 1.57 m. Leave the walkable centre line free.
    for name, coat, trim, hair in [
        ("conductor", "teal", "gold", "brown"),
        ("baker", "white", "cherry", "cocoa"),
        ("ranger", "leather", "jade", "cinnamon"),
        ("dispatcher", "navy", "sky", "dark"),
    ]:
        m = art.Model(name, 2)
        b = m.box
        for s in (-1, 1):
            b(0.125 * s, 0.071, 0.04, 0.212, 0.142, 0.345, "dark")
            b(0.125 * s, 0.407, 0, 0.204, 0.57, 0.245, "navy")
            b(s * 0.314, 1.032, 0, 0.147, 0.26, 0.209, coat, "z", s * 8)
            b(s * 0.324, 0.823, 0.078, 0.156, 0.223, 0.189, coat, "x", -35)
            b(s * 0.324, 0.761, 0.167, 0.165, 0.061, 0.186, trim, "x", -35)
            b(s * 0.32, 0.697, 0.211, 0.148, 0.149, 0.152, "warm")
        b(0, 0.921, 0, 0.465, 0.594, 0.319, coat)
        b(0, 0.764, 0, 0.49, 0.087, 0.343, "dark")
        b(0, 0.76, 0.182, 0.121, 0.072, 0.031, "brass")
        for i in range(3):
            b(0, 0.883 + 0.077 * i, 0.167, 0.029, 0.029, 0.021, "gold")
        b(0.131, 1.086, 0.166, 0.133, 0.057, 0.019, "cream")
        b(0, 1.214, 0, 0.364, 0.091, 0.377, trim)
        b(0, 1.479, 0, 0.434, 0.455, 0.413, "warm")
        b(0, 1.53, -0.189, 0.453, 0.425, 0.123, hair)
        for s in (-1, 1):
            b(0.2 * s, 1.566, -0.008, 0.063, 0.204, 0.372, hair)
            b(0.094 * s, 1.542, 0.211, 0.049, 0.073, 0.027, "dark")
            b(0.085 * s, 1.563, 0.228, 0.019, 0.021, 0.009, "white")
            b(0.128 * s, 1.471, 0.209, 0.049, 0.033, 0.019, "peach")
        b(0, 1.428, 0.212, 0.091, 0.016, 0.014, "cocoa")
        b(0, 1.708, 0, 0.49, 0.104, 0.473, hair)
        if name == "baker":
            b(0, 1.764, 0, 0.494, 0.176, 0.475, "white")
            for i in (-1, 0, 1):
                b(0.176 * i, 1.881 - 0.037 * abs(i), 0, 0.243, 0.173, 0.58, "cream")
        else:
            b(0, 1.713, 0.07, 0.709 if name == "ranger" else 0.51, 0.042, 0.647, coat)
            b(0, 1.793, 0, 0.532, 0.126, 0.502, coat)
            b(0, 1.742, 0, 0.54, 0.047, 0.514, trim)
            b(0, 1.818, 0.26, 0.071, 0.07, 0.022, "honey", "z", 45)


def vehicle(key, src):
    model = art.Model(key, art.models[src].scale)
    model.parts = deepcopy(art.models[src].parts)
    return model


def design():
    staff()
    # A riveted jade elephant airship. The small ears do not conceal the pilot.
    m = vehicle("jade_airship", "pod")
    b = m.box
    b(0, 0.013, 1.019, 0.97, 0.681, 0.736, "teal")
    b(0, 0.235, 1.091, 0.873, 0.348, 0.63, "jade")
    for i in range(9):
        a = i * pi / 13
        b(
            0,
            0.03 - 0.34 * sin(a),
            1.358 + 0.37 * (1 - cos(a)),
            0.206 - 0.009 * i,
            0.141,
            0.139,
            "marine" if i % 2 else "aqua",
            "x",
            -degrees(a),
        )
    for s in (-1, 1):
        b(0.52 * s, 0.09, 0.973, 0.33, 0.608, 0.18, "jade", "y", s * 23)
        b(0.59 * s, 0.102, 1.018, 0.148, 0.338, 0.172, "honey", "y", s * 23)
        b(0.253 * s, 0.176, 1.421, 0.094, 0.116, 0.041, "navy")
        b(0.239 * s, 0.208, 1.444, 0.034, 0.027, 0.018, "cream")
        b(0.239 * s, -0.118, 1.498, 0.083, 0.081, 0.355, "cream", "x", -21)
        for i in range(3):
            b(
                s * (0.846 + 0.243 * i),
                -0.043 + 0.052 * i,
                -0.1 - 0.13 * i,
                0.666,
                0.077,
                0.944 - 0.169 * i,
                "brass" if i == 0 else "jade",
                "z",
                s * 14,
            )
    b(0, 0.409, 1.17, 0.09, 0.073, 0.15, "brass")
    # Two rows of inset chevrons, wheels covered by full skirts, no roof at eye level.
    m = vehicle("patrol", "pod")
    b = m.box
    for s in (-1, 1):
        b(0.646 * s, -0.21, 0, 0.245, 0.581, 2.258, "dark")
        b(0.761 * s, -0.027, 0, 0.049, 0.17, 2.153, "honey")
        for i in range(4):
            b(s * 0.79, -0.023, -0.62 + i * 0.36, 0.015, 0.181, 0.117, "navy", "x", 29)
        b(s * 0.473, 0.183, -0.788, 0.296, 0.127, 0.247, "sky" if s < 0 else "coral", bright=True)
        b(s * 0.464, -0.04, 1.13, 0.319, 0.124, 0.054, "sun")
        b(s * 0.332, 0.299, 0.41, 0.058, 0.38, 0.069, "dark", "x", -26)
    b(0, 0.432, 0.47, 0.73, 0.06, 0.07, "honey")
    b(0, -0.152, 1.009, 1.48, 0.42, 0.208, "navy")
    for i in range(5):
        b(0, -0.231 + i * 0.047, 1.125, 0.48, 0.016, 0.026, "brass")
    m = vehicle("galleon", "boat")
    for s in (-1, 1):
        for j in range(3):
            m.box(
                s * (0.69 + 0.029 * j), -0.303 + 0.14 * j, 0, 0.112, 0.16, 2.16, "cherry" if j == 2 else "cocoa"
            )
        for j in range(7):
            m.box(s * 0.81, -0.023, j * 0.286 - 0.856, 0.048, 0.052, 0.052, "gold")
        m.box(s * 0.711, 0.111, -0.771, 0.065, 0.444, 0.065, "brass")
        m.box(s * 0.711, 0.33, -0.771, 0.147, 0.167, 0.147, "sun")
    m.box(0, 0.031, 1.49, 0.29, 0.31, 0.35, "gold", "x", 18)
    m = vehicle("honey_pot", "pod")
    for i, r in enumerate((0.79, 0.93, 0.99, 0.99, 0.89, 0.76, 0.86)):
        m.ring(r, -0.58 + i * 0.13, 0.138, 0.134, "amber" if i == 5 else "gold" if i in (0, 6) else "toast", 40)
    for i in range(12):
        a = i * pi / 6
        m.box(
            0.98 * sin(a), -0.091, 0.98 * cos(a), 0.119, 0.22 + 0.082 * (i % 3), 0.092, "honey", "y", degrees(a)
        )
    m = vehicle("spring_car", "train")
    for j in range(6):
        m.hoop(0.443, -0.918 - j * 0.103, 0.056, 0.052, "brass", 22, 0, -0.104)
    for s in (-1, 1):
        m.box(s * 0.62, 0.029, 0.64, 0.199, 0.171, 0.61, "cherry")
        m.box(s * 0.639, 0.096, -0.57, 0.22, 0.23, 0.43, "honey")
    m = art.Model("launch_frame", 6)
    for s in (-1, 1):
        for tint, d in [("navy", 0.356), ("aqua", 0.158)]:
            z = 0.152 if tint == "aqua" else 0
            m.box(3.33 * s, 1.31, z, d, 4.62, d, tint, bright=bool(z))
            m.beam(3.33 * s, 3.59, 1.87 * s, 5.03, z, d, d, tint)
        m.box(s * 2.92, 0.53, 0, 0.5, 0.088, 0.4, "sun")
    m.box(0, 5.03, 0, 3.87, 0.32, 0.32, "navy")
    m.box(0, 5.03, 0.144, 3.87, 0.113, 0.131, "aqua", bright=True)
    m = art.Model("crystal_flower", 2)
    for j in range(9):
        a = 2 * pi * j / 9
        m.box(
            0.38 * sin(a),
            0.34,
            0.38 * cos(a),
            0.201,
            0.91,
            0.208,
            "aqua" if j % 2 else "mist",
            "y",
            degrees(a),
            32,
            bright=True,
        )
    m.box(0, 0.24, 0, 0.37, 0.409, 0.37, "sun", "y", 45)
    m = art.Model("confection", 2)
    for i in (-1, 0, 1):
        for j in (0, 1):
            x, z = 0.51 * i, (j - 0.5) * 0.43
            for k in range(5):
                m.box(
                    x,
                    k * 0.097 + 0.063,
                    z,
                    0.342,
                    0.091,
                    0.31,
                    ("warm", "coral", "jade", "cherry", "sky")[(k + j + i) % 5],
                    "y",
                    k * 17,
                )
            m.box(x, 0.521, z, 0.4, 0.07, 0.379, "cream")
            m.box(x, 0.588, z, 0.106, 0.097, 0.102, "gold")

    # Spinner cars rotate tangentially. Local +X points from the seat to the central shaft.
    m = vehicle("jetpack", "pod")
    for s in (-1, 1):
        for h, w, tint in (
            (-0.33, 0.334, "navy"),
            (-0.11, 0.39, "marine"),
            (0.23, 0.409, "mist"),
            (0.49, 0.334, "amber"),
            (0.65, 0.22, "sky"),
        ):
            m.box(0.683 * s, h, -0.41, w, 0.31, w, tint, "y", 45)
        m.box(0.683 * s, -0.522, -0.41, 0.257, 0.072, 0.257, "aqua", bright=True)
        m.box(0.45 * s, 0.051, 0.399, 0.095, 0.55, 0.102, "navy", "x", -18)
        m.box(0.45 * s, 0.334, 0.412, 0.12, 0.104, 0.28, "leather", "x", 14)
    m.box(0, 0.469, -0.52, 0.69, 0.371, 0.128, "dark")
    m.box(0, 0.69, -0.52, 0.521, 0.109, 0.16, "aqua", bright=True)
    for name, r, tint in [("jetpack", 12, "aqua"), ("jade_airship", 9, "gold")]:
        m = art.models[name]
        scale = m.scale
        m.scale = r
        for part in m.parts:
            for key, v in ((part, "from"), (part, "to"), (part.get("rotation", {}), "origin")):
                if v in key:
                    key[v] = [round(8 + (q - 8) * scale / r, 5) for q in key[v]]
        m.box(r / 2, -0.297, 0, r - 0.21, 0.209, 0.273, "brass" if r == 9 else "mist")
        for s in (-1, 1):
            m.box(r / 2, -0.244, 0.146 * s, r - 0.6, 0.062, 0.048, tint, bright=True)
        for j in range(4):
            m.box(0.92 + j * (r - 2) / 4, -0.29, 0, 0.21, 0.323, 0.389, "teal")
        m.beam(0.62, -0.282, r - 1, 0.171, 0, 0.12, 0.143, "gold" if r == 9 else "navy")
    m = art.Model("orbital_hub", 7)
    for i in range(-8, 9):
        r = sqrt(3.76**2 - (i * 0.433) ** 2)
        tint = "aqua" if abs(i) == 2 else "mist" if i >= 0 else "blue"
        m.ring(r, 4.36 + i * 0.433, 0.379, 0.454, tint, 40)
    m.ring(4, 4.37, 0.123, 0.123, "sun", 56)
    for i in range(12):
        a = i * pi / 6
        m.box(3.91 * sin(a), 4.39, 3.91 * cos(a), 0.33, 0.34, 0.33, "amber", "y", degrees(a))
    m.box(0, 8.43, 0, 0.213, 1.55, 0.213, "sky")
    m.box(0, 9.23, 0, 0.36, 0.36, 0.36, "sun", "y", 45)
