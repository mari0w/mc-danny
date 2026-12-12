"""Modular wildlife and architecture. All dimensions are in world blocks, nose points along +Z."""

from pathlib import Path
from math import sin, cos, pi, degrees, atan2, hypot
import sys, json, io, random
from PIL import Image

sys.path.insert(1, str(Path(__file__).resolve().parents[1] / "golden-terraces"))
import art
from art import Model, models

COLORS = dict(
    cream="fff1cf",
    white="fff9ef",
    black="241f26",
    gold="f5b43c",
    amber="dd832c",
    brown="7a4125",
    cocoa="49291e",
    leather="ab602c",
    tan="d99e65",
    clay="b87959",
    sand="edd19e",
    grey="929197",
    fog="b9b8b7",
    slate="59616a",
    charcoal="383736",
    pink="e89992",
    coral="fa7064",
    red="c93728",
    green="659044",
    moss="345c35",
    lime="96c052",
    aqua="49c8c0",
    blue="196cc0",
    navy="1d3443",
    teal="167873",
    jade="289789",
    wood="ad703e",
    brass="e1a657",
    sun="fff1ad",
    purple="946c80",
    ash="75635b",
    rose="fcabbb",
)
art.palette = COLORS
species = "rhino zebra ostrich elephant giraffe lion tiger snow_leopard cheetah panda red_panda golden_monkey gibbon deer koala kangaroo emu wombat hippo otter flamingo crocodile sea_lion penguin toucan parrot python tortoise capybara lemur".split()
# shoulder height of body centre, breadth, height, length, head breadth, cheek and underside
proportions = {
    "rhino": (1.16, 1.48, 1.32, 2.86, 1.02, "grey", "fog"),
    "zebra": (1.27, 0.82, 0.97, 1.68, 0.59, "white", "black"),
    "elephant": (1.97, 2.13, 2.12, 3.67, 1.78, "grey", "slate"),
    "giraffe": (2.29, 1.04, 1.26, 2.06, 0.68, "gold", "brown"),
    "lion": (0.94, 0.87, 0.88, 1.92, 0.8, "tan", "brown"),
    "tiger": (0.95, 0.85, 0.86, 1.98, 0.82, "amber", "black"),
    "snow_leopard": (0.78, 0.72, 0.71, 1.54, 0.65, "fog", "slate"),
    "cheetah": (0.88, 0.68, 0.67, 1.61, 0.56, "gold", "cocoa"),
    "panda": (0.88, 1.02, 1.06, 1.63, 0.96, "white", "black"),
    "red_panda": (0.47, 0.53, 0.56, 0.96, 0.55, "leather", "cocoa"),
    "golden_monkey": (0.64, 0.52, 0.64, 0.63, 0.54, "gold", "amber"),
    "gibbon": (0.68, 0.52, 0.69, 0.61, 0.5, "charcoal", "cream"),
    "deer": (1.03, 0.62, 0.77, 1.38, 0.52, "leather", "cream"),
    "koala": (0.5, 0.59, 0.68, 0.54, 0.61, "grey", "cream"),
    "kangaroo": (1.06, 0.7, 1.05, 0.89, 0.53, "clay", "cream"),
    "wombat": (0.55, 0.79, 0.74, 1.14, 0.65, "ash", "tan"),
    "hippo": (1.12, 1.65, 1.53, 2.88, 1.41, "purple", "pink"),
    "otter": (0.36, 0.46, 0.42, 1.18, 0.49, "brown", "cream"),
    "crocodile": (0.35, 0.81, 0.51, 2.05, 0.72, "green", "moss"),
    "sea_lion": (0.54, 0.76, 0.79, 1.61, 0.62, "slate", "fog"),
    "tortoise": (0.37, 0.84, 0.49, 1.04, 0.36, "green", "moss"),
    "capybara": (0.6, 0.64, 0.73, 1.12, 0.58, "wood", "brown"),
    "lemur": (0.56, 0.43, 0.55, 0.67, 0.48, "grey", "white"),
}
birds = {
    "ostrich": ("charcoal", "cream", 1.18),
    "emu": ("ash", "navy", 1.03),
    "parrot": ("red", "blue", 0.63),
    "toucan": ("black", "gold", 0.68),
    "flamingo": ("coral", "rose", 0.87),
    "penguin": ("navy", "white", 0.87),
}


