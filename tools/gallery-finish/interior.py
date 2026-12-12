"""Build the reversible interior add-on for an existing gallery (Java 26.3)."""

import argparse
import json
import math
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

TRANSFORM = (
    "{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],"
    "right_rotation:[0f,0f,0f,1f],scale:"
)


def number(n):
    return type(n) in (float, int) and math.isfinite(n)


def refuse(condition, message):
    return (
        "execute "
        + condition
        + " run return run tellraw @s "
        + json.dumps(
            {"text": message, "color": "yellow"},
            ensure_ascii=False,
            separators=(",", ":"),
        )
    )


def compile_interior(plan):
    x0, floor, z0, x1, top, z1 = plan["bounds"]
    if not all(type(n) is int for n in plan["bounds"]) or not (
        0 < x1 - x0 <= 256 and 0 < z1 - z0 <= 256 and top - floor >= 6
    ):
        raise ValueError("Invalid interior bounds")
    zone = f"x={x0},y={floor},z={z0},dx={x1-x0},dy={top-floor},dz={z1-z0}"
    base = floor + 1
    lights = {tuple(p) for p in plan["lights"]}
    new, old, check, decor = [], [], [], []
    changes = {}
    tags = set()

    def inside(x, y, z):
        if not (
            all(number(v) for v in (x, y, z))
            and x0 <= x <= x1
            and floor <= y <= top
            and z0 <= z <= z1
        ):
            raise ValueError(f"Outside gallery: {(x,y,z)}")

    def edit(selector, kind, record, restore):
        x, y, z, size, label = record
        inside(x, y, z)
        if not number(size) or not 0 < size <= 16:
            raise ValueError("Invalid exhibit scale")
        depth = 1.0 if kind == "photo" else float(size)
        transform = TRANSFORM + f"[{float(size)}f,{float(size)}f,{depth}f]}}"
        data = f"Pos:[{float(x)}d,{float(y)}d,{float(z)}d],transformation:{transform}"
        if kind != "photo":
            if not isinstance(label, str) or not label.strip():
                raise ValueError("Missing exhibit label")
            color = "#302c28"
            if restore:
                color = "#4d342b" if kind == "title" else "#3b3030"
            data += ",text:" + json.dumps(
                {"text": label, "color": color, "shadow_color": 0},
                ensure_ascii=False,
                separators=(",", ":") if restore else None,
            )
        return "data merge entity " + selector + " {" + data + "}"

    for exhibit in plan["exhibits"]:
        tag = exhibit["tag"]
        match = re.fullmatch(r"[a-z0-9_.-]+_(photo|caption|title)_[0-9]+", tag)
        if not match or tag in tags:
            raise ValueError(f"Invalid or repeated exhibit tag: {tag}")
        tags.add(tag)
        kind = match[1]
        entity = "item_display" if kind == "photo" else "text_display"
        selector = f"@e[type=minecraft:{entity},tag={tag},{zone},limit=1]"
        check.append(
            refuse("unless entity " + selector, f"缺少展品 {tag}，请先检查原展厅。")
        )
        old.append(edit(selector, kind, exhibit["before"], True))
        new.append(edit(selector, kind, exhibit["after"], False))

    def put(x, z, material):
        inside(x, base, z)
        if type(x) is not int or type(z) is not int or (x, base, z) in changes:
            raise ValueError("Invalid or overlapping fixture footprint")
        prev = "light[level=15,waterlogged=false]" if (x, z) in lights else "air"
        changes[x, base, z] = (prev, material)

    def box(material, x, y, z, w, h, d, axis=None, light=14):
        inside(x, y, z)
        inside(x + w, y + h, z + d)
        state = (
            '{id:"minecraft:'
            + material
            + '"'
            + (',properties:{axis:"' + axis + '"}' if axis else "")
            + "}"
        )
        decor.append(
            f'summon minecraft:block_display {x:.4f} {y:.4f} {z:.4f} {{Tags:["bay_interior_v1"],block_state:{state},brightness:{{block:{light},sky:{light}}},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[{w:.4f}f,{h:.4f}f,{d:.4f}f]}}}}'
        )

    def canopy(x, z, d, w):
        box("stripped_oak_log", x - w / 2, base + 4.76, z - d / 2, w, 0.23, d, "z", 14)
        for i in range(round(w / 0.4)):
            xx = x - w / 2 + i * 0.4
            box(
                "stripped_birch_log",
                xx + 0.05,
                base + 4.57,
                z - d / 2,
                0.3,
                0.2,
                d,
                "z",
                15,
            )
        for k in (-1, 1):
            box(
                "stripped_oak_log",
                x - w / 2,
                base + 4.57,
                z + k * d / 2 - 0.045,
                w,
                0.42,
                0.09,
                "x",
                15,
            )
            xx = x + k * (w / 2 + 0.09)
            box("gray_concrete", xx - 0.108, base + 4.62, z - d / 2, 0.216, 0.28, d)
            box(
                "ochre_froglight",
                xx - 0.086,
                base + 4.55,
                z - d / 2 + 0.04,
                0.22,
                0.075,
                d - 0.08,
                "z",
                15,
            )

    def bench(x, z, n):
        for i in range(n):
            put(x, z + i, "spruce_slab[type=bottom,waterlogged=false]")
        box(
            "gray_concrete",
            x - 0.02,
            base + 0.01,
            z - 0.005,
            1.04,
            0.27,
            n + 0.01,
            light=11,
        )
        box(
            "stripped_spruce_log",
            x - 0.058,
            base + 0.27,
            z - 0.058,
            1.116,
            0.255,
            n + 0.116,
            "z",
            15,
        )
        box(
            "brown_terracotta",
            x + 0.035,
            base + 0.515,
            z + 0.04,
            0.93,
            0.07,
            n - 0.08,
            light=12,
        )

    def planter(x, z, shrub):
        put(x, z, "smooth_quartz")
        box(
            "light_gray_concrete",
            x - 0.08,
            base + 0.015,
            z - 0.08,
            1.16,
            0.14,
            1.16,
            light=11,
        )
        box(
            "smooth_quartz",
            x - 0.125,
            base + 0.15,
            z - 0.125,
            1.25,
            0.89,
            1.25,
            light=15,
        )
        box("podzol", x - 0.03, base + 1.03, z - 0.03, 1.06, 0.04, 1.06)
        if shrub:
            box(
                "azalea_leaves",
                x - 0.1,
                base + 1.035,
                z - 0.11,
                1.2,
                0.46,
                1.22,
                light=15,
            )
            box(
                "azalea_leaves",
                x + 0.04,
                base + 1.36,
                z + 0.02,
                0.92,
                0.27,
                0.96,
                light=15,
            )
            return
        box("dark_oak_log", x + 0.38, base + 1.05, z + 0.39, 0.2, 1.32, 0.19)
        box(
            "azalea_leaves", x - 0.31, base + 2.03, z - 0.21, 1.48, 0.88, 1.47, light=15
        )
        box(
            "azalea_leaves", x + 0.26, base + 2.31, z - 0.36, 0.99, 0.94, 1.15, light=15
        )
        box("azalea_leaves", x - 0.19, base + 2.7, z + 0.05, 0.96, 0.79, 0.94, light=15)
        box("azalea_leaves", x + 0.22, base + 1.84, z + 0.24, 1.1, 0.56, 0.83)

    for kind, x, z, *args in plan["fixtures"]:
        if not number(x) or not number(z):
            raise ValueError("Invalid fixture position")
        if kind == "canopy":
            length, width = args
            if not all(number(v) and 0.4 <= v <= 32 for v in args):
                raise ValueError("Invalid canopy dimensions")
            canopy(x, z, length, width)
        elif (
            kind == "bench"
            and len(args) == 1
            and type(args[0]) is int
            and 1 <= args[0] <= 32
        ):
            bench(x, z, args[0])
        elif kind in ("tree", "shrub") and not args:
            planter(x, z, kind == "shrub")
        else:
            raise ValueError(f"Invalid fixture: {kind}")

    if not tags or not changes or len(tags) + len(changes) + len(decor) > 4000:
        raise ValueError("Empty or oversized gallery")
    for x, y, z in changes:
        prev, m = changes[x, y, z]
        new.append(f"setblock {x} {y} {z} minecraft:{m} strict")
        old.append(f"setblock {x} {y} {z} minecraft:{prev} strict")

    def ready(remove):
        out = [
            refuse("unless dimension minecraft:overworld", "请先回主世界。"),
            refuse(
                ("unless" if remove else "if")
                + " data storage bay_interior:state installed",
                "尚未安装。" if remove else "已安装，请勿重复运行。",
            ),
            refuse(
                "if entity @a[gamemode=!spectator," + zone + "]",
                "施工前请让玩家先离开三个展厅。",
            ),
        ]
        # Include the upper edge of the entity selector in the chunk check.
        for x in range(x0 // 16 * 16, x1 + 2, 16):
            for z in range(z0 // 16 * 16, z1 + 2, 16):
                out.append(
                    refuse(
                        f"unless loaded {x} {base} {z}",
                        "请靠近博物馆，待展厅区块加载后重试。",
                    )
                )
        if not remove:
            out.append(
                refuse(
                    f"if entity @e[type=minecraft:block_display,tag=bay_interior_v1,{zone}]",
                    "发现已有装饰，请检查原展厅。",
                )
            )
        for (x, y, z), (prev, m) in changes.items():
            out.append(
                refuse(
                    f"unless block {x} {y} {z} minecraft:{m if remove else prev}",
                    f"现场方块已改变，请检查 {x} {y} {z}。",
                )
            )
            out.append(
                refuse(
                    f"unless block {x} {floor} {z} minecraft:light_gray_concrete",
                    "需要先完成上一版纯色展厅改造。",
                )
            )
        return out + check

    apply = (
        ready(False)
        + new
        + decor
        + [
            "data modify storage bay_interior:state installed set value 1b",
            'tellraw @s {"text":"三间展厅布置完成。","color":"green"}',
        ]
    )
    undo = (
        ready(True)
        + [f"kill @e[type=minecraft:block_display,tag=bay_interior_v1,{zone}]"]
        + old
        + [
            "data remove storage bay_interior:state installed",
            'tellraw @s {"text":"已恢复上一版展厅布置。","color":"green"}',
        ]
    )
    return {"apply": apply, "undo": undo}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    functions = compile_interior(json.loads(args.plan.read_text(encoding="utf-8")))
    meta = {
        "pack": {
            "description": "Little Bay Museum | Interior study",
            "min_format": [121, 0],
            "max_format": [121, 0],
        }
    }
    with ZipFile(args.output, "x", compression=ZIP_DEFLATED) as archive:
        archive.writestr("pack.mcmeta", json.dumps(meta))
        for name, lines in functions.items():
            archive.writestr(
                f"data/bay_interior/function/{name}.mcfunction", "\n".join(lines) + "\n"
            )


if __name__ == "__main__":
    main()
