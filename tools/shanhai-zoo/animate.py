"""Shared, distance-gated animal poses. Anchors do not move or require force-loaded chunks."""

from math import cos, sin, pi, radians
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo
import json

STEPS = 40
WET = {"otter", "sea_lion", "hippo", "crocodile", "penguin"}
TREETOP = {"koala", "parrot", "toucan", "gibbon", "golden_monkey", "red_panda", "lemur"}


def frame(s, k, idx, dist):
    a = 2 * pi * ((k + idx * 11) % STEPS) / STEPS
    rest = cos(a) > 0.75
    f = 2 if rest else (1 if (k + idx) % 2 else 3)
    # Local +/-X or Z, a pause at the feeding spot and smooth turns.
    x = dist * min(0.75, cos(a))
    y = 0
    z = 0.285 * dist * sin(a)
    yaw = -79 * sin(a) / (0.22 + abs(sin(a)))
    if s == "penguin" and dist == 0:
        # The dry ledge has no water below the birds. Keep their feet on the snow.
        yaw = 25 * sin(a)
        f = 2 if rest else 0
    elif s in WET:
        y = (0.20 if s == "hippo" else 0.48) * sin(2 * a)
        if s == "otter":
            y = -0.95 + 0.96 * sin(2 * a)
    elif s in TREETOP or s == "python":
        yaw = 24 * sin(a)
        x = z = 0
        if s in ("parrot", "toucan"):
            y = max(0, sin(a * 3)) * 0.17
        f = 0 if not rest else 2
    elif s == "flamingo":
        x *= 0.35
    if s == "elephant" and rest:
        f = 2
    return (x, y, z, yaw, f)


def pack(anchors, out):
    def fmt(v):
        return str(round(v, 5)) + "f"

    def item(s, p):
        return (
            '{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"shanhai:'
            + s
            + "_"
            + str(p)
            + '"}}'
        )

    out = Path(out)
    with ZipFile(out, "w", ZIP_DEFLATED) as arc:

        def emit(key, text):
            arc.writestr(ZipInfo(key), text.encode(), compress_type=ZIP_DEFLATED)

        emit(
            "pack.mcmeta",
            json.dumps(
                {
                    "pack": {
                        "description": "小布湾 · 山海动物园",
                        "min_format": [121, 0],
                        "max_format": [121, 0],
                    }
                },
                ensure_ascii=False,
            ),
        )
        emit("data/minecraft/tags/function/load.json", '{"values":["shanhai:load"]}\n')

        def fn(key, cmds):
            emit("data/shanhai/function/" + key + ".mcfunction", "\n".join(cmds) + "\n")

        fn(
            "load",
            [f"schedule clear shanhai:p{i}" for i in range(STEPS)]
            + ["schedule function shanhai:p0 2t replace"],
        )
        for k in range(STEPS):
            cmds = [
                f"schedule function shanhai:p{(k+1)%STEPS} 9t replace",
                f"execute in minecraft:overworld positioned 5320 76 4592 if entity @a[distance=..215] run function shanhai:active/{k}",
            ]
            fn("p" + str(k), cmds)
            active = []
            for i, (s, u, v, w, angle, dist) in enumerate(anchors):
                x, y, z, yaw, p = frame(s, k, i, dist)
                tr = ",".join(map(fmt, (x, y, z)))
                a = radians(yaw) / 2
                payload = (
                    "{start_interpolation:0,interpolation_duration:9,transformation:{translation:["
                    + tr
                    + "],left_rotation:[0f,"
                    + fmt(sin(a))
                    + ",0f,"
                    + fmt(cos(a))
                    + "]},item:"
                    + item(s, p)
                    + "}"
                )
                start = f"execute positioned {u} {v} {w} if entity @a[distance=..58] as @e[type=item_display,distance=..0.3,tag=sh_w{i},limit=1] "
                active.append(start + "run data merge entity @s " + payload)
                if s == "elephant" and p == 2:
                    active.append(
                        start
                        + "at @s rotated as @s run particle minecraft:splash ^ ^2.4 ^-4.1 .31 .3 .31 .14 12 normal"
                    )
            fn("active/" + str(k), active)
