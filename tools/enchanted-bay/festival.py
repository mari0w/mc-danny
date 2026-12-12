"""Parade and maze. Do not keep chunks loaded or require a central controller entity."""

from world import *
from hosts import mammal

STARS = [(64, -53), (82, -44), (73, -32)]
START = (-270, 198)


def design():
    # A two-tier illuminated float carries the station master.
    m = art.Model("pageant", 5)
    for x in (-1.26, 1.26):
        for z in (-1.7, 1.7):
            m.box(x, 0.4, z, 0.38, 0.8, 0.76, "navy", "x", 45)
            m.box(1.18 * x, 0.4, z, 0.11, 0.57, 0.54, "honey", "x", 45)
    for h, w, d, c in (
        (0.61, 3.18, 5.3, "marine"),
        (0.84, 3.39, 5.44, "gold"),
        (1.06, 3.24, 5.3, "blue"),
        (1.23, 3.38, 5.44, "cream"),
    ):
        m.box(0, h, 0, w, 0.22, d, c)
    for i in range(15):
        a = 2 * pi * i / 15
        x, z = 1.49 * cos(a), 2.43 * sin(a)
        for j in range(6):
            b = j * pi / 3
            m.box(
                x + 0.21 * cos(b),
                1.65 + 0.21 * sin(b),
                z,
                0.18,
                0.19,
                0.16,
                "warm" if i % 2 else "sky",
                "z",
                degrees(b),
            )
        m.box(x, 1.65, z, 0.24, 0.24, 0.24, "sun", "z", 45)
    m.ring(1.07, 1.48, 0.43, 0.54, "teal", 48)
    m.ring(1.09, 1.8, 0.43, 0.13, "gold", 48)
    m.box(0, 1.74, 0, 1.78, 0.19, 1.78, "jade")
    for i in range(12):
        a = pi * i / 6
        m.box(1.87 * cos(a), 3.21 + 1.87 * sin(a), -1.74, 0.36, 0.36, 0.24, "sun", "z", 45)
    m.hoop(1.87, -1.74, 0.145, 0.22, "gold", 72, 0, 3.21)
    n = len(m.parts)
    mammal(m, "porter", True)
    for elem in m.parts[n:]:
        for k in ("from", "to"):
            elem[k][1] += 1.84 * 16 / m.scale
        if "rotation" in elem:
            elem["rotation"]["origin"][1] += 1.84 * 16 / m.scale


def layout():
    for x, z in STARS:
        place(x, -1, z, "yellow_glazed_terracotta")
        display("crown", x, 1.35, z, 0, 0.187, 0.33)
    text(61, 1.87, -25, "走进树篱，寻找三颗星", 1.12, 0, 0.34)
    text(91, 1.93, -56, "集齐后从这里离园", 1.02, -90, 0.33)
    x, z = START
    box(x - 1, -1, z + 6, x + 1, -1, z + 8, "amethyst_block")
    text(x, 2.32, z + 7, "紫晶台  ·  花车巡游", 1.28, 0, 0.58)
    for dx in (-4, 4):
        display("balloons", x + dx, 0, z + 7)


