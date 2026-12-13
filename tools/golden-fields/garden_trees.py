from terrain import footprint, get

garden = footprint("Moss-Garden.zip", "moss_garden")
house = footprint("Moss-Quay.zip", "moss_quay")


def mat(x, y, z):
    return get(x + 5000, y, z + 4700)


roots = [(5, 55, 72), (10, 59, 74)]


def point(x, y, z):
    return (x + 5000, y, z + 4700)


def old(p):
    return get(*p)


blocks = {}
guard = set()
for x in range(1, 17):
    for y in range(67, 78):
        for z in range(50, 65):
            if mat(x, y, z) in {"acacia_log", "acacia_leaves"}:
                blocks[point(x, y, z)] = "air"
assert len(blocks) == 156
for i, (x, z, h) in enumerate(roots):
    for y in range(63, 67):
        assert mat(x, y, z) in ("dirt", "grass_block")
        guard.add(point(x, y, z))
    blocks[point(x, 66, z)] = "rooted_dirt"
    for y in range(67, h + 1):
        blocks[point(x, y, z)] = "oak_log[axis=y]"
    layers = (
        [(1, 1), (0, 5), (-1, 8), (-2, 5), (-3, 1)]
        if i == 0
        else [(1, 1), (0, 5), (-1, 9), (-2, 8), (-3, 5), (-4, 1)]
    )
    for dy, limit in layers:
        for dx in range(-3, 4):
            for dz in range(-3, 4):
                r = dx * dx + dz * dz
                if r > limit or (dy <= 0 and not r):
                    continue
                v = (dx * 5 + dz * 9 + dy * 23 + i * 37) % 17
                if r >= 5 and v in (2, 6, 10, 15):
                    continue
                if dy == layers[-1][0] and v % 2:
                    continue
                if dx == -3 and i:
                    continue
                b = "flowering_azalea_leaves" if v in (1, 9) else "azalea_leaves"
                blocks[point(x + dx, h + dy, z + dz)] = b + "[persistent=true]"
for p, b in blocks.items():
    assert p not in garden and p not in house, p
    assert old(p) in {"air", "acacia_log", "acacia_leaves", "short_grass", "grass_block"}, (p, old(p))
    if old(p) == "grass_block":
        assert b == "rooted_dirt"
name = "Garden-Twin-Trees.zip"
ns = "garden_trees"
title = "苔湾水屋 · 花园双树"
paused = "双树暂缓修整，场地有人、未加载或地形已变。"
dependencies = ["moss_garden", "moss_quay"]
display_tag = None
players = []
finish = []
for x, z, h in roots:
    players.append(
        f"execute if entity @a[x={x + 5000},y=67,z={z + 4700},dx=0,dy={h - 67},dz=0] run return run function garden_trees:pause"
    )
players.append(
    "execute if entity @a[x=5002,y=69,z=4752,dx=11,dy=7,dz=10] run return run function garden_trees:pause"
)
guards = set(blocks) | guard
