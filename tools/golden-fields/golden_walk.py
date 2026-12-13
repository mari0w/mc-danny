import itertools
import random

from terrain import column, get, loose


def height(x, z):
    return column(x, z)[0]


def floor(x, z):
    return column(x, z)[2]


def block(x, y, z):
    return get(x, y, z)


def xyz(p):
    return " ".join(map(str, p))


rng = random.Random(21)
B = {}


def put(x, y, z, b):
    B[x, y, z] = b


def g(x, y, z):
    return B.get((x, y, z), block(x, y, z))


def line(points):
    path = []
    for (x, z), (a, b) in itertools.pairwise(points):
        n = max(abs(a - x), abs(b - z))
        path += [(round(x + (a - x) * i / n), round(z + (b - z) * i / n)) for i in range(n)]
    return path + [points[-1]]


gate = [(5201, 4866), (5197, 4866), (5197, 4860), (5171, 4860)]
route = [
    (5171, 4860),
    (5170, 4861),
    (5135, 4861),
    (5131, 4862),
    (5123, 4870),
    (5119, 4870),
    (5109, 4880),
    (5100, 4880),
]
last = [(5100, 4880), (5098, 4880), (5096, 4881), (5083, 4881), (5081, 4879), (5081, 4876), (5085, 4876)]
secondary = [(5135, 4861), (5135, 4849), (5118, 4849), (5116, 4849), (5101, 4849), (5100, 4850), (5100, 4880)]
path = {}


def width(points, r=1):
    return {(x + i, z + j) for x, z in line(points) for i in range(-r, r + 1) for j in range(-r, r + 1)}


def h(x, z):
    if x <= 5121:
        return 70
    return 65 + sum(x <= t for t in (5161, 5158, 5155, 5152))


def shape(x, y, z, material):
    for i in range(y + 1, max(y + 4, height(x, z) + 1)):
        q = g(x, i, z)
        if q in ["air", "light"] or "leaves" in q:
            continue
        if q.endswith("_log") and i > y + 3:
            break
        if q.endswith("_log"):
            raise ValueError((x, i, z, q))
        if q not in loose | {
            "short_dry_grass",
            "grass_block",
            "dirt",
            "moss_block",
            "flowering_azalea",
            "azalea",
            "smooth_quartz_slab",
            "moss_carpet",
            "bush",
            "wildflowers",
            "pink_petals",
            "dirt_path",
        }:
            raise ValueError(("Unexpected block above path", x, i, z, q))
        put(x, i, z, "air")
    for i in range(y - 1, 40, -1):
        if g(x, i, z) not in loose | {
            "air",
            "short_dry_grass",
            "moss_carpet",
            "azalea",
            "flowering_azalea",
            "bush",
            "wildflowers",
            "pink_petals",
        }:
            break
        put(x, i, z, "mossy_cobblestone" if i % 4 == 0 else "cobblestone")
    put(x, y, z, material)


def mix():
    return rng.choices(
        ["packed_mud", "dirt_path", "coarse_dirt", "gravel", "rooted_dirt"], [47, 24, 10, 9, 10]
    )[0]


for x, z in sorted(width(route)):
    if x > 5170 or x < 5102:
        continue
    y = h(x, z)
    b = mix()
    if x >= 5163:
        b = "smooth_sandstone" if (x + z) % 3 else "smooth_stone"
    if 5151 <= x <= 5162:
        b = "spruce_planks" if x % 3 else "oak_planks"
    if x in (5161, 5158, 5155, 5152):
        b = "spruce_stairs[facing=west]"
    if x == 5121:
        b = "andesite_stairs[facing=west]"
    path[x, z] = y, b
for x, z in sorted(width(secondary[:3])):
    if x < 5120:
        continue
    y = 70 if z <= 4852 else 69
    if x <= 5133 and z <= 4850:
        continue
    b = "andesite_stairs[facing=north]" if z == 4852 else mix()
    path[x, z] = y, b
for x in range(5132, 5139):
    for z in range(4858, 4865):
        if abs(x - 5135) + abs(z - 4861) <= 5:
            path[x, z] = 69, ("cut_sandstone" if (x == 5135 or z == 4861) else "packed_mud")
for x in range(5141, 5148):
    for z in range(4855, 4860):
        if z == 4855 and x in (5141, 5147):
            continue
        path[x, z] = 69, ("spruce_planks" if z <= 4858 else "packed_mud")
for (x, z), (y, b) in path.items():
    shape(x, y, z, b)


def rail(x, y, z, axis="x", t="spruce_fence"):
    props = "east=true,west=true" if axis == "x" else "north=true,south=true"
    put(x, y, z, t + "[" + props + "]")


def post(x, y, z):
    put(x, y, z, "stripped_spruce_log")
    put(x, y + 1, z, "spruce_fence")
    put(x, y + 2, z, "lantern")