def install(emit, load, near, run):
    load.append("scoreboard objectives add ebMaze dummy")
    for i, (x, z) in enumerate(STARS):
        near.append(
            f"execute positioned {xyz(x,0,z)} as @a[distance=..1.35,gamemode=!spectator,tag=!ebStar{i}] run function eastbay:maze/{i}"
        )
        emit(
            "maze/" + str(i),
            [
                f"tag @s add ebStar{i}",
                "scoreboard players add @s ebMaze 1",
                "execute at @s run playsound minecraft:block.note_block.chime player @s ~ ~ ~ .6 1.65",
                'title @s actionbar {"text":"迷宫星星  ","color":"yellow","extra":[{"score":{"name":"@s","objective":"ebMaze"}},{"text":" / 3"}]}',
            ],
        )
    near.append(
        f"execute positioned {xyz(91,0,-56)} as @a[distance=..1.8,scores={{ebMaze=3..}}] run function eastbay:maze/finish"
    )
    emit(
        "maze/finish",
        [
            "scoreboard players set @s ebMaze 0",
            *[f"tag @s remove ebStar{i}" for i in range(3)],
            'title @s title {"text":"星光迷宫通关","color":"gold"}',
            "execute at @s run particle minecraft:firework ~ ~2 ~ .4 .4 .4 .065 48 normal @s",
        ],
    )
    # One step per eight game ticks. Emit motion only near spectators.
    road = np.array(plan["parade"]["pointsXZ"], dtype=float) - [X, Z]
    arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(road, axis=0), axis=1))]
    dist = np.linspace(0, arc[-1], math.ceil(arc[-1] / 1.6) + 1)
    coords = np.column_stack([np.interp(dist, arc, col) for col in road.T])
    float_sel = "@e[type=item_display,tag=ebFloat]"
    near.append(
        f"execute positioned {xyz(-270,0,205)} if entity @a[distance=..1.6,gamemode=!spectator] unless score #parade ebTimer matches 1.. run function eastbay:parade/start"
    )
    emit(
        "parade/start",
        [
            "scoreboard players set #parade ebTimer 1",
            "scoreboard players set #wait ebTimer 0",
            'title @a[distance=..28] actionbar {"text":"花车巡游开始","color":"gold"}',
        ],
    )
    run.append("execute if score #parade ebTimer matches 1.. run function eastbay:parade/tick")
    emit(
        "parade/tick",
        [
            "scoreboard players add #wait ebTimer 1",
            "execute unless score #wait ebTimer matches 4.. run return 0",
            "scoreboard players set #wait ebTimer 0",
            "execute unless entity @a[x=6272,y=0,z=3840,dx=1279,dy=259,dz=1151] run return run function eastbay:parade/end",
            "execute store result storage eastbay:parade frame int 1 run scoreboard players get #parade ebTimer",
            "function eastbay:parade/dispatch with storage eastbay:parade",
            "scoreboard players add #parade ebTimer 1",
            f"execute if score #parade ebTimer matches {len(coords)+1}.. run function eastbay:parade/end",
        ],
    )
    emit("parade/dispatch", ["$function eastbay:parade/f$(frame)"])
    emit("parade/end", [f"kill {float_sel}", "scoreboard players set #parade ebTimer 0"])
    # Remove stale displays left by a previously unloaded section when players return.
    near.append(
        "execute unless score #parade ebTimer matches 1.. if score #host ebTimer matches 0 as @e[type=item_display,tag=ebFloat] run kill @s"
    )
    item = '{Tags:["ebFloat"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"eastbay:pageant"}},item_display:"none",Invulnerable:1b,teleport_duration:8,transformation:{scale:[5f,5f,5f],translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f]}}'
    emit(
        "parade/draw",
        [
            "kill @e[type=item_display,tag=ebFloat,distance=12..]",
            "execute unless entity @e[type=item_display,tag=ebFloat,distance=..12] run summon item_display ~ ~ ~ "
            + item,
            "tp @e[type=item_display,tag=ebFloat,distance=..12,limit=1,sort=nearest] ~ ~ ~ ~ 0",
            "particle minecraft:cherry_leaves ~ ~4.1 ~ 1.55 .46 1.55 .06 8 normal @a[distance=..48]",
        ],
    )
    for index, (u, v) in enumerate(coords):
        start = coords[max(index - 3, 0)]
        end = coords[min(index + 3, len(coords) - 1)]
        yaw = round(180 + degrees(atan2(start[0] - end[0], end[1] - start[1])), 2)
        for x in range(round(u) - 2, round(u) + 3):
            for z in range(round(v) - 2, round(v) + 3):
                assert get(x, -1, z) not in (air, water)
                assert all(get(x, h, z) == air for h in range(5)), ("parade", x, z)
        origin = f"execute positioned {xyz(u,.04,v)} "
        cmds = [
            origin + "unless entity @a[distance=..46] run kill " + float_sel,
            origin
            + f"if loaded ~ ~ ~ if entity @a[distance=..46] rotated {yaw} 0 run function eastbay:parade/draw",
        ]
        if index % 2 == 0:
            note = [0.707, 0.891, 1.059, 1.414, 1.335, 1.059, 1.189, 0.891][index // 2 % 8]
            cmds.append(
                origin
                + f"if entity @a[distance=..26] run playsound minecraft:block.note_block.bell player @a[distance=..26] ~ ~2 ~ 1.1 {note}"
            )
        emit(f"parade/f{index+1}", cmds)
