"""Original park hosts and a per-player eight-land passport."""

from world import *
from rides import xyz

# Keep these in the same order: the tags are stored on players.
HOSTS = [
    ("porter", "Linden", "栗子站长", -6, 345, "欢迎来小布湾。沿着钟楼后的花街，就能看见城堡。"),
    ("peacock", "Iris", "蓝羽", 25, 155, "绕过喷泉，踩上紫晶台就能看城堡演出。"),
    ("mechanic", "Rivet", "铆钉", -359, -67, "银色天幕下是光轮车站，站上金砖就出发。"),
    ("maker", "Pip", "木豆", -188, -209, "看彩灯下面。冲天赛车有两个并排的座位。"),
    ("gardener", "Sorrel", "小蕨", 55, -23, "沿着树篱找三颗星。出口在东北角。"),
    ("postman", "Reed", "芦笛", 189, -238, "要去地下车站，请从警局大厅的绿宝石入口进入。"),
    ("sailor", "Tide", "小潮", 305, 44, "从木桥登船去找望远镜，也可以去西岸乘独木舟。"),
    ("heron", "Delta", "白汀", 197, 328, "过了吊桥往南走，水雾后面就是漂流河道。"),
]


def mammal(m, kind, wave):
    # Capybara, European badger, stoat, marmot, river otter and a spotted fawn.
    fur, cheek, coat, trim = {
        "porter": ("toast", "cocoa", "marine", "gold"),
        "mechanic": ("shadow", "white", "aqua", "sun"),
        "maker": ("cinnamon", "cream", "cherry", "jade"),
        "gardener": ("wood", "warm", "leaf", "peach"),
        "postman": ("amber", "cream", "blue", "honey"),
        "sailor": ("leather", "warm", "navy", "white"),
    }[kind]
    b = m.box
    for s in (-1, 1):
        b(s * 0.147, 0.145, 0.017, 0.194, 0.282, 0.243, fur)
        b(s * 0.147, 0.068, 0.078, 0.209, 0.134, 0.325, "cocoa")
    b(0, 0.478, 0, 0.51, 0.5, 0.384, coat)
    b(0, 0.53, 0.19, 0.24, 0.39, 0.037, trim)
    b(0, 0.694, 0, 0.56, 0.066, 0.414, trim)
    for j in range(3):
        b(0, 0.40 + j * 0.10, 0.226, 0.041, 0.041, 0.02, "brass", "z", 45)
    for s in (-1, 1):
        up = s == 1 and wave
        b(s * 0.347, 0.75 if up else 0.497, 0, 0.163, 0.399, 0.204, coat, "z", -32 if up else s * 21)
        b(
            s * (0.482 if up else 0.431),
            0.965 if up else 0.302,
            0.037,
            0.168,
            0.174,
            0.203,
            fur,
            "z",
            -24 if up else s * 18,
        )
        for i in (-1, 0, 1):
            b(
                s * (0.486 if up else 0.432) + i * 0.039,
                1.021 if up else 0.252,
                0.14,
                0.026,
                0.049,
                0.023,
                cheek,
            )
    b(0, 0.97, 0, 0.616, 0.506, 0.51, fur)
    b(0, 1.219, 0, 0.48, 0.07, 0.404, fur)
    for s in (-1, 1):
        tall = kind in ("postman", "gardener")
        b(0.255 * s, 1.241, 0.004, 0.144, 0.253 if tall else 0.143, 0.142, fur, "z", -s * 23)
        b(0.255 * s, 1.238, 0.081, 0.073, 0.148 if tall else 0.065, 0.016, "peach", "z", -s * 23)
        if kind == "mechanic":
            b(s * 0.157, 0.997, 0.259, 0.182, 0.454, 0.032, "cream", "z", -s * 11)
        if kind == "postman":
            for i in range(3):
                b(s * 0.31, 1.10 - i * 0.073, 0.13 - i * 0.079, 0.025, 0.047, 0.052, "white")
        b(s * 0.157, 1.036, 0.284, 0.077, 0.088, 0.035, "navy")
        b(s * 0.169, 1.057, 0.306, 0.028, 0.028, 0.012, "white")
        b(s * 0.209, 0.948, 0.263, 0.087, 0.039, 0.021, "peach")
        b(s * 0.065, 0.825, 0.335, 0.105, 0.016, 0.018, "cocoa", "z", s * 18)
    deep = 0.29 if kind == "porter" else 0.156
    b(0, 0.9, 0.252 + deep / 2, 0.37, 0.177, deep, cheek)
    b(0, 0.959, 0.277 + deep, 0.124, 0.061, 0.069, "navy")
    if kind in ("porter", "postman", "sailor"):
        b(0, 1.265, 0.066, 0.49, 0.086, 0.46, coat)
        b(0, 1.324, 0, 0.41, 0.111, 0.342, trim)
        b(0, 1.271, 0.31, 0.39, 0.045, 0.21, coat, "x", 9)
        b(0, 1.33, 0.18, 0.083, 0.083, 0.023, "brass", "z", 45)
    if kind == "mechanic":
        for s in (-1, 1):
            m.hoop(0.121, 0.31, 0.021, 0.024, "gold", 24, s * 0.157, 1.036)
        b(0, 1.036, 0.314, 0.069, 0.026, 0.026, "brass")
    if kind == "postman":
        b(-0.301, 0.444, 0.233, 0.257, 0.211, 0.17, "wood")
        b(-0.30, 0.494, 0.328, 0.26, 0.093, 0.029, "toast")
        b(-0.30, 0.447, 0.352, 0.056, 0.052, 0.016, "gold")
    if kind == "gardener":
        for i in (-1, 0, 1):
            b(-0.193 + i * 0.035, 1.26 - abs(i) * 0.033, 0.157, 0.065, 0.085, 0.088, "peach", "z", i * 45)
        b(-0.19, 1.233, 0.217, 0.038, 0.036, 0.021, "sun")
    if kind == "sailor":
        for j in range(4):
            b(0, 0.368 + 0.078 * j, 0.216, 0.251, 0.037, 0.021, "marine")
        for s in (-1, 1):
            for j in range(3):
                b(s * 0.23, 0.875 + 0.033 * j, 0.418, 0.232, 0.011, 0.012, "cream", "z", s * (j - 1) * 12)
    b(0, 0.333, -0.31, 0.131, 0.119, 0.352, fur, "x", -22)


