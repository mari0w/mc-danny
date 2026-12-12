"""Generate one-time construction commands for an isolated staging world."""

import json, random, math, sys, functools
from math import hypot, atan2, degrees, sin, cos, floor
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo
import numpy as np
import scipy.ndimage as nd
from PIL import Image, ImageDraw
from terrain import X, Z, raw, top
from layout import D, roads, link1, link2, land
from models import species, generate, assets
from animate import pack, WET, TREETOP
from groups import GROUPS

models = generate()
rng = random.Random(5361)
ed = {}
extra = []
anchors = []
waypoints = []
air = "air"
wood = "spruce_planks"
oak = "oak_planks"
beam = "stripped_spruce_log"
pale = "smooth_sandstone"
tan = "cut_sandstone"
roof = "dark_prismarine"
quartz = "smooth_quartz"
light = "light[level=14]"
turf = "grass_block"
gold = "yellow_terracotta"


def put(x, y, z, b):
    ed[int(x), int(y), int(z)] = b


def get(x, y, z):
    if (x, y, z) in ed:
        return ed[x, y, z]
    return raw(x, y, z)


def box(x, y, z, u, v, w, b):
    for i in range(x, u + 1):
        for j in range(y, v + 1):
            for k in range(z, w + 1):
                put(i, j, k, b)


def location(x, y, z):
    return f"{x+X} {y} {z+Z}"


def display(name, x, y, z, yaw=0, scale=1, tag="", shadow=0):
    sc = round(models[name].scale * scale, 5)
    params = (
        'Tags:["shanhai"'
        + (',"' + tag + '","sh_animal"' if tag else "")
        + '],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"shanhai:'
        + name
        + '"}},item_display:"none",Invulnerable:1b,view_range:2.5f,shadow_radius:'
        + str(shadow)
        + "f,Rotation:["
        + str(yaw + 180)
        + "f,0f],transformation:{translation:[0f,0f,0f],scale:["
        + ",".join([str(sc) + "f"] * 3)
        + "],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}"
    )
    extra.append("summon item_display " + location(x, y, z) + " {" + params + "}")


def label(x, y, z, text, size=1.7, dist=0.34, face=None):
    params = (
        'Tags:["shanhai","sh_sign"],billboard:"'
        + ("vertical" if face == None else "fixed")
        + '",Rotation:['
        + str(face or 0)
        + "f,0f],background:-14925802,brightness:{sky:15,block:14},line_width:300,view_range:"
        + str(dist)
        + "f,text:{text:"
        + json.dumps(text, ensure_ascii=False)
        + ',bold:true,color:"#ffedbf"},transformation:{translation:[0f,0f,0f],scale:['
        + ",".join([str(size) + "f"] * 3)
        + "],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}"
    )
    extra.append("summon text_display " + location(x, y, z) + " {" + params + "}")


def polygon(s):
    pts = list(map(int, s.split()))
    im = Image.new("L", (245, 200))
    ImageDraw.Draw(im).polygon(list(zip(pts[::2], pts[1::2])), 1)
    return np.array(im, dtype=bool).T.copy()


def cells(mask):
    return set(zip(*[a.tolist() for a in np.nonzero(mask)]))


def adj(x, z):
    return [(x - 1, z), (x + 1, z), (x, z - 1), (x, z + 1)]


def disk(x, z, r):
    rr = math.ceil(r)
    return {(x + i, z + j) for i in range(-rr, rr + 1) for j in range(-rr, rr + 1) if hypot(i, j) <= r}


def interp(x, *p):
    return float(np.interp(x, p[::2], p[1::2]))


def half(v):
    return round(v * 2) / 2


# Surface height, measured at the top full block (feet at g+1).
@functools.cache
def grade(x, z):
    h = interp(
        x, 0, 65, 22, 65, 60, 66, 77, 69, 92, 74, 99, 74, 123, 83, 140, 83, 173, 69, 199, 69, 240, 65
    )
    if x >= 170 and 79 <= z <= 120:
        trench = min(
            max(0, (x - 173) / 2), 3, max(0, (199 - x) / 2), max(0, (z - 89) / 2), max(0, (108 - z) / 2)
        )
        h -= trench
    # Keep the full gate threshold level, feathering it back into the west bank.
    if 74 <= x <= 92 and 166 <= z <= 192:
        h = max(h, 74 - max(0, (87 - x) * 0.5) - max(0, (176 - z) * 0.5))
    if z > 192:
        h = interp(z, 192, 74, 217, 83, 233, 84, 255, 84)
    if x <= 15 and z >= 149:
        h = 65
    return half(h)


def path_cells(poly, r):
    result = set()
    for (x, z), (u, v) in zip(poly, poly[1:]):
        n = math.ceil(hypot(u - x, v - z) * 3)
        for j in range(n + 1):
            result.update(disk(round(x + (u - x) * j / n), round(z + (v - z) * j / n), r))
    return result


def approach(i):
    return [(x - X, z - Z) for x, z in i]