def animal(s, p):
    m = Model(s + "_" + str(p), 5 if s == "giraffe" else 4 if s == "elephant" else 3)
    b = m.box
    step = [0, 1, 0, -1][p]
    feed = p == 2

    def bar(x, y, z, Y, Z, w, c):
        b(
            x,
            (y + Y) / 2,
            (z + Z) / 2,
            w,
            w,
            hypot(y - Y, z - Z) + 0.02,
            c,
            "x",
            degrees(atan2(y - Y, Z - z)),
        )

    if s == "python":
        for j in range(31):
            t = j * 0.46
            r = 1.1 - j * 0.022
            b(
                r * sin(t),
                0.13 + j * 0.019,
                r * cos(t),
                0.43,
                0.28,
                0.29,
                ["green", "moss", "gold", "moss"][j % 4],
                "y",
                degrees(t),
            )
        bar(0.42, 0.68, 0.12, 1.18 + step * 0.1, 0.46, 0.28, "green")
        b(0.42, 1.21 + step * 0.1, 0.57, 0.41, 0.27, 0.5, "lime")
        for a in [-1, 1]:
            b(0.42 + a * 0.186, 1.24 + step * 0.1, 0.7, 0.07, 0.09, 0.09, "black")
            if feed:
                b(0.42 + 0.04 * a, 1.16, 0.94, 0.03, 0.03, 0.28, "red", "y", a * 10)
        return
    if s in birds:
        c, t, k = birds[s]
        long = s in ["ostrich", "emu", "flamingo"]
        fl = s == "flamingo"
        peng = s == "penguin"

        def f(x, y, z, w, h, d, c, a=0):
            b(k * x, k * y, k * z, k * w, k * h, k * d, c, "x", a)

        y = 1.18 if long else 0.63 if peng else 0.5
        f(
            0,
            y,
            0,
            0.81 if long else 0.68,
            0.77 if long else 0.95 if peng else 0.69,
            1.12 if long else 0.62,
            c,
        )
        f(0, y - 0.08, 0.32, 0.54, 0.78 if peng else 0.55, 0.12, "white" if peng or s == "toucan" else t)
        for a in [-1, 1]:
            foot = "coral" if fl else "amber" if peng else "ash"
            z = a * step * 0.15
            f(0.171 * a, y / 2, z, 0.087 if long else 0.13, y, 0.096, foot)
            f(0.171 * a, 0.048, z + 0.07, 0.16, 0.096, 0.32, foot)
            f(
                0.36 * a,
                y,
                -0.07,
                0.18,
                0.51,
                0.87 if long else 0.58,
                t if s in ["parrot", "flamingo"] else c,
                step * a * 18,
            )
            if not peng:
                for j in range(3):
                    f(
                        0.18 * a,
                        y - 0.045 * j,
                        -0.37 - 0.15 * j,
                        0.27,
                        0.14,
                        0.76,
                        t if j == 2 else c,
                        -14 + j * 4,
                    )
        if long:
            r = 2.42 - (0.31 if feed else 0)
            f(0, 1.61, 0.44, 0.19, 0.71, 0.21, t, -12)
            f(0, (r + 1.83) / 2, 0.53, 0.19, r - 1.73, 0.22, t, 11)
        else:
            r = 1.18 if peng else 1.01 + step * 0.053
        z = 0.55 if long else 0.13
        f(0, r, z, 0.51 if long else 0.64, 0.5, 0.58, t if long else c)
        for a in [-1, 1]:
            f(0.257 * a, r + 0.036, z + 0.1, 0.15, 0.28, 0.27, "white" if not peng else "cream")
            f(0.31 * a, r + 0.042, z + 0.167, 0.071, 0.134, 0.103, "black")
        f(0, r - 0.056, z + 0.37, 0.31, 0.19, 0.31, "black" if s == "parrot" else "amber")
        if s == "toucan":
            f(0, r + 0.01, z + 0.61, 0.36, 0.23, 0.58, "gold")
            f(0, r - 0.02, z + 0.88, 0.34, 0.19, 0.13, "red", 19)
        if fl or s == "parrot":
            f(0, r - 0.19, z + 0.49, 0.24, 0.21, 0.15, "black", -21)
        if s == "emu":
            f(0, r + 0.29, z - 0.06, 0.24, 0.16, 0.36, "charcoal", -26)
        return
    y, w, h, d, q, c, t = proportions[s]
    cat = s in ("tiger", "lion", "snow_leopard", "cheetah")
    horse = s in ("giraffe", "deer", "zebra")
    ape = s in ("gibbon", "golden_monkey", "koala", "lemur", "kangaroo")
    long = s in ("sea_lion", "crocodile", "otter")
    b(0, y, 0, w, h, d, c)
    b(
        0,
        y - h * 0.39,
        0.012,
        w * 0.84,
        h * 0.26,
        d * 0.9,
        "cream" if horse or cat or ape or s == "otter" else c,
    )
    if s == "tortoise":
        b(0, 0.53, 0, 1.06, 0.46, 1.23, "moss")
        b(0, 0.78, 0, 0.82, 0.18, 0.93, "green")
        for i in range(3):
            for j in range(3):
                b(
                    0.26 * (i - 1),
                    0.885,
                    0.296 * (j - 1),
                    0.235,
                    0.046,
                    0.27,
                    "wood" if (i + j) % 2 else "brown",
                )
    if s == "panda":
        b(0, y, d * 0.275, w + 0.03, h + 0.03, 0.57, "black")
    for a in [-1, 1]:
        for i in [-1, 1]:
            width = w * (0.29 if horse else 0.38)
            z = d * 0.326 * i
            x = w * (0.39 if ape else 0.31) * a
            ht = y - h * 0.19
            dx = step * a * i
            if ape and i == 1:
                ht *= 0.85
                x *= 1.13
            if s == "sea_lion":
                b(0.45 * a, 0.13, z, 0.43, 0.11, 0.61, "slate", "y", a * 23)
                continue
            leg = "black" if s in ["panda", "red_panda"] else c
            b(x, 0.54 * ht, z + dx * 0.055, width, ht, width * 1.12, leg, "x", dx * 9)
            b(
                x,
                0.079,
                z + 0.036 + dx * 0.109,
                width * 1.07,
                0.159,
                width * 1.32,
                "cocoa" if horse else "fog" if s == "elephant" else leg,
            )
            if s == "elephant":
                for j in [-1, 0, 1]:
                    b(x + j * 0.15, 0.092, z + 0.49 + dx * 0.109, 0.125, 0.178, 0.067, "cream")
            if horse:
                b(
                    x,
                    0.33 * ht,
                    z + 0.082 * dx,
                    width + 0.015,
                    0.23 * ht,
                    width * 1.12 + 0.02,
                    "brown" if s != "zebra" else "black",
                    "x",
                    dx * 9,
                )
        if s in ["giraffe", "cheetah", "snow_leopard", "deer", "tiger", "zebra"]:
            for j in range(7):
                for i in range(3):
                    if s in ["tiger", "zebra"] and i:
                        continue
                    r = (0.131 + 0.031 * ((i + 2 * j) % 3)) if s == "giraffe" else 0.067
                    b(
                        (w / 2 + 0.012) * a,
                        (
                            y + (0.27 - i * 0.257 + 0.036 * sin(j * 2 + i)) * h
                            if s not in ["tiger", "zebra"]
                            else y + 0.07
                        ),
                        (j - 3) * d * 0.129 + 0.061 * (i % 2) + 0.032 * cos(i + j),
                        0.03,
                        r * 1.23 if s not in ["tiger", "zebra"] else h * (0.91 - 0.12 * (j % 3)),
                        r * 1.17 if s != "zebra" else 0.10,
                        t,
                        "x",
                        (-1) ** j * 13,
                    )
        if s == "crocodile":
            for j in range(9):
                b(a * 0.22, 0.66, (j - 4) * 0.22, 0.13, 0.155, 0.14, "moss")
    # Neck, cheeks, forehead, ears and eyes
    Y = y + 0.31 * h
    Z = 0.49 * d + 0.24 * q
    if horse:
        rise = {"giraffe": 2.63, "deer": 0.74, "zebra": 0.84}[s] - (0.23 if feed else 0)
        Y = y + rise
        Z = 0.52 * d + (0.41 if feed else 0.19)
        bar(0, y + 0.04, 0.29 * d, Y, Z - 0.1, q * 0.82, c)
        bar(
            0,
            y + 0.16,
            0.29 * d - 0.27 * q,
            Y,
            Z - 0.51 * q,
            q * 0.47,
            "brown" if s != "zebra" else "black",
        )
        if s == "giraffe":
            for a in [-1, 1]:
                for j in range(6):
                    b(
                        0.276 * a,
                        y + 0.61 + j * 0.338,
                        0.29 * d
                        + (0.52 * d + (0.41 if feed else 0.19) - 0.1 - 0.29 * d)
                        * (0.61 + j * 0.338)
                        / rise,
                        0.046,
                        0.227,
                        0.205,
                        t,
                        "x",
                        (-1) ** j * 19,
                    )
    if ape:
        Y = y + 0.68 * h
        Z = 0.37 * d
    if s == "sea_lion":
        Y = 1.05
        bar(0, y, 0.4, Y, Z, 0.52, c)
    if s == "lion":
        b(0, Y - 0.02, Z - 0.24, 1.23, 1.27, 0.84, "brown", "x", -8)
    if feed and not horse:
        Y -= q * 0.19
        Z += q * 0.07
    b(0, Y, Z, q, q * 0.88, q * 0.92, c, "x", 7 if feed else 0)
    if s == "elephant":
        for a in (-1, 1):
            b(a * 1.02, Y, Z - 0.19, 1.16, 1.62, 0.36, "slate", "y", a * (24 + step * 9))
            b(a * 1.18, Y - 0.03, Z - 0.002, 0.73, 1.12, 0.18, "ash", "y", a * (24 + step * 9))
            bar(a * 0.55, Y - 0.32, Z + 0.49, Y - 1.02, Z + 1.19, 0.18, "cream")
            bar(a * 0.55, Y - 1.02, Z + 1.19, Y - 0.88, Z + 1.59, 0.14, "cream")
        r = Y
        u = Z + 0.8
        for i, ang in enumerate([12, 8, 9, 18, 42, 87, 115]):
            theta = (ang + step * 5 + (30 if feed else 0)) * pi / 180
            R, U = r - 0.34 * cos(theta), u + 0.34 * sin(theta)
            bar(0, r, u, R, U, 0.48 - i * 0.041, "grey" if i % 2 == 0 else "fog")
            r, u = R, U
    else:
        depth = q * (
            1.23 if s == "crocodile" else 0.79 if horse or s in ["hippo", "rhino", "capybara"] else 0.4
        )
        width = q * (1.11 if s in ["hippo", "rhino"] else 0.81 if horse or long else 0.62)
        chin = (
            "cream"
            if cat or s in ("red_panda", "giraffe", "otter", "deer")
            else (
                "charcoal"
                if s == "zebra"
                else (
                    "fog"
                    if s == "rhino"
                    else "pink" if s == "hippo" else t if s in ("golden_monkey", "gibbon") else c
                )
            )
        )
        b(0, Y - 0.19 * q, Z + q * 0.43 + depth * 0.36, width, q * 0.49, depth, chin)
        if s in ("rhino", "hippo", "crocodile") or horse:
            for a in [-1, 1]:
                b(
                    0.266 * width * a,
                    Y - 0.125 * q,
                    Z + q * 0.45 + depth * 0.86,
                    0.092 * q,
                    0.08 * q,
                    0.063,
                    "cocoa",
                )
        else:
            b(
                0,
                Y - 0.044 * q,
                Z + 0.455 * q + depth * 0.86,
                q * 0.278,
                q * (0.35 if s == "koala" else 0.18),
                0.1,
                "black",
            )
        if s == "rhino":
            for j in range(4):
                b(
                    0,
                    Y + 0.14 + j * 0.15,
                    Z + 0.94 + 0.054 * j,
                    0.37 - 0.071 * j,
                    0.19,
                    0.34 - 0.06 * j,
                    "cream",
                    "x",
                    -17,
                )
    for a in [-1, 1]:
        if s not in ["crocodile", "elephant", "tortoise", "sea_lion", "otter"]:
            ear = q * (0.73 if horse or s == "kangaroo" else 0.49 if s == "koala" else 0.28)
            b(
                q * a * 0.414,
                Y + 0.428 * q,
                Z - 0.06 * q,
                q * 0.35,
                ear,
                0.29 * q,
                "black" if s == "panda" else c,
                "z",
                -a * 23,
            )
            b(
                q * a * 0.428,
                Y + 0.46 * q,
                Z + 0.088 * q,
                q * 0.2,
                ear * 0.61,
                0.052,
                "pink" if s != "koala" else "cream",
                "z",
                -a * 23,
            )
        if s == "giraffe":
            b(0.17 * a, Y + 0.38, Z, 0.09, 0.29, 0.09, "tan")
            b(0.17 * a, Y + 0.54, Z, 0.14, 0.14, 0.15, "brown")
        if s == "deer":
            for j in range(3):
                b(
                    a * (0.16 + 0.096 * j),
                    Y + 0.28 + 0.14 * j,
                    Z - 0.08 * j,
                    0.074,
                    0.235,
                    0.083,
                    "sand",
                    "z",
                    -a * 33,
                )
            b(0.25 * a, Y + 0.59, Z - 0.074, 0.062, 0.25, 0.07, "sand")
        if s in ("panda", "lemur", "gibbon", "red_panda", "golden_monkey"):
            b(
                a * 0.29 * q,
                Y + 0.083 * q,
                Z + 0.458 * q,
                0.314 * q,
                0.38 * q,
                0.071,
                "black" if s in ("panda", "lemur") else "aqua" if s == "golden_monkey" else "cream",
                "z",
                a * 21,
            )
        b(a * 0.294 * q, Y + 0.094 * q, Z + 0.479 * q + 0.035, 0.135 * q, 0.161 * q, 0.068, "black")
        b(a * 0.278 * q, Y + 0.131 * q, Z + 0.479 * q + 0.071, 0.048 * q, 0.056 * q, 0.01, "white")
        if cat:
            b(0.306 * q * a, Y + 0.271 * q, Z + 0.49 * q, q * 0.24, 0.067 * q, 0.03, "cocoa", "z", a * 11)
            for j in range(3):
                b(
                    a * 0.38 * q,
                    Y - (0.12 + j * 0.086) * q,
                    Z + 0.77 * q,
                    q * 0.34,
                    0.012,
                    0.017,
                    "white",
                    "z",
                    a * (7 - j * 7),
                )
        if s in ("tiger", "zebra"):
            b(a * 0.52 * q, Y + 0.16 * q, Z, 0.08, 0.137 * q, 0.8 * q, "black", "x", 16)
    if s == "kangaroo":
        bar(0, 0.88, -0.27, 0.11, -1.43, 0.237, c)
    elif s not in ("panda", "koala", "gibbon", "wombat", "tortoise", "capybara", "hippo"):
        striped = s in ["red_panda", "tiger", "lemur", "zebra"]
        length = 1.62 if s in ["crocodile", "lemur", "snow_leopard"] else 0.88
        radius = 0.34 if s in ("otter", "red_panda", "crocodile", "sea_lion") else 0.14
        for j in range(9):
            f = j / 9
            b(
                step * 0.3 * f * f,
                y + f * (0.89 if s == "lemur" else -0.26 if long else -min(0.62, 0.55 * y)),
                -d * 0.48 - f * length,
                radius * (1 - 0.53 * f),
                radius * (1 - 0.53 * f),
                length * 0.16,
                t if striped and j % 2 or j == 8 and not long else c,
                "x",
                34 if s == "lemur" else -20,
            )


