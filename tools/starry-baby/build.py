"""The park's north carousel garden. All coordinates are relative to the centre of the pedestal."""

from collections import Counter
from math import hypot
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from look import st, top
from art import baby, pedestal, bench, objects

baby()
pedestal()
bench()
X, Z = 5217, 4704
blocks = {}
displays = []


def put(x, y, z, block):
    blocks[X + x, y, Z + z] = block


def place(name, x, y, z, yaw):
    m = objects[name]
    tags = ["starry_baby"] if name == "baby" else ["starry_baby", "starry_" + name]
    nbt = (
        "{Tags:"
        + json.dumps(tags, separators=(",", ":"))
        + ',item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"starrybaby:'
        + name
        + '"}},item_display:"none",view_range:3.5f,Rotation:['
        + str(yaw + 180)
        + "f,0f],transformation:{translation:[0f,0f,0f],scale:["
        + ",".join([str(m.scale) + "f"] * 3)
        + "],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}"
    )
    displays.append(f"summon item_display {x+X+.5} {y+m.center:.4f} {z+Z+.5} " + nbt)


def fill(x, z, y, block):
    h, kind = top(X + x, Z + z)
    if h > 74 and kind.endswith("leaves"):
        h, kind = 70, st.block(X + x, 70, Z + z)
    assert 66 <= h <= 71 and (
        kind == "grass_block" or (z == 14 and 0 <= x <= 3 and kind == "oak_leaves")
    ), (x, z, h, kind)
    for j in range(min(h + 1, y), y):
        put(x, j, z, "stone_bricks" if j < 70 else "smooth_sandstone")
    for j in range(y + 1, max(h + 3, 75)):
        put(x, j, z, "air")
    put(x, y, z, block)


ivory = "smooth_sandstone"
edge = "cut_sandstone"
pale = "smooth_quartz"
# Leave the original amusement rides and both boarding pads untouched.
for x in range(-7, 8):
    for z in range(-7, 8):
        d = hypot(x, z)
        if d > 7.55:
            continue
        fill(x, z, 71, "calcite" if d < 3.7 else pale if d <= 6.6 else ivory)
        if d <= 4.0:
            put(x, 72, z, pale if d <= 3.56 else "barrier")
            put(x, 73, z, pale if d <= 3.56 else "barrier")
        elif d < 4.48:
            put(x, 72, z, "barrier")
# Four steps through a gap between the two trees on the carousel promenade.
for x in range(4):
    for z in range(6, 16):
        if z <= 7 and hypot(x, z) < 6.5:
            continue
        fill(
            x,
            z,
            71 if z <= 8 else 70,
            "smooth_sandstone_stairs[facing=north]" if z == 8 else edge if x in (0, 3) else ivory,
        )
# Second approach from the north gate. Keep the link to Windvale intact.
for x in range(-11, 0):
    for z in range(4, 8):
        if hypot(x, z) < 6.6:
            continue
        fill(
            x,
            z,
            70 if x < -7 else 71,
            "smooth_sandstone_stairs[facing=east]" if x == -7 else edge if z in (4, 7) else ivory,
        )


def lightpost(x, z, y):
    fill(x, z, y, edge)
    put(x, y + 1, z, "chiseled_sandstone")
    put(x, y + 2, z, "lantern")


def flowers(x, z, y, k):
    fill(x, z, y, edge)
    put(x, y + 1, z, "moss_block")
    put(x, y + 2, z, ["white_tulip", "pink_tulip", "oxeye_daisy", "pink_tulip"][k % 4])


# A low hedge lines the exposed side of the platform. Keep the walking loop clear.
for z in range(-8, 9):
    for x in range(-8, 9):
        d = hypot(x, z)
        if 7.2 <= d < 8.46 and (z < -1 or x >= 5):
            fill(x, z, 71, edge)
            put(
                x,
                72,
                z,
                (
                    "flowering_azalea_leaves[persistent=true]"
                    if (x + z) % 4 == 1
                    else "azalea_leaves[persistent=true]"
                ),
            )
for x, z in [(-7, -3), (-3, -7), (3, -7), (7, -3), (7, 3), (-7, 3), (5, 6), (-4, 7)]:
    lightpost(x, z, 71)
# Recessed benches flank the carousel approach.
for x, yaw in [(-2, 270), (5, 90)]:
    side = 1 if x > 0 else -1
    for z in range(9, 14):
        for dx in (-1, 0, 1):
            fill(x + dx, z, 70, ivory)
        if z in [9, 13]:
            lightpost(x, z, 70)
        else:
            put(x, 71, z, "barrier")
        flowers(x + side, z, 70, z)
    place("seat", x, 71, 11, yaw)
for x in [-10, -9, -8]:
    for z in [3, 8]:
        flowers(x, z, 70, x + z)