for x in range(5151, 5164):
    for z in (4859, 4863):
        y = h(x, z)
        shape(x, y, z, "stripped_spruce_log[axis=x]")
        if x in (5163, 5157, 5151):
            post(x, y + 1, z)
        else:
            rail(x, y + 1, z)
for x in range(5120, 5135):
    for z in range(4847, 4852):
        edge = z in (4847, 4851)
        if x in (5120, 5121, 5133, 5134):
            shape(x, 70, z, "stone_bricks" if edge else "andesite")
        else:
            for i in range(71, 74):
                if g(x, i, z) != "air":
                    put(x, i, z, "air")
            put(
                x,
                70,
                z,
                "stripped_spruce_log[axis=x]" if edge else ("spruce_planks" if x % 4 else "dark_oak_planks"),
            )
            if edge:
                put(x, 69, z, "spruce_log[axis=x]")
                if x in (5122, 5125, 5130, 5132):
                    for y in range(68, 40, -1):
                        if g(x, y, z) not in loose | {"air"}:
                            break
                        put(x, y, z, "stone_bricks" if y <= floor(x, z) + 2 else "spruce_log")
                if x in (5123, 5124, 5126, 5129, 5131):
                    put(
                        x,
                        68,
                        z,
                        "spruce_stairs[half=top,facing="
                        + ("east" if x in (5124, 5129, 5131) else "west")
                        + "]",
                    )
            if x in (5125, 5130):
                put(x, 69, z, "spruce_log[axis=z]")
        if edge:
            if x in (5120, 5125, 5130, 5134):
                post(x, 71, z)
            else:
                rail(x, 71, z)
for x in range(5130, 5138):
    for z in range(4847, 4853):
        if x >= 5135 and z <= 4847 and x <= 5136:
            shape(x, 70, z, "stone_bricks")
            rail(x, 71, z)
for x in range(5114, 5120):
    for z in (4847, 4851):
        if z == 4847 and x < 5118:
            continue
        shape(x, 70, z, "grass_block")
        rail(x, 71, z)
for x, y, z in [
    (5168, 66, 4862),
    (5148, 70, 4863),
    (5139, 70, 4863),
    (5132, 70, 4858),
    (5137, 70, 4854),
    (5130, 70, 4866),
    (5126, 70, 4864),
    (5118, 71, 4868),
    (5114, 71, 4878),
    (5109, 71, 4876),
    (5104, 71, 4882),
]:
    if (x, z) in path:
        continue
    shape(x, y - 1, z, "cobblestone")
    post(x, y, z)
for x in (5142, 5146):
    for z in (4856, 4857, 4858):
        put(x, 70, z, "spruce_stairs[facing=" + ("west" if x == 5142 else "east") + "]")
        put(x + (-1 if x == 5142 else 1), 70, z, "azalea_leaves[persistent=true]")
for x in (5142, 5146):
    post(x, 70, 4855)
for x, z in [(5144, 4855), (5143, 4855), (5145, 4855), (5139, 4859), (5131, 4860)]:
    shape(x, 69, z, "grass_block")
    put(x, 70, z, "flowering_azalea_leaves[persistent=true]")
for x, z in sorted(width(route, 3) | width(secondary[:2], 3)):
    if (x, z) in path or x >= 5164 or x < 5109 or z < 4853:
        continue
    y = floor(x, z)
    if (
        68 <= y <= 70
        and g(x, y, z) == "grass_block"
        and g(x, y + 1, z) in ["air", "short_grass", "tall_grass"]
        and rng.random() < 0.23
        and not any("log" in g(x, j, z) for j in range(y + 1, y + 6))
    ):
        if g(x, y + 1, z) == "tall_grass":
            put(x, y + 2, z, "air")
        put(
            x,
            y + 1,
            z,
            rng.choice(
                [
                    "oxeye_daisy",
                    "cornflower",
                    "allium",
                    "poppy",
                    "short_grass",
                    "azure_bluet",
                    "pink_tulip",
                    "wildflowers[flower_amount=4]",
                ]
            ),
        )
for x, z in [(5148, 4866), (5128, 4858), (5117, 4879), (5139, 4852)]:
    y = floor(x, z)
    if g(x, y, z) != "grass_block":
        continue
    put(x, y, z, "rooted_dirt")
    for j in range(1, 6):
        put(x, y + j, z, "oak_log")
    for j, lim in [(4, 4), (5, 5), (6, 2), (7, 0)]:
        for a in range(-2, 3):
            for b in range(-2, 3):
                if a * a + b * b > lim or (a == b == 0 and j < 6):
                    continue
                if g(x + a, y + j, z + b) == "air":
                    put(
                        x + a,
                        y + j,
                        z + b,
                        rng.choice(["azalea_leaves"] * 9 + ["flowering_azalea_leaves"]) + "[persistent=true]",
                    )