routes = {
    k: path_cells(v, 3.05 if k == "gate" else 2.23 if k in ("nw", "ne", "sw", "se", "west") else 1.42)
    for k, v in roads.items()
}
routes["east"] = {p for p in path_cells(approach(link1), 2.1) if p[0] >= 74}
routes["wind"] = {p for p in path_cells(approach(link2), 1.5) if (p[0] >= 5 or p[1] < 167)}
paths = set.union(*routes.values())
for x, z, r in [
    (92, 165, 6.1),
    (26, 128, 5),
    (126, 34, 4.5),
    (135, 95, 6),
    (207, 98, 4.1),
    (30, 99, 4.1),
    (136, 153, 4),
    (92, 184, 8),
]:
    paths.update(disk(x, z, r))
paths.update((x, z) for x in range(123, 141) for z in range(112, 125))
paths.update((x, z) for x in range(176, 195) for z in range(97, 103))
paths.update((x, z) for x in range(74, 96) for z in range(94, 99) if z >= 96 or x < 83)
masks = [polygon(a["b"]) for a in D]
site = cells(polygon(land))
pens = set.union(*map(cells, masks))
assert sum(int(t.sum()) for t in masks) == len(pens)
paths -= pens
edges = {p for p in paths if not set(adj(*p)) <= paths}
domain = site | {
    q for p in paths for q in disk(*p, 2.4) if q[1] < 164 or q[0] > 70 or q[0] >= 5 and q[1] < 196
}
domain = {p for p in domain if not (p[1] >= 220 and p[0] <= 73) and not (p[0] <= 4 and p[1] >= 169)}
domain |= paths
assert not any(x <= 73 and z >= 220 for x, z in domain)


def base(x, z):
    return floor(grade(x, z))


def shape(x, z, g, m):
    high = top(x, z)
    assert not raw(x, high, z).startswith("nina_mc_mod:"), (x, z, high)
    for y in range(g + 1, high + 4):
        put(x, y, z, air)
    for y in range(max(48, min(high, g - 3)), g):
        if y >= g - 2 or y >= high or raw(x, y, z) in ("cave_air", "air", "water"):
            put(x, y, z, "dirt" if y > g - 3 else "stone")
    put(x, g, z, m)


def ground():
    for x, z in sorted(domain):
        g = base(x, z)
        P = (x, z)
        if P in paths:
            deck = (
                (P in routes["ramp"] and 64 <= x <= 102)
                or (z >= 94 and z <= 99 and x in range(74, 96))
                or 171 <= x <= 199
                and 89 <= z <= 103
                or z > 192
                and z < 231
                and x > 70
            )
            border = P in edges
            m = (wood if border else oak) if deck else tan if border else pale
            shape(x, z, g, m)
            if grade(x, z) > g:
                put(
                    x,
                    g + 1,
                    z,
                    ("spruce" if border else "oak") + "_slab" if deck else "smooth_sandstone_slab",
                )
        else:
            shape(x, z, g, turf)
            if P not in pens and P not in paths:
                r = rng.random()
                if r < 0.14:
                    put(
                        x,
                        g + 1,
                        z,
                        rng.choice(["short_grass", "short_grass", "dandelion", "poppy", "oxeye_daisy"]),
                    )
                if P not in site and any(t not in domain for t in adj(x, z)) and abs(top(x, z) - g) >= 2:
                    put(x, g + 1, z, "azalea_leaves[persistent=true]")


def tree(x, y, z, r=2, acacia=False, palm=False):
    h = r + 3
    box(x, y + 1, z, x, y + h, z, "acacia_log" if acacia else "oak_log")
    if palm:
        display("leaf", x + 0.5, y + h + 1.08, z + 0.5, scale=1.55)
        return
    for i, j in sorted(disk(x, z, r + 0.45)):
        for v in range(-1, 2):
            if (i, j) in paths or hypot(i - x, j - z) > r + 0.44 - (
                1.15 if v == 1 else 0.55 if v == -1 else 0
            ):
                continue
            if (i, j) == (x, z) and v < 1:
                continue
            put(
                i,
                y + h + v,
                j,
                ("acacia" if acacia else "flowering_azalea" if rng.random() < 0.15 else "oak")
                + "_leaves[persistent=true]",
            )
    if acacia:
        for j in (-1, 1):
            box(x - 1, y + h - 2, z + j, x + 1, y + h - 2, z + j, "acacia_log[axis=x]")


def lamps(x, y, z):
    put(x, y + 1, z, tan)
    put(x, y + 2, z, beam)
    put(x, y + 3, z, "lantern")


# principal viewing side, pad elevation and animal positions within the approved paddocks
pads = [
    (65, [(16, 20), (24, 26)]),
    (66, [(47, 17), (58, 18)]),
    (65, [(12, 78), (17, 86)]),
    (66, [(47, 74), (58, 79)]),
    (69, [(78, 80), (89, 84)]),
    (72, [(83, 17), (94, 20)]),
    (83, [(124, 20)]),
    (77, [(157, 26)]),
    (69, [(180, 22), (185, 31)]),
    (81, [(112, 51), (118, 58)]),
    (80, [(112, 83), (121, 79)]),
    (80, [(144, 54), (152, 60)]),
    (79, [(144, 78), (153, 84)]),
    (81, [(120, 121), (123, 141)]),
    (69, [(171, 60), (181, 65)]),
    (67, [(205, 46), (216, 52)]),
    (66, [(219, 78), (225, 87)]),
    (69, [(184, 84)]),
    (75, [(152, 113), (160, 123)]),
    (69, [(181, 106), (190, 108)]),
    (70, [(165, 158), (174, 153)]),
    (68, [(214, 111)]),
    (69, [(191, 142), (199, 137)]),
    (83, [(129, 170), (142, 166)]),
    (65, [(12, 106), (16, 115)]),
    (65, [(10, 142), (20, 148)]),
    (65, [(45, 122)]),
    (67, [(66, 116), (69, 133)]),
    (66, [(46, 158), (59, 163)]),
    (73, [(87, 121), (92, 143)]),
]