def fixtures():
    # Teal pagoda cap and a raised cedar water tank with steel straps.
    m = Model("reservoir", 7)
    for i in range(52):
        a = 2 * pi * i / 52
        m.box(
            3.37 * sin(a),
            2.54,
            3.37 * cos(a),
            0.419,
            4.8,
            0.24,
            ("wood", "clay", "leather", "wood")[i % 4],
            "y",
            degrees(a),
        )
    m.box(0, 0.11, 0, 5.1, 0.28, 5.1, "brown")
    for y in (0.21, 1.08, 4, 4.87):
        m.ring(3.56, y, 0.18, 0.17, "navy", 64)
    for j in range(9):
        m.ring(
            4.22 - j * 0.478, 5.04 + 0.254 * j, 0.64, 0.29, "teal" if j % 3 else "jade", max(16, 72 - 6 * j)
        )
    m.ring(4.37, 4.93, 0.16, 0.14, "brass", 72)
    m.box(0, 7.31, 0, 0.27, 1.13, 0.27, "brass")
    m.box(0, 7.9, 0, 0.46, 0.46, 0.46, "gold", "y", 45)
    m = Model("seal", 2)
    m.hoop(1.04, 0, 0.108, 0.19, "brass", 60)
    m.box(0, -0.12, 0, 0.8, 0.69, 0.19, "cream", "z", 45)
    for x, y in ((-0.68, 0.2), (-0.28, 0.59), (0.28, 0.59), (0.68, 0.2)):
        m.box(x, y, 0.016, 0.27, 0.37, 0.21, "gold", "z", -x * 35)
    m = Model("shade", 4)
    for j in range(6):
        r = 2.95 - j * 0.48
        m.ring(r, j * 0.231, 0.55, 0.28, lambda i: "teal" if (i // 4) % 2 else "jade", 48)
    m.ring(3.12, -0.08, 0.18, 0.16, "brass", 48)
    m.box(0, 1.51, 0, 0.66, 0.46, 0.66, "brass")
    m = Model("perch", 2)
    m.box(0, 0.89, 0, 0.19, 1.85, 0.19, "brown")
    m.box(0, 1.71, 0, 1.68, 0.13, 0.33, "wood")
    m.box(0, 0.26, 0, 0.56, 0.52, 0.56, "leather")
    for a in (-1, 1):
        m.beam(a * 0.59, 1.68, 0, 1.2, 0, 0.08, 0.16, "wood")
    m = Model("leaf", 2)
    for j in range(8):
        a = j * pi / 4
        for i in range(3):
            r = 0.32 + 0.56 * i
            m.box(
                r * sin(a),
                0.36 - 0.09 * (i - 1) ** 2,
                r * cos(a),
                0.47 if i != 2 else 0.33,
                0.083,
                0.68,
                "green" if j % 2 else "lime",
                "y",
                degrees(a),
                -27 + i * 26,
            )


def generate():
    for s in species:
        for p in range(4):
            animal(s, p)
    fixtures()
    return models


def assets():
    rng = random.Random(770)
    im = Image.new("RGB", (128, 64))
    for j, c in enumerate(COLORS.values()):
        for x in range(16):
            for y in range(16):
                g = rng.choice((-7, -4, -2, 0, 0, 3, 4))
                im.putpixel(
                    (j % 8 * 16 + x, j // 8 * 16 + y),
                    tuple(min(255, max(0, v + g)) for v in bytes.fromhex(c)),
                )
    data = io.BytesIO()
    im.save(data, format="PNG")
    yield "textures/item/skin.png", data.getvalue()
    for n, m in sorted(models.items()):
        if n in ("sails", "cart", "straw", "cap"):
            continue
        yield f"items/{n}.json", json.dumps(
            {"model": {"type": "minecraft:model", "model": "shanhai:item/" + n}}
        ).encode()
        yield f"models/item/{n}.json", json.dumps(
            {"textures": {"coat": "shanhai:item/skin", "particle": "#coat"}, "elements": m.parts},
            separators=(",", ":"),
        ).encode()