def bird(m, kind, wave):
    b = m.box
    royal = kind == "peacock"
    coat = "marine" if royal else "white"
    if royal:
        for j in range(-9, 10):
            a = j * (0.15 if wave else 0.115)
            r = 1.15 + 0.07 * cos(j * pi)
            b(
                0.64 * sin(a),
                0.51 + 0.64 * cos(a),
                -0.32 + 0.006 * j,
                0.16,
                1.34,
                0.042,
                "jade" if j % 2 else "teal",
                "z",
                -degrees(a),
            )
            for k, c in enumerate(("gold", "aqua", "navy")):
                b(
                    r * sin(a),
                    0.51 + r * cos(a),
                    -0.236 + 0.021 * k,
                    0.159 - 0.041 * k,
                    0.227 - 0.051 * k,
                    0.023,
                    c,
                    "z",
                    -degrees(a),
                )
    for s in (-1, 1):
        b(0.11 * s, 0.246, 0, 0.039, 0.483, 0.044, "brass")
        b(0.11 * s, 0.035, 0.055, 0.147, 0.062, 0.216, "brass")
        b(s * 0.177, 0.604, 0, 0.16, 0.27, 0.469, "blue" if royal else "mist", "x", -17)
    b(0, 0.614, 0, 0.357, 0.381, 0.59, coat)
    b(0, 0.862, 0.188, 0.159, 0.488, 0.183, coat, "x", 9)
    b(0, 1.122, 0.22, 0.285, 0.239, 0.301, coat)
    for s in (-1, 1):
        b(s * 0.127, 1.146, 0.29, 0.051, 0.071, 0.056, "navy")
        b(s * 0.148, 1.157, 0.312, 0.016, 0.023, 0.017, "cream")
    b(0, 1.093, 0.45, 0.106, 0.08, 0.201 if royal else 0.38, "gold", "x", 8)
    if royal:
        for i in (-1, 0, 1):
            b(i * 0.071, 1.32, 0.187, 0.035, 0.184, 0.032, "navy", "z", -i * 22)
            b(i * 0.10, 1.41, 0.187, 0.077, 0.07, 0.064, "aqua")
    else:
        b(0, 1.237, 0.219, 0.169, 0.054, 0.184, "red")
        for s in (-1, 1):
            b(
                s * (0.413 if wave else 0.227),
                0.78 if wave else 0.598,
                -0.048,
                0.146,
                0.686,
                0.324,
                "white",
                "z",
                -s * (62 if wave else 19),
            )


def design():
    for kind, *_ in HOSTS:
        for wave in (False, True):
            m = art.Model(kind + ("_wave" if wave else ""), 2)
            (bird if kind in ("heron", "peacock") else mammal)(m, kind, wave)


