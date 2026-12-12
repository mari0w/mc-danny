"""Bake Nina's twin-braid costume, blanket and limestone podium for a fixed sculpture."""

import json, sys
from math import pi, sin, cos, atan2, degrees, hypot, tan
from zipfile import ZipFile, ZIP_DEFLATED
from io import BytesIO
from PIL import Image, ImageDraw
from random import Random

colors = [
    "fff2d8",
    "e6c797",
    "17595c",
    "29827d",
    "b16e33",
    "ffc356",
    "ffdf83",
    "fff5bd",
    "3e231e",
    "57322a",
    "78432d",
    "ca5880",
    "f499ad",
    "f8eaca",
    "a8c0c5",
    "e5aa79",
    "d49162",
    "fffcf0",
    "faf3d6",
    "aa734a",
    "915039",
    "275a51",
    "354b49",
    "c1d8db",
]


def atlas():
    rng = Random(22)
    im = Image.new("RGB", (128, 64))
    for y in range(64):
        for x in range(128):
            k = (y // 16) * 8 + x // 16
            if k < 24:
                a = rng.choice([-3, -1, 0, 0, 1, 3])
                im.putpixel((x, y), tuple(min(255, c + a) for c in bytes.fromhex(colors[k])))
    return im


sides = "north south up down east west".split()
objects = {}


def vec(v):
    return [round(i, 6) for i in v]


def face(tex, uv):
    return dict(texture="#" + tex, uv=vec(uv))


class Model:
    def __init__(self, name, scale, center):
        self.scale, self.center, self.parts = scale, center, []
        objects[name] = self

    def box(self, x, y, z, w, h, d, c, angle=0, axis="y", glow=0, only=None):
        ctr = [8 + 16 * j / self.scale for j in (x, y - self.center, z)]
        a, b = [vec(t + s * 8 * j / self.scale for t, j in zip(ctr, (w, h, d))) for s in (-1, 1)]
        assert min(a) >= -16 and max(b) <= 32
        if isinstance(c, int):
            u, v = c % 8 * 2, c // 8 * 4
            c = face("tile", [u + 0.24, v + 0.45, u + 1.76, v + 3.55])
        elem = {"from": a, "to": b, "faces": {s: c for s in (only or sides)}}
        if angle:
            elem["rotation"] = dict(origin=vec(ctr), axis=axis, angle=round(angle, 5))
        if glow:
            elem["light_emission"] = glow
        self.parts.append(elem)
        return elem

    def skin(self, x, y, z, w, h, d, u, v, a, b, l, angle=0, axis="z"):
        part = self.box(x, y, z, w, h, d, 15, angle, axis)

        def patch(x, y, w, h):
            return face("baby", [x / 4, y / 4, (x + w) / 4, (y + h) / 4])

        part["faces"] = {
            "south": patch(u + l, v + l, a, b),
            "west": patch(u, v + l, l, b),
            "east": patch(u + l + a, v + l, l, b),
            "north": patch(u + 2 * l + a, v + l, a, b),
            "up": patch(u + l, v, a, l),
            "down": patch(u + l + a, v + l, a, -l),
        }
        return part

    def ring(self, r, y, w, h, c, n=80, glow=0):
        for i in range(n):
            a = 2 * pi * (i + 0.5) / n
            self.box(
                r * sin(a),
                y,
                r * cos(a),
                (r + w / 2) * 2 * tan(pi / n) + 0.003,
                h,
                w,
                c,
                degrees(a),
                glow=glow,
                only=["up", "down", "south"],
            )

    def disk(self, y, r, h, c):
        # Chords fill the top behind the turned rim.
        n = 48
        for i in range(n):
            z = (2 * i + 1 - n) * r / n
            self.box(0, y, z, 2 * (r * r - z * z) ** 0.5, h, 2 * r / n, c)


def baby():
    m = Model("baby", 6, 6.5)
    # Source units are pixels in Nina's avatar model. The statue looks toward local +Z.
    unit = 0.385
    leg = 8.16 * unit
    shoulder = leg + 9 * unit
    m.skin(0, shoulder + 8.2 * unit, 0, 16 * unit, 16.4 * unit, 15.2 * unit, 0, 0, 8, 8, 8)
    m.skin(0, leg + 4.5 * unit, 0, 8 * unit, 9 * unit, 4.64 * unit, 16, 16, 8, 12, 4)
    # Overlap at the waist and shoulders so the bent limbs stay attached at low viewing angles.
    m.box(0, leg + 0.017, 0, 9.83 * unit, 0.115, 4.94 * unit, 17)
    m.box(0, shoulder - 0.43, 0, 4.63, 0.91, 1.52, 15)
    for s in (-1, 1):
        u, v = (0, 16) if s < 0 else (16, 48)
        m.skin(s * 2.44 * unit, leg / 2, 0, 4.88 * unit, leg, 4.88 * unit, u, v, 4, 12, 4)
        u, v = (40, 16) if s < 0 else (32, 48)
        # Angle the free arm slightly outward. The other hand grips a corner of the cloth.
        ang = 23 if s > 0 else -10
        m.skin(
            s * (2.19 + 1.65 * sin(abs(ang) * pi / 180)),
            shoulder - 1.59,
            0,
            4 * unit,
            8.64 * unit,
            4.4 * unit,
            u,
            v,
            4,
            12,
            4,
            ang,
        )

        def lock(dx, dn, dz, w, h, d, color):
            q = 0.265 * s
            x = s * 4.04 + cos(q) * dx + sin(q) * dn
            y = 5.06 - 1.13 * dn * cos(q) + dx * sin(q)
            z = 2.2 + dz + 0.21 * dn
            m.box(
                x * 2 * unit,
                shoulder + y * 2.05 * unit,
                z * 1.9 * unit,
                w * 2.1 * unit,
                h * 2.34 * unit,
                d * 1.9 * unit,
                color,
                degrees(q),
                "z",
            )

        lock(0, 0.01, 0, 1.76, 1.22, 1.53, 8)
        for j in range(3):
            width = 1.8 - j * 0.26
            off = (-1) ** j * s * 0.18
            lock(off, 0.99 + j * 1.12, 0, width, 1.22, 1.44, 9)
            lock(off - 0.065 * width, 0.84 + j * 1.12, 0.76, width * 0.51, 0.56, 0.14, 10)
        lock(0, 3.785, 0.035, 1.18, 0.55, 1.37, 11)
        lock(s * 0.53, 3.8, 0.3, 0.66, 0.4, 0.74, 12)
        lock(0, 4.38, 0.035, 0.94, 0.8, 1.09, 8)

    # Drape. Keep the same texture coordinates across the folds and the train.
    # Large continuous panels meet along the ridges of the blanket.
    n = 5
    width = 2.70
    for j in range(n):
        x = -2.58 + width * ((j + 0.5) / n - 0.5)
        a, b = [1.32 + 0.115 * cos(k * pi) + 0.05 * k for k in [j, j + 1]]
        ang = degrees(atan2(a - b, width / n))
        w = hypot(width / n, b - a) + 0.022
        y = 2.035
        z = (a + b) / 2
        uv = [16 * j / n, 0, 16 * (j + 1) / n, 12.45]
        m.box(x, y, z, w, 3.97, 0.012, face("fall", uv), ang, only=["south", "north"], glow=8)
        m.box(
            x + 0.010 * sin(ang * pi / 180),
            y,
            z + 0.010 * cos(ang * pi / 180),
            w,
            3.97,
            0.004,
            face("spark", uv),
            ang,
            glow=15,
            only=["south"],
        )
        # Curved hem gathered over the top of the plinth.
        end = 1.89 + 0.95 * sin((j + 0.35) * pi / n) + 0.12 * j
        depth = end - min(a, b) + 0.11
        m.box(
            x,
            0.09 + 0.024 * cos(j * pi),
            end - depth / 2,
            width / n + 0.008,
            0.161,
            depth,
            face("cloth", [16 * j / n, 12.45, 16 * (j + 1) / n, 16]),
        )
        m.box(
            x,
            0.177 + 0.024 * cos(j * pi),
            end - depth / 2,
            width / n + 0.008,
            0.003,
            depth,
            face("stars", [16 * j / n, 12.45, 16 * (j + 1) / n, 16]),
            glow=14,
            only=["up"],
        )
    m.box(-2.60, 3.79, 1.065, 0.56, 0.47, 0.68, face("cloth", [7, 0, 10, 2]), -10, "z")
    m.box(-2.84, 3.9, 0.826, 0.48, 0.46, 0.25, 15, -10, "z")

    for el in m.parts:
        el["shade"] = False
        el.setdefault("light_emission", 10)


def pedestal():
    m = Model("podium", 4.8, 2.1)
    m.disk(0.99925, 3.94, 1.9985, 0)
    for r, y, w, h, c in [
        (4.52, 0.128, 0.64, 0.256, 1),
        (4.38, 0.328, 0.56, 0.155, 0),
        (4.268, 0.48, 0.40, 0.15, 5),
        (4.085, 0.986, 0.39, 0.862, 2),
        (4.086, 1.469, 0.38, 0.104, 6),
        (4.155, 1.656, 0.65, 0.27, 0),
        (4.25, 1.824, 0.65, 0.07, 5),
        (4.092, 1.93, 0.82, 0.143, 0),
    ]:
        m.ring(r, y, w, h, c, 96)
    # Solid enamel medallions with five pointed stars on the podium.
    for j in range(20):
        a = j * pi / 10
        r = 4.307
        m.box(r * sin(a), 1.0, r * cos(a), 0.07, 0.48, 0.07, 5, degrees(a), glow=5)
        a += pi / 20
        m.box(r * sin(a), 1, r * cos(a), 0.15, 0.15, 0.065, 6, degrees(a), glow=6)
    # Brass stars in shallow relief on all four faces.
    for j in range(4):
        a = pi / 2 * j
        for r, c, size in [(4.34, 4, 0.98), (4.368, 6, 0.878), (4.387, 7, 0.64)]:
            m.box(
                r * sin(a),
                1.004,
                r * cos(a),
                size,
                size,
                0.022,
                face("star" + str(c), [0, 0, 16, 16]),
                degrees(a),
                glow=8,
                only=["south"],
            )
    # Brass inlay in the plaza, with an unbroken pedestrian route.
    for r, w, c in [(5.76, 0.115, 2), (5.924, 0.087, 5), (6.075, 0.06, 2)]:
        m.ring(r, 0.009, w, 0.016, c, 128)
    # Seams between cap and skirt.
    for k in range(32):
        a = (k + 0.5) * pi / 16
        m.box(5.416 * sin(a), 0.014, 5.416 * cos(a), 0.138, 0.02, 0.138, 5, degrees(a) + 45)


def bench():
    m = Model("seat", 2, 0.5)
    for x in [-1.02, 1.02]:
        for z in [-0.26, 0.26]:
            m.box(x, 0.28, z, 0.16, 0.56, 0.135, 2)
        m.box(x, 0.475, 0, 0.18, 0.125, 0.89, 2)
        m.box(x, 0.77, -0.31, 0.12, 0.96, 0.14, 2, -10, "x")
        m.box(x, 0.68, 0.29, 0.125, 0.49, 0.125, 2)
        m.box(x, 0.887, 0, 0.164, 0.082, 0.765, 5)
    for i in range(4):
        m.box(0, 0.565, -0.30 + 0.2 * i, 2.55, 0.115, 0.17, 19)
    for i in range(3):
        m.box(0, 0.813 + 0.194 * i, -0.33 - 0.036 * i, 2.55, 0.158, 0.13, 19, -10, "x")
    for x in [-1.02, 1.02]:
        for j in range(3):
            m.box(x, 0.813 + j * 0.194, -0.25 - 0.036 * j, 0.04, 0.04, 0.02, 6)


def star(color):
    im = Image.new("RGBA", (128, 128))
    draw = ImageDraw.Draw(im)
    draw.polygon(
        [
            (64 + r * sin(i * pi / 5), 67 - r * cos(i * pi / 5))
            for i in range(10)
            for r in [64 if i % 2 == 0 else 31]
        ],
        fill="#" + colors[color],
    )
    return im


def write(jar, out):
    baby()
    pedestal()
    bench()
    with ZipFile(jar) as nina, ZipFile(out, "w", ZIP_DEFLATED, compresslevel=9) as zip:

        def dump(k, v):
            zip.writestr(k, json.dumps(v, separators=(",", ":"), ensure_ascii=False))

        dump(
            "pack.mcmeta",
            {"pack": {"min_format": [97, 1], "max_format": [97, 1], "description": "星光乐园 · 阿贝贝"}},
        )
        path = "assets/starrybaby/"
        art = {
            "baby": "entity/wardrobe/baby_twin_braids",
            "cloth": "block/baby_blanket",
            "stars": "entity/baby_blanket_stars",
        }
        textures = {k: nina.read("assets/nina_mc_mod/textures/" + v + ".png") for k, v in art.items()}
        # Preserve the pixel layout. Lift the dark midtones on the west-facing sculpture.
        for key in ["baby", "cloth", "stars"]:
            img = Image.open(BytesIO(textures[key])).convert("RGBA")
            lut = [round(255 * (i / 255) ** (0.80 if key == "baby" else 0.87)) for i in range(256)]
            img = img.point(lut * 3 + list(range(256)))
            buf = BytesIO()
            img.save(buf, "PNG")
            textures[key] = buf.getvalue()
        # Cut the upper corners of each draped layer to the same gathered outline.
        for key, base in [("fall", "cloth"), ("spark", "stars")]:
            sheet = Image.open(BytesIO(textures[base])).convert("RGBA")
            for j in range(sheet.height):
                v = j / sheet.height
                half = 0.094 + 0.405 * sin(min(1, v / 0.49) * pi * 0.5)
                for i in range(sheet.width):
                    if abs((i + 0.5) / sheet.width - 0.5) > half:
                        sheet.putpixel((i, j), (0, 0, 0, 0))
            buf = BytesIO()
            sheet.save(buf, "PNG")
            textures[key] = buf.getvalue()
        for name, img in [("tile", atlas())] + [("star" + str(c), star(c)) for c in [4, 6, 7]]:
            buf = BytesIO()
            img.save(buf, "PNG")
            textures[name] = buf.getvalue()
        for k, v in textures.items():
            zip.writestr(path + "textures/item/" + k + ".png", v)
        for name, m in objects.items():
            dump(
                path + "items/" + name + ".json",
                dict(model=dict(type="minecraft:model", model="starrybaby:item/" + name)),
            )
            refs = {v["texture"][1:] for el in m.parts for v in el["faces"].values()}
            assert refs <= textures.keys()
            dump(
                path + "models/item/" + name + ".json",
                dict(
                    textures={
                        **{k: "starrybaby:item/" + k for k in sorted(refs)},
                        "particle": "starrybaby:item/tile",
                    },
                    elements=m.parts,
                ),
            )
            print(name, len(m.parts))


if __name__ == "__main__":
    write(*sys.argv[1:])
