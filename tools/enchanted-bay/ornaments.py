"""Display meshes in metres. Every component uses the existing enamel atlas."""

from world import art, pi, sin, cos, degrees


def arch(name, radius, spring, tint):
    m = art.Model(name, radius + spring)
    for side in (-1, 1):
        x = side * radius
        m.box(x, spring / 2, 0, 0.42, spring, 0.38, "cream")
        for h, width in ((0.25, 0.75), (0.61, 0.58), (spring - 0.08, 0.68)):
            m.box(x, h, 0.04, width, 0.22, 0.56, tint)
    for i in range(48):
        a = pi * (i + 0.5) / 48
        for r, thickness, depth, color in (
            (radius, 0.44, 0.4, "cream"),
            (radius + 0.26, 0.09, 0.45, tint),
            (radius - 0.19, 0.075, 0.46, "gold"),
        ):
            m.box(
                r * cos(a),
                spring + r * sin(a),
                0.02,
                thickness,
                (r + thickness / 2) * pi / 48 + 0.004,
                depth,
                color,
                "z",
                degrees(a),
            )
    m.box(0, spring + radius, 0.17, 0.42, 0.76, 0.38, "honey", "z", 45)


def design():
    arch("palace_arch", 4.84, 4.55, "brass")
    arch("arcade_arch", 1.67, 2.44, "teal")
    m = art.Model("pendant", 4)
    m.box(0, -0.79, 0, 0.064, 1.58, 0.064, "brass")
    for r, y in ((0.38, -1.55), (1.32, -2.18), (0.78, -2.75)):
        m.ring(r, y, 0.087, 0.116, "gold", 48)
        for j in range(8):
            a = pi * j / 4
            x, z = r * sin(a), r * cos(a)
            m.box(x, y + 0.156, z, 0.116, 0.27, 0.116, "sun")
            m.box(x, y - 0.19, z, 0.097, 0.28, 0.097, "mist", "y", 45)
    m.box(0, -2.25, 0, 0.15, 1.52, 0.15, "brass")
    m.box(0, -3.15, 0, 0.44, 0.44, 0.4, "sun", "z", 45)
    for j in range(8):
        a = pi * j / 4
        m.box(0.66 * sin(a), -1.88, 0.66 * cos(a), 0.069, 0.083, 1.49, "brass", "y", degrees(a), 26)

    m = art.Model("lancet", 4)
    m.box(0, 0, 0, 2.47, 3.67, 0.095, "navy")
    for s in (-1, 1):
        for i in range(3):
            x = s * (0.21 + i * 0.388)
            m.box(x, -0.15, 0.055, 0.319, 3.1 - 0.22 * i, 0.048, ["blue", "sky", "aqua"][i])
            for j in range(4):
                m.box(x, 0.89 - 0.61 * j, 0.104, 0.179, 0.179, 0.04, "mist", "z", 45)
        m.box(1.29 * s, 0, 0.03, 0.12, 3.92, 0.22, "cream")
    for i in (-1, 0, 1):
        m.box(i * 0.77, 0, 0.11, 0.048, 3.71, 0.052, "gold")
    m.hoop(0.48, 0.13, 0.077, 0.06, "gold", 40, 0, 1.14)
    m.box(0, 1.14, 0.17, 0.46, 0.46, 0.05, "sun", "z", 45)
    for y in (-1.94, 1.94):
        m.box(0, y, 0.033, 2.87, 0.17, 0.35, "cream")

    m = art.Model("finial", 3)
    m.box(0, 1.4, 0, 0.091, 2.8, 0.091, "brass")
    for h, r in ((0.18, 0.52), (0.38, 0.42), (0.77, 0.23), (1.32, 0.14)):
        m.ring(r, h, r, 0.27, "gold", 32)
    for j in range(8):
        a = j * pi / 4
        m.box(0.39 * sin(a), 2.47 + 0.39 * cos(a), 0, 0.12, 0.76, 0.12, "honey", "z", -degrees(a))
    m.box(0, 2.47, 0, 0.37, 0.37, 0.28, "sun", "z", 45)

    m = art.Model("gantry", 5)
    m.box(-2.95, 2.75, 0, 0.19, 5.5, 0.19, "dark")
    m.box(0, 5.36, 0, 6.08, 0.19, 0.19, "dark")
    m.beam(-2.95, 4.2, -1.7, 5.36, 0, 0.1, 0.104, "brass")
    for s in (-1, 1):
        m.box(s * 1.4, 4.72, 0, 0.58, 1.32, 0.35, "navy")
        for i, c in enumerate(("jade", "amber", "cherry")):
            m.box(s * 1.4, 4.32 + 0.4 * i, 0.211, 0.27, 0.27, 0.107, c, "z", 45, bright=i == 0)

    m = art.Model("block_tower", 5)
    for i, tint in enumerate(("cherry", "sky", "honey")):
        y = 1.03 + 2.01 * i
        m.box(0, y, 0, 2, 2, 2, tint)
        for s in (-1, 1):
            m.box(0.87 * s, y, 1.008, 0.12, 1.87, 0.075, "cream")
            m.box(0, y + 0.87 * s, 1.008, 1.64, 0.12, 0.075, "cream")
        for j in range(i + 1):
            m.box((j - i / 2) * 0.49, y, 1.05, 0.32, 0.32, 0.099, "sun", "z", 45)
    m.box(0, 6.16, 0, 1.18, 0.27, 1.18, "jade", "y", 45)

    m = art.Model("cable_lights", 7)
    for j in range(24):
        a, b = j / 24, (j + 1) / 24
        m.beam(a * 14 - 7, -1.15 * sin(a * pi), b * 14 - 7, -1.15 * sin(b * pi), 0, 0.046, 0.05, "dark")
        if j % 2:
            m.box(
                a * 14 - 7,
                -1.15 * sin(a * pi) - 0.13,
                0,
                0.158,
                0.23,
                0.158,
                ["red", "sun", "aqua", "amber"][j // 2 % 4],
                "y",
                45,
                bright=True,
            )

    m = art.Model("shell_medallion", 3)
    for j in range(9):
        a = (j - 4) * pi / 11
        m.box(
            0.77 * sin(a),
            0.77 * cos(a),
            0.027 * j,
            0.46,
            1.68,
            0.12,
            "warm" if j % 2 else "gold",
            "z",
            -degrees(a),
        )
    m.box(0, 0.21, 0.37, 0.52, 0.52, 0.33, "sun", "z", 45)

    # Brass field telescope with three legs and a stepped enamel barrel.
    m = art.Model("telescope", 2)
    for j in range(3):
        a = 2 * pi * j / 3
        m.box(0.27 * sin(a), 0.61, 0.27 * cos(a), 0.076, 1.31, 0.083, "wood", "y", degrees(a), 25)
    for z, r, h, c in (
        (-0.57, 0.071, 0.21, "navy"),
        (-0.24, 0.13, 0.48, "gold"),
        (0.25, 0.17, 0.51, "brass"),
        (0.55, 0.212, 0.16, "gold"),
        (0.641, 0.17, 0.045, "aqua"),
    ):
        m.box(0, 1.38 + 0.21 * z, z, 2 * r, 2 * r, h, c, "x", -12)
    m.box(0, 1.18, 0, 0.29, 0.33, 0.29, "brass")

    m = art.Model("figurehead", 4)
    for j in range(7):
        r = 1.55 - 0.184 * j
        m.ring(r, 0.44 + j * 0.24, 0.29, 0.257, "teal" if j % 2 else "gold", 48)
    for j in range(8):
        a = j * pi / 4
        m.box(0.66 * sin(a), 2.49, 0.66 * cos(a), 0.53, 1.74, 0.49, "honey", "y", degrees(a), -38)
    m.box(0, 2.51, 0, 0.93, 0.93, 0.88, "sun", "z", 45)
    m.box(0, 3.44, 0, 0.13, 1.68, 0.13, "brass")
    m.box(0, 4.24, 0, 0.63, 0.63, 0.42, "sun", "z", 45)

    m = art.Model("station_roof", 7)
    for j in range(32):
        a = pi * (j + 0.5) / 32
        m.box(5.42 * cos(a), 1.84 * sin(a), 0, 0.22, 0.56, 6.8, "mist" if j % 4 else "white", "z", degrees(a))
    for s in (-1, 1):
        for j in range(48):
            a, b = pi * j / 48, pi * (j + 1) / 48
            m.beam(5.48 * cos(a), 1.84 * sin(a), 5.48 * cos(b), 1.84 * sin(b), 3.43 * s, 0.16, 0.18, "aqua")
    for x in (-5.38, 5.38):
        m.box(x, -2.49, 0, 0.24, 5, 0.26, "white")
        m.box(x, -2.51, 0.15, 0.096, 4.78, 0.041, "aqua", bright=True)