def place_hosts():
    for kind, name, _, x, z, _ in HOSTS:
        # A low dais next to the walkway leaves the boarding pad clear.
        box(x - 1, 0, z - 1, x + 1, 3, z + 2, air)
        box(x - 1, -1, z - 1, x + 1, -1, z + 2, cream)
        place(x, 0, z, "smooth_quartz_slab")
        place(x, -1, z + 1, lan)
        display(kind, x, 0.5, z, dist=0.68)
        entities[(X + x) // 16, (Z + z) // 16][-1]["Tags"][1][1].append("ebhost_" + kind)
        text(x, 2.72, z, name, 1.04, 0, 0.25)


def install(emit, load, near, run):
    load.extend(["scoreboard objectives add ebBook dummy", "scoreboard objectives add ebGreets dummy"])
    run.append(
        "execute if entity @a[scores={ebGreets=1..}] run scoreboard players remove @a[scores={ebGreets=1..}] ebGreets 1"
    )
    load.append("scoreboard objectives add ebGuide trigger")
    run.extend(
        [
            "execute as @a[scores={ebGuide=1..}] at @s run function eastbay:passport",
            "scoreboard players reset @a[scores={ebGuide=1..}] ebGuide",
            "scoreboard players reset @a[scores={ebGuide=..-1}] ebGuide",
            "scoreboard players enable @a ebGuide",
        ]
    )
    book = ['tellraw @s {"text":"东部乐园   ·   游园护照   X / Z","color":"gold"}']
    hosts = []
    near.append("execute if score #host ebTimer matches 0 run function eastbay:hosts")
    near.extend(
        [
            "scoreboard players add #host ebTimer 1",
            "execute if score #host ebTimer matches 5.. run scoreboard players set #host ebTimer 0",
        ]
    )
    for kind, name, cn, x, z, msg in HOSTS:
        for stamp, color, condition in [("✓", "green", "if"), ("○", "gray", "unless")]:
            msg = dict(text=f"{stamp}  {cn}    {X+x} / {Z+z}", color=color)
            book.append(
                f"execute {condition} entity @s[tag=ebMet_{kind}] run tellraw @s "
                + json.dumps(msg, ensure_ascii=False)
            )
        pos = xyz(x, 0, z)
        who = f"@e[type=item_display,tag=ebhost_{kind},distance=..3,limit=1]"
        here = f"execute positioned {pos} if loaded ~ ~ ~ "
        guests = "@a[distance=..4.5,gamemode=!spectator]"
        hosts.extend(
            [
                here
                + f"as {guests} unless score @s ebRide matches 1.. unless score @s ebGreets matches 1.. unless entity @s[tag=ebMet_{kind}] run function eastbay:greet/{kind}",
                here
                + f"if entity {guests} as {who} unless entity @s[tag=ebWaving] run function eastbay:wave/{kind}",
                here
                + f"unless entity {guests} as {who} if entity @s[tag=ebWaving] run function eastbay:rest/{kind}",
            ]
        )
        for state, suffix, action in [("wave", "_wave", "add"), ("rest", "", "remove")]:
            emit(
                state + "/" + kind,
                [
                    f'data modify entity @s item.components."minecraft:item_model" set value "eastbay:{kind}{suffix}"',
                    f"tag @s {action} ebWaving",
                ],
            )
        emit(
            "greet/" + kind,
            [
                f"tag @s add ebMet_{kind}",
                "scoreboard players add @s ebBook 1",
                "scoreboard players set @s ebGreets 40",
                f'tellraw @s {{"text":"{cn}  ·  {msg}","color":"aqua"}}',
                'title @s actionbar {"text":"乐园护照  ","color":"gold","extra":[{"score":{"name":"@s","objective":"ebBook"}},{"text":" / 8"}]}',
                "execute at @s run playsound minecraft:block.note_block.chime player @s ~ ~ ~ 0.56 1.33",
                'execute if score @s ebBook matches 8 run title @s title {"text":"八区集章完成","color":"gold"}',
                "execute if score @s ebBook matches 8 at @s run particle minecraft:firework ~ ~2 ~ .5 .45 .5 .06 40 normal @s",
            ],
        )
    book.append('tellraw @s {"text":"金砖乘坐  ·  绿砖换场  ·  紫晶开场  ·  潜行下车","color":"yellow"}')
    book.append(
        'tellraw @s {"text":"花车巡游 6610 / 4557    城堡秀 6880 / 4435    返程 /trigger ebPark set 2","color":"aqua"}'
    )
    emit("passport", book)
    emit("hosts", hosts)