for x in [-6, -5, -4, -3]:
    for z in [8]:
        flowers(x, z, 70, x)
for side in (-1, 1):
    for x in [-4, 4]:
        put(x, 72, side * 3, "light[level=13]")
        put(x, 81, side * 2, "light[level=12]")
    for z in (-3, 3):
        put(2 * side, 75, z, "light[level=12]")
place("podium", 0, 72, 0, 0)
place("baby", 0, 74, 0, 32)
put(0, 80, 0, "light[level=11]")
put(0, 74, 0, "light[level=10]")
edits = [
    (x, y, z, m)
    for (x, y, z), m in sorted(blocks.items(), key=lambda kv: kv[0][1])
    if st.block(x, y, z) != m
]
old = Counter(st.block(*p[:3]) for p in edits)
print(len(edits), old)
assert not set(old) - set(
    "air grass_block short_grass tall_grass oak_leaves dirt bush dandelion poppy cornflower oxeye_daisy".split()
)
cmd = [f"setblock {x} {y} {z} {m} strict" for x, y, z, m in edits] + displays


def school_site():
    # Only the cells touched by the previous installer. Independent of branch history.
    table = json.loads(Path(__file__).with_name("school-site.json").read_text())
    for model, original, runs in table:
        for y, z, x0, x1 in runs:
            for x in range(x0, x1 + 1):
                yield x, y, z, model, original


def installer():
    old_site = "@e[type=item_display,tag=starry_baby,x=5199,y=68,z=4770,dx=30,dy=21,dz=17]"
    new_site = "@e[type=item_display,tag=starry_baby,x=5205,y=68,z=4694,dx=23,dy=21,dz=24]"

    def stop(test, message):
        return "execute " + test + ' run return run tellraw @s "' + message + '"'

    check = [
        stop("unless dimension minecraft:overworld", "请先进入主世界。"),
        stop("if data storage starrybaby:site carousel", "旋转木马旁已有雕像。"),
        stop("if entity " + new_site, "旋转木马旁已有雕像。"),
    ]
    for x, z in [(5206, 4696), (5225, 4696), (5206, 4719), (5225, 4719), (5201, 4772), (5226, 4784)]:
        check.append(stop(f"unless loaded {x} 71 {z}", "请靠近旋转木马，等南北两处地形加载。"))
    for x, y, z, m in edits:
        check.append(
            stop(
                f"unless block {x} {y} {z} {st.block(x,y,z)}",
                f"木马旁地形有变化，施工已取消。请核对 {x} {y} {z}。",
            )
        )
    check.extend(
        [
            stop("if entity @a[x=5206,y=71,z=4696,dx=19,dy=16,dz=23]", "请先退到旋转木马的步道上。"),
            "execute if entity " + old_site + " run return run function starrybaby:move",
            stop("if data storage starrybaby:site installed", "未找到学校旁的旧雕像，请核对存档。"),
            "function starrybaby:place",
        ]
    )
    move = [stop("if entity @a[x=5201,y=71,z=4772,dx=25,dy=16,dz=12]", "请让其他玩家先离开旧址。")]
    for x, y, z, m, orig in school_site():
        move.append(
            stop(f"unless block {x} {y} {z} {m}", f"原址有改动，已停止搬迁。请核对 {x} {y} {z}。")
        )
    move += (
        ["kill " + old_site]
        + [f"setblock {x} {y} {z} {orig} strict" for x, y, z, m, orig in school_site()]
        + ["function starrybaby:place"]
    )
    # Move pigs away from raised paving only if the adjacent escape patch is clear.
    clear = "if block 5208 70 4706 grass_block if block 5208 71 4706 air if block 5208 72 4706 air"
    rescue = (
        "execute " + clear + " run tp @e[type=pig,x=5210,y=70,z=4697,dx=15,dy=3,dz=15] 5208.5 71 4706.5"
    )
    place = (
        [rescue]
        + cmd
        + [
            "data modify storage starrybaby:site carousel set value 1b",
            'tellraw @s "星星阿贝贝已落成，位置在旋转木马北侧。"',
        ]
    )
    return {"apply": check, "move": move, "place": place}


if __name__ == "__main__":
    with ZipFile("StarryBaby-Data.zip", "w", ZIP_DEFLATED) as z:
        z.writestr(
            "pack.mcmeta",
            json.dumps(
                {
                    "pack": {
                        "description": "星光乐园 · 星星阿贝贝",
                        "min_format": [121, 0],
                        "max_format": [121, 0],
                    }
                },
                ensure_ascii=False,
            ),
        )
        for key, lines in installer().items():
            z.writestr("data/starrybaby/function/" + key + ".mcfunction", chr(10).join(lines) + chr(10))