# Connect short runs of rail, including corners and the double keeper gate.
def face(d):
    return {(0, 1): "south", (0, -1): "north", (1, 0): "east", (-1, 0): "west"}[d]


def gate(x, y, z, f):
    put(x, y, z, f"dark_oak_fence_gate[facing={f}]")


def enclosure(i):
    a = D[i]
    s = species[i]
    g, poses = pads[i]
    pts = cells(masks[i])
    thick = nd.distance_transform_edt(masks[i])
    rim = pts - cells(nd.binary_erosion(masks[i], np.ones((3, 3))))
    # Keep the glass fronts clear. Use an elevated deck for the viewing side of tall enclosures.
    aviary = s in ("parrot", "toucan", "lemur", "golden_monkey", "gibbon", "python")
    glass = aviary or a["zone"] == 1 or s in ("hippo", "crocodile", "otter", "panda", "penguin", "sea_lion")
    wet = s in WET
    ice = s in ("penguin", "snow_leopard")
    t = a["zone"]
    surface = "sand" if t == 0 or t == 1 else "moss_block" if t == 5 else turf
    if ice:
        surface = "snow_block"
    centre = a["x"], a["y"]

    def nearest(p, target):
        return min(target, key=lambda q: (math.dist(p, q), q))

    # The main paddock window faces a public path.
    front = nearest(poses[0], paths)
    if s == "elephant":
        front = (48, 99)
    if s == "giraffe":
        front = (87, 96)
    if s == "hippo":
        front = (152, 98)
    if s == "otter":
        front = (185, 101)
    if s == "python":
        front = (45, 101)
    if s == "rhino":
        front = (34, 44)
    if s == "deer":
        front = (136, 145)
    front = nearest(front, paths)
    sign = nearest(front, rim)
    waypoints.append((s, front, sign))
    water = set()
    for x, z in sorted(pts):
        u, v = x - centre[0], z - centre[1]
        # Transition between the level viewing areas and the natural banks at the back.
        y = g
        if not wet and not aviary and min(math.dist((x, z), pt) for pt in poses) > 5:
            y = round(g + (base(x, z) - g) * max(0, 1 - thick[x, z] / 6))
            y = max(g - 3, min(g + 3, y))
        if s == "giraffe":
            y = g
        if s == "otter" and z <= 107:
            y = g
        m = surface
        r = rng.random()
        patch = sin(x * 0.31 + z * 0.16) + 0.79 * sin(z * 0.55 - x * 0.1) + 0.39 * cos(0.64 * x + z * 0.51)
        if t == 0:
            m = turf if patch < 0.97 else "coarse_dirt" if patch < 1.22 else "sand"
        if t == 1 and not ice:
            m = turf if patch < 0.48 else "coarse_dirt" if patch < 0.76 else "sandstone"
        if t == 4 and not ice:
            m = "sand" if patch < 0.7 else "grass_block"
        if t == 3 and patch > 1.19:
            m = "coarse_dirt"
        pool = (
            (wet and (thick[x, z] > 2.75 or s == "otter" and 175 <= x <= 196 and z < 112))
            or (s == "elephant" and ((x - 50) / 11) ** 2 + ((z - 84) / 6) ** 2 <= 1)
            or s == "tiger"
            and hypot(x - 134, z - 14) < 5
            or s == "capybara"
            and hypot(x - 55, z - 167) < 4
            or s == "flamingo"
            and thick[x, z] > 3
        )
        if pool and (x, z) not in rim:
            water.add((x, z))
            depth = 4 if wet else 1
            box(x, g - depth, z, x, max(g + 2, base(x, z) + 2), z, air)
            put(
                x,
                g - depth,
                z,
                ("sand" if not ice else "packed_ice") if (x % 6 or z % 6) else "sea_lantern",
            )
            box(x, g - depth + 1, z, x, g, z, "water")
        else:
            box(x, min(y, base(x, z)) - 4, z, x, y, z, "sandstone" if t in (0, 1, 4) else "dirt")
            put(x, y, z, m)
            box(x, y + 1, z, x, max(base(x, z) + 2, y + 2), z, air)
            if (x, z) not in rim and r < 0.34 and m in (turf, "moss_block"):
                put(x, y + 1, z, "short_grass" if r > 0.029 else ("dandelion" if z % 2 else "oxeye_daisy"))
        if (x, z) in rim:
            outer = max([base(*q) for q in adj(x, z) if q not in pts] or [base(x, z)])
            h = max(outer, y)
            if s == "otter" and 174 <= x <= 197 and z <= 104:
                box(x, g - 4, z, x, g + 2, z, "light_gray_stained_glass")
                put(x, g + 3, z, wood)
            elif glass:
                box(x, min(outer, y), z, x, h, z, "polished_andesite" if ice else tan)
                cap = g + 7 if aviary else h + 4 if t == 1 else h + 3
                box(x, max(1, min(outer, y) + 1), z, x, cap, z, "light_gray_stained_glass")
                put(x, cap + 1, z, roof if aviary else wood)
                if (x * 3 + z * 5) % 21 == 0 and hypot(x - sign[0], z - sign[1]) > 4:
                    box(x, h + 1, z, x, cap, z, beam)
            else:
                box(x, min(y, outer), z, x, h, z, tan)
                put(x, h + 1, z, "dark_oak_fence")
                put(x, h + 2, z, "barrier")
                if (x + z * 2) % 11 == 0:
                    put(x, h + 1, z, beam)
                    put(x, h + 2, z, "lantern")
        elif aviary:
            put(x, g + 7, z, "light_gray_stained_glass" if (x % 6) * (z % 6) else "dark_prismarine")
    # Relieve the glass with a narrow two-gate service lock on a straight run.
    options = []
    for x, z in sorted(rim):
        for dx, dz in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            if (
                all(
                    (x + dx * j + dz * r, z + dz * j - dx * r) in (rim if not j else pts - rim)
                    for j in range(4)
                    for r in [-1, 0, 1]
                )
                and (x - dx, z - dz) not in pts
                and base(x, z) == g
                and not any((x + dx * j, z + dz * j) in water for j in range(4))
                and min(hypot(x - u, z - v) for u, v in poses) > 7
            ):
                options.append((hypot(x - sign[0], z - sign[1]), x, z, dx, dz))
    if options:
        _, x, z, dx, dz = max(options)
        for j in range(3):
            u = x + dx * j
            v = z + dz * j
            put(u, g, v, wood)
            for r in (-1, 1):
                box(u + dz * r, g + 1, v - dx * r, u + dz * r, g + 2, v - dx * r, beam)
            put(u, g + 3, v, roof)
            put(u, g + 1, v, air)
            put(u, g + 2, v, air)
            if j != 1:
                gate(u, g + 1, v, face((dx, dz)))
            else:
                put(u, g + 2, v, light)
    # Individual habitat furniture, planted and shaded retreats.
    dry = pts - rim - water

    def far(x, z):
        return min([hypot(x - u, z - v) for u, v in poses] + [hypot(x - sign[0], z - sign[1])]) > 5.65

    options = [
        (x, z) for x, z in sorted(dry) if thick[x, z] > 3.45 and far(x, z) and not disk(x, z, 2.2) & water
    ]

    def surface_y(x, z):
        return next(
            (
                h
                for h in range(g + 3, g - 5, -1)
                if get(x, h, z) not in [air, "short_grass", "dandelion", light]
            ),
            g,
        )

    if options:
        x, z = max(options, key=lambda p: (math.dist(p, front), p))
        if t in (0, 3, 5) and not aviary:
            for u, v in sorted(disk(x, z, 2.65)):
                box(u, g - 3, v, u, g, v, "sandstone")
                put(u, g, v, wood)
                box(u, g + 1, v, u, g + 4, v, air)
            for u in (-1, 1):
                for v in (-1, 1):
                    box(x + u, g + 1, z + v, x + u, g + 3, z + v, beam)
            display("shade", x + 0.5, g + 4, z + 0.5, scale=0.94)
            put(x, g + 3, z, "lantern[hanging=true]")
            put(x, g + 4, z, "barrier")
            put(x + 1, g + 1, z, "hay_block")
        else:
            for u, v in sorted(disk(x, z, 3.1)):
                k = round(3.4 - hypot(x - u, z - v))
                box(
                    u,
                    g - 1,
                    v,
                    u,
                    g + k,
                    v,
                    "packed_ice" if ice else "granite" if t == 1 else "mossy_cobblestone",
                )
            if t == 1:
                box(x - 1, g + 1, z, x + 1, g + 2, z + 2, air)
        options = [p for p in options if math.dist(p, (x, z)) >= 6]
        rng.shuffle(options)
        for j in range(1 if aviary else min(5, 1 + len(pts) // 225)):
            if not options:
                break
            u, v = options.pop()
            if not ice:
                tree(u, surface_y(u, v), v, 1 if aviary else 2, t == 0, t == 5)
            options = [p for p in options if math.dist(p, (u, v)) > 4.5]
    if s == "panda":
        for x, z in sorted(dry):
            if far(x, z) and rng.random() < 0.11:
                h = surface_y(x, z)
                box(x, h + 1, z, x, h + rng.randint(3, 6), z, "bamboo[leaves=large,age=1,stage=1]")
    # Secondary groups are added after all original IDs have been assigned.
    assert a["num"] == len(poses) + len(GROUPS.get(s, ()))
    for j, (x, z) in enumerate(poses):
        assert (x, z) in pts - rim, (s, x, z)
        if wet:
            assert (x, z) in water, (s, x, z)
        y = g + 1
        size = (
            1.17
            if s in ("otter", "parrot", "toucan", "lemur", "golden_monkey", "gibbon", "red_panda", "koala")
            else 1
        ) * (0.78 if j else 1)
        if s in TREETOP:
            if s in ("parrot", "toucan"):
                display("perch", x + 0.5, y, z + 0.5)
                y += 1.77
            else:
                box(x, g + 1, z, x, g + 2 + j, z, beam)
                box(x - 1, g + 3 + j, z, x + 1, g + 3 + j, z, "stripped_oak_log[axis=x]")
                y += 3 + j
                if s == "koala":
                    box(x, g + 1, z - 1, x, g + 5, z - 1, "acacia_log")
                    box(x - 1, g + 6, z - 1, x + 1, g + 6, z - 1, "acacia_leaves[persistent=true]")
        elif wet:
            y -= {"hippo": 1.51, "otter": 0.42, "crocodile": 0.56, "sea_lion": 0.8, "penguin": 0.61}[s]
        elif s == "flamingo":
            y -= 0.51
        angle = round(degrees(atan2(x - front[0], front[1] - z)))
        # Preserve a useful orientation at rest, even at the far end of the route.
        dist = 0 if s in TREETOP or s == "python" else min(2.85, round(thick[x, z] * 0.36, 2))
        if wet:
            dist = min(dist, 1.66)
        if s == "elephant":
            dist = 1.6
        u, v, w = x + 0.5, round(y, 3), z + 0.5
        display(
            s + "_0", u, v, w, angle, size, "sh_w" + str(len(anchors)), 0 if wet or s in TREETOP else 0.42
        )
        anchors.append((s, X + u, v, Z + w, angle, dist))
    # Animal markers sit on the visitor side. Do not place signs in the centre of the path.
    x, z = sign
    y = base(x, z)
    dx, dz = front[0] - x, front[1] - z
    d = max(1, hypot(dx, dz))
    if s != "otter":
        label(
            x + 0.5 + dx / d * 0.85,
            max(y, base(*front)) + 2.22,
            z + 0.5 + dz / d * 0.85,
            a["name"] + "  ·  " + str(a["num"]) + " 只",
            1.22,
            0.28,
        )
    # Low relief, native shrubs, stones and perches break up the horizon of each run.
    for u, v in sorted(dry):
        if not far(u, v) or thick[u, v] < 1.6:
            continue
        y0 = surface_y(u, v)
        above = get(u, y0 + 1, v)
        if above not in ("short_grass", air, "dandelion", "oxeye_daisy") or get(u, y0, v) not in (
            "grass_block",
            "sand",
            "moss_block",
            "sandstone",
            "coarse_dirt",
            "snow_block",
        ):
            continue
        ridge = sin(0.43 * u + 0.61 * v) + cos(0.84 * v - 0.13 * u)
        if ridge > 1.42 and thick[u, v] < 4.5:
            put(
                u,
                y0 + 1,
                v,
                (
                    "packed_ice"
                    if ice
                    else (
                        "azalea_leaves[persistent=true]"
                        if t in (2, 3, 5)
                        else "mossy_cobblestone" if t == 4 else "smooth_sandstone"
                    )
                ),
            )
        elif (u * 13 + v * 7) % 37 == 0 and get(u, y0, v) in (turf, "moss_block"):
            put(u, y0 + 1, v, "flowering_azalea")
    if s in ("golden_monkey", "gibbon", "lemur"):
        u, v = poses[0]
        U, V = poses[1]
        for j in range(1, 10):
            xx = round(u + (U - u) * j / 10)
            zz = round(v + (V - v) * j / 10)
            if (xx, zz) in dry:
                put(xx, g + 5, zz, "dark_oak_fence")
    if s in ("elephant", "giraffe"):
        for u, v in ([(41, 60), (58, 52), (54, 39)] if s == "elephant" else [(78, 61), (92, 60), (95, 74)]):
            tree(u, surface_y(u, v), v, 3, True)
        for u, v in sorted(dry):
            if thick[u, v] > 4 or (u, v) in water or not far(u, v):
                continue
            y0 = surface_y(u, v)
            if y0 <= g + 1 and get(u, y0, v) in ("sand", turf, "coarse_dirt") and (u * 13 + v * 7) % 7 == 1:
                put(u, y0 + 1, v, "hay_block" if u % 10 == 0 else "azalea_leaves[persistent=true]")
    if wet:
        for u, v in sorted(water):
            if min(hypot(u - xx, v - zz) for xx, zz in poses) < 3:
                continue
            if (u * 11 + v * 7) % 19 == 0 and thick[u, v] > 3:
                put(u, g - 3, v, "seagrass")
            if thick[u, v] < 4 and (v + u) % 9 == 0:
                box(u, g - 3, v, u, g - 2, v, "packed_ice" if ice else "mossy_cobblestone")

    for p in sorted(rim):
        if (p[0] + p[1] * 7) % 23 == 0:
            x, z = p
            v = max(g + 4, base(x, z) + 4)
            if get(x, v, z) == air:
                put(x, v, z, light)


def tower():
    x, z = 131, 118
    # Two-block-wide continuous helical stair. Each turn has a level two-by-two landing.
    y = 83
    for i in range(-5, 6):
        for j in range(-5, 6):
            u, v = x + i, z + j
            assert (u, v) not in pens
            r = max(abs(i), abs(j))
            put(u, y, v, wood if r == 5 else pale)
            box(u, y + 1, v, u, y + 17, v, air)
            if r == 5:
                if not (i == 5 and j in (-1, 0, 1)):
                    box(u, y + 1, v, u, y + 12, v, "light_gray_stained_glass")
                else:
                    box(u, y + 4, v, u, y + 12, v, "light_gray_stained_glass")
                put(u, y + 12, v, wood)
                put(u, y + 13, v, "dark_oak_fence")
                if i * j == 0 or abs(i) == abs(j):
                    put(u, y + 14, v, "lantern")
            if r == 2:
                box(u, y + 1, v, u, y + 12, v, beam if i * j else "sea_lantern")
                put(u, y + 13, v, "dark_oak_fence")
            if r < 2:
                put(u, y + 12, v, wood)
            if r in (3, 4):
                n = 0
                if j >= 3:
                    n = 3 + max(0, min(6, 3 - i))
                elif i <= -3:
                    n = 9 + max(0, min(6, 3 - j))
                elif j <= -3:
                    n = 15 + max(0, min(6, 3 + i))
                elif i >= 3:
                    n = j if j >= 0 else 24 + j
                # Horizontal deck around the upper end of the stairwell.
                if n <= 16:
                    put(u, y + 12, v, oak)
                if n:
                    box(u, y + 1, v, u, y + n // 2, v, oak)
                    if n % 2:
                        put(u, y + 1 + n // 2, v, "oak_slab")
                if n >= 22 and i >= 3:
                    box(u, y + 1, v, u, y + 4, v, air)
    for a in (-3, 3):
        for b in (-3, 3):
            box(x + a, y + 13, z + b, x + a, y + 16, z + b, beam)
            put(x + a, y + 17, z + b, wood)
        box(x - 3, y + 16, z + a, x + 3, y + 16, z + a, "stripped_spruce_log[axis=x]")
        box(x + a, y + 16, z - 3, x + a, y + 16, z + 3, "stripped_spruce_log[axis=z]")
    box(x - 3, y + 17, z - 3, x + 3, y + 17, z + 3, wood)
    put(x, y + 15, z, light)
    display("reservoir", x + 0.5, y + 18, z + 0.5)
    label(x + 6.11, y + 3.5, z + 0.5, "观景水塔  ↑", 1.84, 0.5, -90)
    label(x + 0.5, y + 14.35, z + 4.86, "南门  ·  星光乐园", 1.3, 0.22, 180)
    label(x + 0.5, y + 14.35, z - 4, "北  ·  猛兽山谷", 1.3, 0.22, 0)


def kiosk(x, y, z, f=0):
    # Broad canopy and a two-stall washroom. A half wall shields each stall.
    def pos(i, j):
        return [(x + i, z + j), (x + j, z - i), (x - i, z - j), (x - j, z + i)][f]

    for i in range(-4, 5):
        for j in range(-3, 4):
            u, v = pos(i, j)
            assert (u, v) not in pens, (x, z, u, v)
            for h in range(min(base(u, v), y) - 1, y):
                put(u, h, v, tan)
            box(u, y + 1, v, u, max(base(u, v) + 3, y + 6), v, air)
            put(u, y, v, pale)
            if abs(i) <= 3 and abs(j) <= 2:
                if abs(i) == 3 or j == -2 or (i == 0 and j <= 0) or j == 1 and abs(i) != 2:
                    box(u, y + 1, v, u, y + 3, v, beam if abs(i) == 3 else quartz)
                if j == 1 and abs(i) == 2:
                    gate(u, y + 1, v, "south" if not f % 2 else "west")
                if j == -1 and abs(i) == 2:
                    put(u, y + 1, v, "water_cauldron[level=3]")
                    put(u, y + 2, v, "tripwire_hook[facing=" + ["south", "east", "north", "west"][f] + "]")
                if j == 0 and abs(i) == 1:
                    put(
                        u,
                        y + 1,
                        v,
                        "quartz_stairs[facing="
                        + ["west", "south", "east", "north"][(f + (2 if i > 0 else 0)) % 4]
                        + "]",
                    )
                if j == 0 and abs(i) == 2:
                    put(u, y + 3, v, "sea_lantern")
            put(u, y + 4, v, wood)
            if abs(i) <= 3 and abs(j) <= 2:
                put(u, y + 5, v, roof)
            if abs(i) <= 2 and abs(j) <= 1:
                put(u, y + 6, v, "dark_prismarine_slab")
            if abs(i) == 3 and j == 3:
                put(u, y + 3, v, "lantern[hanging=true]")
    u, v = pos(0, 2)
    label(u + 0.5, y + 3.22, v + 0.5, "洗手间", 1.5, 0.29)


def bench(x, y, z, n=3):
    for i in range(n):
        put(x + i, y + 1, z, "spruce_stairs[facing=north]")
        put(x + i, y + 1, z - 1, "flowering_azalea_leaves[persistent=true]")


def front_gate():
    # Central arch. Twin wings carry the tourist counter, shade seats and a roof crest.
    for i in range(-11, 12):
        for j in range(-3, 4):
            x, z = 92 + i, 185 + j
            h = 74
            box(x, min(base(x, z), h) - 1, z, x, h, z, tan)
            box(x, h + 1, z, x, h + 10, z, air)
            put(x, h, z, pale if abs(i) < 4 else oak)
            if abs(i) in (4, 10) and abs(j) == 2:
                box(x, h + 1, z, x, h + 6, z, beam)
                put(x, h + 1, z, tan)
                put(x, h + 5, z, gold)
            if abs(i) > 4 and abs(i) < 10 and j == -2:
                box(x, h + 1, z, x, h + 4, z, quartz)
                if abs(i) == 7:
                    put(x, h + 3, z, "sea_lantern")
            if 6 <= abs(i) <= 9 and j == 1:
                put(x, h + 1, z, "spruce_slab[type=double]" if i < 0 else "spruce_stairs[facing=north]")
            t = 6 if abs(i) <= 5 else 5
            put(x, h + t, z, beam)
            for k in range(4 - abs(j)):
                put(x, h + t + 1 + k, z, roof if k == 3 - abs(j) else wood)
            if abs(j) == 3 and abs(i) in (3, 8):
                put(x, h + t - 1, z, "lantern[hanging=true]")
    box(88, 79, 188, 96, 80, 188, "stripped_dark_oak_log[axis=x]")
    for a in (-1, 1):
        for j in (-1, 1):
            put(92 + a * 5, 78, 185 + 2 * j, "lantern[hanging=true]")
        for i in range(5, 10):
            put(92 + a * i, 75, 188, "moss_block")
            put(92 + a * i, 76, 188, "orange_tulip" if i % 2 else "white_tulip")
    # A level fan-shaped plaza on the south and a gently terraced green edge.
    for i in range(-12, 13):
        for j in range(189, 201):
            x = 92 + i
            if (x, j) in pens:
                continue
            g = base(x, j)
            if abs(i) > 12 - (j - 189) * 0.69:
                continue
            shape(x, j, g, tan if abs(i) > 10 - (j - 189) * 0.69 else pale)
            if g < grade(x, j):
                put(x, g + 1, j, "smooth_sandstone_slab")
            if abs(i) > 9 and j < 193 and j != 189:
                put(x, g + 1, j, "flowering_azalea_leaves[persistent=true]")
    for x, z in [(85, 191), (99, 191), (87, 195), (97, 195)]:
        lamps(x, base(x, z), z)
    for x, z in [(82, 192), (102, 192)]:
        tree(x, base(x, z), z, 2, False, True)
    label(92.5, 79.83, 189.04, "山 海 动 物 园", 3.62, 1.1, 0)
    display("seal", 92.5, 82.5, 188.9, 0, 1.17)
    label(92.5, 79, 181.89, "星光乐园  ·  南出口", 2.25, 0.53, 180)
    label(85.5, 77, 186.11, "游客中心", 1.62, 0.35, 0)
    label(99.5, 77, 186.11, "休息区", 1.62, 0.35, 0)
    for x in [89, 95]:
        put(x, 77, 185, light)
    for z in (125, 131):
        box(3, 66, z, 3, 70, z, beam)
        put(3, 66, z, pale)
    box(2, 70, 124, 4, 70, 132, wood)
    box(2, 71, 125, 4, 71, 131, roof)
    label(1.84, 69.42, 128.5, "西门  ·  山海动物园", 2.08, 0.56, 90)
    label(5.13, 69.42, 128.5, "风车谷  →", 1.74, 0.5, -90)


def facilities():
    tower()
    front_gate()
    # Recessed water gallery and a dry shoulder rail along the opposite side.
    for x in range(176, 196):
        for z in range(99, 103):
            y = base(x, z)
            if (x, z) not in paths:
                continue
            put(x, y, z, oak)
            if x in (178, 191) and z == 100:
                put(x, y + 3, z, light)
    for x in range(176, 195):
        put(x, 66, 102, "sea_lantern" if x % 4 == 0 else wood)
        box(x, 67, 102, x, 70, 102, air)
        put(x, 71, 102, wood)
        if x in (178, 182, 188, 192):
            put(x, 70, 102, "lantern[hanging=true]")
        if x in (176, 194):
            box(x, 67, 102, x, 71, 102, beam)
            put(x, 72, 102, "lantern")
        elif x in (180, 184, 190):
            put(x, 70, 102, light)
    otters = D[species.index("otter")]["num"]
    label(185.5, 70.99, 101.93, f"水獭  ·  {otters} 只  ·  水下观察廊", 1.5, 0.35, 180)
    kiosk(77, 70, 182, 1)
    kiosk(17, 65, 164, 2)
    kiosk(132, 83, 105, 2)
    for x, y, z in [(99, 74, 178), (86, 74, 177), (9, 65, 164), (128, 83, 99), (132, 83, 90)]:
        if all((x + i, z + j) not in paths | pens for i in range(3) for j in (-1, 0)):
            bench(x, y, z)
    for x, z, msg in [
        (92, 164, "← 雨林  ·  草原     湿地  ·  水獭 →"),
        (30, 99, "草原 ↑    高架栈道 →"),
        (126, 34, "← 猛兽山谷     澳洲桉林 →"),
        (135, 95, "← 长颈鹿    水獭馆 →"),
        (207, 98, "← 水下廊    ↑ 澳洲桉林"),
        (136, 153, "观景水塔 ↑    南门 ↙"),
        (26, 128, "← 西门  ·  风车谷"),
        (89, 207, "山海动物园 ↑"),
        (10, 185, "动物园西门 ↑"),
    ]:
        label(x + 0.5, grade(x, z) + 4.33, z + 0.5, msg, 1.58, 0.38)
    for x, z in [(29, 126), (98, 173), (120, 35), (204, 97), (31, 100), (134, 91)]:
        if get(x, base(x, z) + 5, z) == air:
            put(x, base(x, z) + 5, z, light)


def landscaping():
    # Shrubs, colour accents, downlights, distance between signs and trunks.
    spots = []
    trees = []
    for x, z in sorted(domain - pens - paths):
        if (x, z) in ((15, 165), (131, 103)):
            continue
        if (
            not (x > 73 or z < 165)
            or (65 < x < 110 and 174 <= z <= 192)
            or 122 < x < 141
            and 89 <= z <= 125
        ):
            continue
        if 171 <= x <= 199 and 89 <= z <= 108:
            continue
        near = any(p in paths for p in adj(x, z))
        y = base(x, z)
        if near and all(hypot(x - u, z - v) > 10.6 for u, v in spots):
            lamps(x, y, z)
            spots.append((x, z))
        elif (
            not near
            and rng.random() < 0.049
            and not disk(x, z, 2.25) & (paths | pens)
            and all(hypot(x - u, z - v) > 5.6 for u, v in trees)
        ):
            tree(x, y, z, 2, 30 < x < 92 and z < 102, x > 170 or z > 143)
            trees.append((x, z))
        elif near and rng.random() < 0.26:
            put(
                x,
                y + 1,
                z,
                (
                    "flowering_azalea_leaves[persistent=true]"
                    if rng.random() < 0.41
                    else rng.choice(["poppy", "cornflower", "orange_tulip", "oxeye_daisy"])
                ),
            )
    # Discrete lighting high enough to leave headroom even on slab transitions.
    for x, z in sorted(paths):
        y = base(x, z)
        if x % 4 == 0 and z % 4 == 0 and get(x, y + 4, z) == air:
            put(x, y + 4, z, light)


def connect():
    for (x, y, z), b in list(ed.items()):
        if b == "dark_oak_fence":
            sides = []
            for u, v in adj(x, z):
                hit = get(u, y, v)
                if hit.startswith("dark_oak_fence") or hit in (beam, tan, wood, "glass", "dark_prismarine"):
                    sides.append(face((u - x, v - z)) + "=true")
            if sides:
                put(x, y, z, b + "[" + ",".join(sides) + "]")


def add_groups():
    for s, group in GROUPS.items():
        i = species.index(s)
        g = pads[i][0]
        for x, z, angle, size, dist, *stand in group:
            u, w = x + 0.5, z + 0.5
            height = g + 1
            if stand:
                display("perch", u, height, w, angle, stand[0])
                height += 1.77 * stand[0]
            elif s == "otter":
                height -= 0.42
            elif s == "penguin" and dist:
                height -= 0.61
            elif s == "flamingo":
                height -= 0.51
            v = round(height, 3)
            shadow = 0 if stand or get(x, g, z) == "water" else 0.26
            display(s + "_0", u, v, w, angle, size, "sh_w" + str(len(anchors)), shadow)
            anchors.append((s, X + u, v, Z + w, angle, dist))


def make():
    # Reproducible within a persistent test process as well as from the command line.
    ed.clear()
    extra.clear()
    anchors.clear()
    waypoints.clear()
    rng.seed(5361)
    ground()
    for i in range(len(D)):
        enclosure(i)
    landscaping()
    facilities()
    add_groups()
    connect()
    # Cut the three-cell opening in the old Windvale hedge. Retain its adjacent lamp.
    for z in (191, 192, 193):
        assert raw(4, 66, z) == "oak_leaves" and raw(4, 65, z) == pale
        put(4, 66, z, air)
    for x in range(5, 9):
        put(x, 65, 191, tan)
        put(x, 66, 191, air)
        put(x, 65, 192, pale)
    return [(x + X, y, z + Z, b) for (x, y, z), b in sorted(ed.items()) if raw(x, y, z) != b]


def export(dst):
    dst.mkdir(parents=True, exist_ok=True)
    changes = make()
    (dst / "changes.json").write_text(json.dumps(changes))
    (dst / "walk.json").write_text(json.dumps([waypoints, anchors]))
    pack(anchors, dst / "Shanhai-Data.zip")
    with ZipFile(dst / "Shanhai-Models.zip", "w") as z:
        for k, b in assets():
            z.writestr(ZipInfo("assets/shanhai/" + k), b, compress_type=ZIP_DEFLATED)
    cmds = [f"setblock {x} {y} {z} {b} strict" for x, y, z, b in sorted(changes, key=lambda c: c[1])]
    for i in range(0, len(cmds), 34000):
        (dst / f"part{i//34000}.mcfunction").write_text("\n".join(cmds[i : i + 34000]) + "\n")
    (dst / "animals.mcfunction").write_text("\n".join(extra) + "\n")
    print(len(changes), "changes", len(anchors), "animals", len(extra), "displays")


if __name__ == "__main__":
    export(Path(sys.argv[1]))
