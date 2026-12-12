"""Original cuboid models for GoldenTerraces. Distances are in game blocks."""

from math import sin, cos, atan2, pi, hypot, tan, radians, degrees
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json, struct, zlib, random

pack = Path.cwd() / "GoldenTerraces-Models.zip"
palette = dict(
    cream="fff1cd",
    white="fff9ee",
    warm="f7ce86",
    sun="fffcc6",
    gold="edac3b",
    brass="b57131",
    dark="173242",
    teal="126068",
    aqua="37b8ae",
    marine="16768a",
    jade="239489",
    red="d73735",
    cherry="9e2334",
    peach="fa694d",
    coral="f24b38",
    wine="721f32",
    cocoa="622f20",
    leather="a44d28",
    toast="c97d43",
    brown="75482d",
    cinnamon="de9956",
    wood="bd7543",
    amber="f59627",
    sky="6eaaba",
    navy="172435",
    blue="307dae",
    mist="bae0dd",
    shadow="204555",
    grey="7964a5",
    leaf="54864e",
    lime="97bc52",
    honey="f0b451",
)


def paint():
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))

    grid = bytearray()
    colors = list(palette.values()) + ["ffffff"] * 4
    rng = random.Random(87)
    for y in range(64):
        grid.append(0)
        for x in range(128):
            col = bytes.fromhex(colors[(y // 16) * 8 + x // 16])
            f = rng.choice([-4, -2, 0, 0, 0, 1, 3])
            grid.extend([min(255, max(0, v + f)) for v in col])
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", 128, 64, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(grid, 9))
        + chunk(b"IEND", b"")
    )


def triplet(v):
    return [round(x, 5) for x in v]


class Model:
    def __init__(self, name, scale):
        self.name = name
        self.scale = scale
        self.parts = []
        models[name] = self

    def box(self, x, y, z, w, h, d, c, axis="y", angle=0, tilt=0, bright=False):
        ctr = [8 + 16 * q / self.scale for q in (x, y, z)]
        a = triplet([p - 8 * q / self.scale for p, q in zip(ctr, (w, h, d))])
        b = triplet([p + 8 * q / self.scale for p, q in zip(ctr, (w, h, d))])
        assert min(a) >= -16 and max(b) <= 32, (self.name, a, b)
        i = list(palette).index(c)
        u = (i % 8) * 2
        v = (i // 8) * 4
        face = {"texture": "#coat", "uv": [u + 0.25, v + 0.5, u + 1.75, v + 3.5]}
        part = {
            "from": a,
            "to": b,
            "faces": {s: face for s in ("east", "west", "north", "south", "up", "down")},
        }
        if angle or tilt:
            rot = (
                {"axis": axis, "angle": round(angle, 5)}
                if not tilt
                else {"x": round(tilt, 5), "y": round(angle, 5), "z": 0}
            )
            part["rotation"] = {"origin": triplet(ctr), **rot}
        if bright or c == "sun":
            part["light_emission"] = 15
            part["shade"] = False
        self.parts.append(part)

    def beam(self, x, y, a, b, z, w, d, c):
        self.box(
            (x + a) / 2,
            (y + b) / 2,
            z,
            hypot(a - x, b - y) + 0.012,
            w,
            d,
            c,
            "z",
            degrees(atan2(b - y, a - x)),
        )

    def hoop(self, r, z, w, d, c, n=96, cx=0, cy=0):
        for j in range(n):
            a = 2 * pi * j / n
            self.box(
                cx + r * cos(a),
                cy + r * sin(a),
                z,
                w,
                (r + w / 2) * 2 * tan(pi / n) + 0.003,
                d,
                c,
                "z",
                degrees(a),
            )

    def ring(self, r, y, w, h, c, n=64, tilt=0):
        for j in range(n):
            a = 2 * pi * (j + 0.5) / n
            k = c(j) if callable(c) else c
            self.box(
                r * sin(a),
                y,
                r * cos(a),
                (r + w / 2) * 2 * tan(pi / n) + 0.005,
                h,
                w,
                k,
                "y",
                degrees(a),
                tilt,
            )


models = {}


def write():
    with ZipFile(pack, "w", ZIP_DEFLATED, compresslevel=8) as f:

        def emit(name, o):
            f.writestr(name, json.dumps(o, separators=(",", ":"), ensure_ascii=False))

        emit(
            "pack.mcmeta",
            {"pack": {"description": "小布湾 · 金穗梯田", "min_format": [97, 1], "max_format": [97, 1]}},
        )
        f.writestr("assets/harvest/textures/item/enamel.png", paint())
        for name, m in models.items():
            emit(
                "assets/harvest/items/" + name + ".json",
                {"model": {"type": "minecraft:model", "model": "harvest:item/" + name}},
            )
            emit(
                "assets/harvest/models/item/" + name + ".json",
                {"textures": {"coat": "harvest:item/enamel", "particle": "#coat"}, "elements": m.parts},
            )
    print({name: len(m.parts) for name, m in models.items()})


def equipment():
    # One rotor, four cloth panels. Rotate the whole display about its local Z axis.
    m = Model("sails", 8)
    for k in range(4):
        a = k * pi / 2

        def blade(x, y, z, w, h, d, c, ang=0):
            m.box(x * cos(a) - y * sin(a), x * sin(a) + y * cos(a), z, w, h, d, c, "z", degrees(a) + ang)

        blade(4.5, 0, 0, 9.4, 0.32, 0.37, "brown")
        blade(5.58, 0.94, 0.035, 7.0, 1.69, 0.11, "cream")
        blade(5.58, 1.82, 0.06, 7.2, 0.15, 0.18, "leather")
        for j in range(9):
            blade(2.08 + j * 0.87, 0.92, 0.11, 0.089, 2.17, 0.17, "wood" if j % 4 else "brown")
        blade(5.58, 0.48, 0.115, 7.04, 0.058, 0.065, "toast")
        blade(5.58, 1.34, 0.115, 7.04, 0.058, 0.065, "toast")
        blade(8.85, 0.92, 0.102, 0.34, 1.62, 0.037, "cherry")
        blade(1.15, 0.52, -0.08, 2.63, 0.156, 0.17, "brown", 28)
    m.box(0, 0, -1.55, 0.87, 0.87, 3.32, "brown")
    m.hoop(0.75, 0.18, 0.21, 0.69, "cocoa", 36)
    m.hoop(0.6, 0.49, 0.13, 0.19, "gold", 32)
    m.box(0, 0, 0.51, 0.96, 0.96, 0.16, "leather", "z", 45)
    m.box(0, 0, 0.66, 0.55, 0.55, 0.28, "gold", "z", 45)
    # Shingle roof. Stepped eaves and concentric rings give the cap a fine outline.
    m = Model("cap", 6)
    m.ring(4.14, 0, 0.45, 0.43, "brown", 64)
    m.ring(4.07, 0.26, 0.46, 0.18, "gold", 64)
    for i in range(11):
        r = 4.04 - i * 0.363
        m.ring(
            r,
            0.53 + i * 0.46,
            0.64,
            0.58,
            lambda k: ("leather", "cocoa", "leather", "cherry", "leather", "brown")[(i + k // 3) % 6],
            max(14, 56 - 4 * i),
        )
        m.ring(r + 0.31, 0.37 + i * 0.46, 0.105, 0.11, "cocoa", max(14, 56 - 4 * i))
    m.box(0, 5.38, 0, 1, 0.48, 1, "brown")
    m.box(0, 5.94, 0, 0.17, 1.45, 0.17, "brass")
    m.box(0, 6.66, 0, 0.36, 0.36, 0.36, "gold", "y", 45)
    m.box(0.73, 6.28, 0, 1.47, 0.47, 0.1, "red")
    m = Model("cart", 3)
    for k in [-1, 1]:
        m.hoop(0.74, k * 1.09, 0.135, 0.21, "brown", 40, 0, 0.81)
        m.hoop(0.79, k * 1.09, 0.05, 0.25, "dark", 40, 0, 0.81)
        for j in range(10):
            a = j * pi / 5
            m.beam(0, 0.81, 0.72 * cos(a), 0.81 + 0.72 * sin(a), k * 1.09, 0.073, 0.15, "toast")
        m.box(0, 0.81, k * 1.1, 0.32, 0.32, 0.45, "brass")
        for j in range(3):
            m.box(0, 1.02 + 0.249 * j, 0.86 * k, 2.86, 0.205, 0.11, "wood")
            m.box(k * 1.39, 1.02 + 0.249 * j, 0, 0.125, 0.205, 1.66, "toast")
        m.box(1.94, 0.74, k * 0.59, 3.37, 0.14, 0.15, "brown")
        m.box(1.13, 0.46, k * 0.58, 0.13, 0.92, 0.135, "brown")
    m.box(0, 0.9, 0, 2.96, 0.22, 1.85, "brown")
    for x in [-0.65, 0.65, 0]:
        y = 1.39 if x else 2.16
        m.box(x, y, 0, 1.22, 0.8, 1.58, "honey")
        for dx in [-0.38, 0.38]:
            m.box(x + dx, y, 0, 0.075, 0.819, 1.603, "leather")
    m = Model("straw", 3)
    m.box(0, 1.35, 0, 0.17, 2.71, 0.18, "brown")
    m.box(0, 2.21, 0, 2.51, 0.19, 0.22, "wood")
    m.box(0, 1.87, 0, 0.88, 1.06, 0.6, "teal")
    m.box(0, 2.29, 0, 1.93, 0.42, 0.56, "teal")
    m.box(0, 2.47, 0, 0.93, 0.19, 0.68, "red")
    m.box(0.28, 2.2, 0.33, 0.26, 0.6, 0.07, "red", "z", 13)
    m.box(0, 2.93, 0, 0.86, 0.83, 0.84, "honey")
    for k in [-1, 1]:
        m.box(0.21 * k, 2.98, 0.43, 0.09, 0.1, 0.05, "dark")
        m.box(0.95 * k, 2.29, 0, 0.12, 0.45, 0.59, "warm")
        for i in range(4):
            m.box(k * 1.17, 2.17 + i * 0.07, 0.1, 0.48, 0.065, 0.18, "honey", "z", k * (i - 2) * 13)
    m.box(0, 2.77, 0.43, 0.22, 0.07, 0.04, "brown")
    m.box(0, 3.29, 0, 1.57, 0.14, 1.43, "gold", "y", 17)
    m.box(0, 3.52, 0, 0.92, 0.45, 0.92, "honey", "y", 17)
    m.box(0, 3.39, 0, 0.94, 0.11, 0.94, "leather", "y", 17)
    m = Model("lamp", 2)
    m.box(0, 0.87, 0, 0.17, 1.74, 0.17, "brown")
    m.box(0, 0.11, 0, 0.41, 0.22, 0.41, "leather")
    m.box(0, 1.65, 0, 0.41, 0.09, 0.41, "brass")
    m.box(0, 1.98, 0, 0.39, 0.6, 0.39, "sun")
    for i in [-0.22, 0.22]:
        for j in [-0.22, 0.22]:
            m.box(i, 1.97, j, 0.062, 0.71, 0.062, "brown")
    m.box(0, 2.34, 0, 0.7, 0.12, 0.7, "cocoa")
    for j in range(4):
        m.box(0, 2.44 + j * 0.07, 0, 0.54 - 0.12 * j, 0.08, 0.54 - 0.12 * j, "leather")


equipment()
if __name__ == "__main__":
    write()