for x in (5099, 5100, 5101):
    for z, b in [
        (4854, "andesite"),
        (4855, "andesite_slab"),
        (4864, "andesite_slab"),
        (4865, "andesite"),
        (4866, "dirt_path"),
    ]:
        put(x, 70, z, b)
for y in (71, 72, 73):
    put(5134, y, 4851, "air")
post(5133, 71, 4851)
for x in range(5164, 5170):
    shape(x, 65, 4863, "mossy_stone_bricks")
    if x == 5169:
        post(x, 66, 4863)
    else:
        rail(x, 66, 4863)
for x, z, y in [(5111, 4847, 71), (5098, 4867, 71), (5103, 4856, 70), (5117, 4851, 71), (5131, 4861, 70)]:
    if (x, z) in width(route) or (x, z) in width(secondary):
        continue
    if block(x, y - 1, z) in ["grass_block", "dirt_path"]:
        post(x, y, z)
side = line(
    [
        (5129, 4852),
        (5129, 4855),
        (5130, 4855),
        (5130, 4859),
        (5127, 4859),
        (5127, 4863),
        (5124, 4863),
        (5124, 4865),
        (5120, 4865),
        (5120, 4867),
        (5115, 4867),
    ]
)
for x, z in side:
    if (x, z) in width(route) or g(x, 70, z).endswith("log"):
        raise ValueError(("Railing crosses path", x, z))
    shape(x, 69, z, "mossy_cobblestone" if (x + z) % 4 == 2 else "cobblestone")
    ends = []
    for dx, dz, k in [(1, 0, "east"), (-1, 0, "west"), (0, -1, "north"), (0, 1, "south")]:
        if (x + dx, z + dz) in side:
            ends.append(k + "=true")
    put(x, 70, z, "spruce_fence[" + ",".join(ends) + "]")
for x, z in [(5129, 4852), (5130, 4859), (5120, 4865), (5115, 4867)]:
    post(x, 70, z)

blocks = B


def old(p):
    return get(*p)


assert len(blocks) == 1242
assert all(
    old(p)
    in {
        "air",
        "grass_block",
        "short_grass",
        "dirt",
        "moss_block",
        "dirt_path",
        "tall_grass",
        "azure_bluet",
        "dandelion",
        "oxeye_daisy",
        "azalea",
        "smooth_quartz_slab",
        "smooth_quartz",
        "allium",
        "flowering_azalea",
        "stone",
    }
    for p in blocks
)
blocks[5117, 70, 4851] = "dirt"
signs = {
    (5164, 67, 4859): (0, ["金穗梯田", "← 麦田磨坊", "WINDMILL", "泳池 →"], ["泳池", "POOL", "", ""]),
    (5138, 70, 4859): (
        12,
        ["金穗梯田", "← 麦田磨坊", "木桥 →", "WINDMILL"],
        ["布湾里", "泳池 ↑", "WOOD BRIDGE ←", ""],
    ),
    (5102, 71, 4878): (
        4,
        ["布湾里", "↑ 泳池主路", "← 木桥回程", "POOL"],
        ["金穗梯田", "麦田磨坊 ↑", "WINDMILL", ""],
    ),
}
guard = set()
for p, (rot, _, _) in signs.items():
    x, y, z = p
    assert old(p) in ("short_grass", "air")
    blocks[p] = f"dark_oak_sign[rotation={rot}]"
    guard.add((x, y - 1, z))
for p in [(5148, 4866), (5128, 4858), (5117, 4879), (5139, 4852)]:
    x, z = p
    for i in [1, 2]:
        guard.add((x, floor(x, z) - i, z))
for x in [5122, 5125, 5130, 5132]:
    for z in [4847, 4851]:
        y = min(j for a, j, b in blocks if x == a and z == b and j < 70)
        guard.add((x, y - 1, z))
guard.update([(5170, 65, 4860), (5175, 65, 4860), (5097, 71, 4880), (5100, 70, 4880)])


def face(s):
    return "{messages:[" + ",".join('{text:"' + l + '"}' for l in s) + '],has_glowing_text:1b,color:"white"}'


name = "Golden-Windmill-Walk.zip"
ns = "golden_walk"
title = "金穗梯田 · 磨坊步道"
paused = "磨坊步道未铺设。请飞到步道上空 Y82 以上再重载。若仍提示暂停，请核对场地变化。"
dependencies = []
display_tag = None
players = []
finish = []
players.append(
    "execute if entity @a[x=5098,y=59,z=4846,dx=73,dy=20,dz=37] run return run function golden_walk:pause"
)
guards = set(blocks) | guard
for p, (_, front, back) in signs.items():
    finish.append(
        "data merge block "
        + xyz(p)
        + " {front_text:"
        + face(front)
        + ",back_text:"
        + face(back)
        + ",is_waxed:1b}"
    )
finish += [
    'tellraw @a {"text":"金穗磨坊步道已铺好。从泳池南侧向西上木阶，左转去磨坊，右转上木桥。","color":"green"}'
]
