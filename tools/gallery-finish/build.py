"""Compile a gallery renovation and a frame overlay from local inputs."""

import argparse
import json
from pathlib import Path, PurePosixPath
import re
from zipfile import ZipFile

PALETTE = {
    "wall": "minecraft:white_concrete",
    "floor": "minecraft:light_gray_concrete",
    "ceiling": "minecraft:smooth_quartz",
    "strip": "minecraft:pearlescent_froglight",
    "wash": "minecraft:light[level=15,waterlogged=false]",
    "air": "minecraft:air",
}
NAME = re.compile(r"[a-z0-9_.-]+")
BLOCK = re.compile(r"[a-z0-9_.-]+:[a-z0-9_./-]+(?:\[[a-z0-9_=.,-]+\])?")


def tell(message, color="yellow"):
    return "tellraw @s " + json.dumps(
        {"text": message, "color": color}, ensure_ascii=False, separators=(",", ":")
    )


def compile_functions(plan):
    ns = plan["namespace"]
    if not isinstance(ns, str) or not NAME.fullmatch(ns):
        raise ValueError("Invalid namespace")
    bounds = plan["bounds"]
    if len(bounds) != 6 or any(type(n) is not int for n in bounds):
        raise ValueError("Invalid build bounds")
    low, high = bounds[:3], bounds[3:]
    if any(a > b for a, b in zip(low, high)):
        raise ValueError("Build bounds must run from the minimum to the maximum")

    changes = {}
    for row in plan["paint"]:
        x, y, z, before, role = row
        p = (x, y, z)
        if any(type(n) is not int for n in p) or not all(
            a <= n <= b for n, a, b in zip(p, low, high)
        ):
            raise ValueError(f"Point outside build bounds: {p}")
        if p in changes or not BLOCK.fullmatch(before) or role not in PALETTE:
            raise ValueError(f"Invalid or duplicate change: {row}")
        changes[p] = (before, PALETTE[role])
    if not 1 <= len(changes) <= 12000:
        raise ValueError("A plan needs between 1 and 12000 changes")

    storage = f"{ns}:installation"
    finish = f"{ns}:finish"
    bounds_selector = ",".join(
        [f"{axis}={v}" for axis, v in zip("xyz", low)]
        + [f"d{axis}={b-a}" for axis, a, b in zip("xyz", low, high)]
    )
    chunks = sorted({(x // 16, z // 16) for x, _, z in changes})
    check, build, verify = [], [], []
    for p, (before, after) in sorted(
        changes.items(), key=lambda item: (item[0][1], item[0][2], item[0][0])
    ):
        where = " ".join(map(str, p))
        x, y, z = p
        check.append(
            f"execute unless block {where} {before} unless block {where} {after} "
            + f"run return run function {finish}/conflict {{x:{x},y:{y},z:{z}}}"
        )
        build.append(f"setblock {where} {after} strict")
        verify.append(f"execute unless block {where} {after} run return fail")

    return {
        "apply": [
            "execute unless dimension minecraft:overworld run return run "
            + tell("请前往主世界博物馆附近。"),
            f"execute unless data storage {storage} completed run function {ns}:ensure_layout",
            f"execute unless data storage {storage} completed run return fail",
            f"return run function {finish}/apply",
        ],
        "finish/apply": [
            f"execute if data storage {storage} gallery_finish_v2 run return run "
            + tell("街坊展厅的暖白展墙已经安装。"),
            f"execute if entity @a[gamemode=!spectator,{bounds_selector}] run return run "
            + tell("请等展区内的玩家离开后再施工。"),
            *(
                f"execute unless loaded {cx*16} {low[1]+1} {cz*16} run return run "
                + tell("请靠近博物馆，等待区块加载。")
                for cx, cz in chunks
            ),
            f"execute unless function {finish}/check run return fail",
            f"function {finish}/build",
            f"execute unless function {finish}/verify run return run "
            + tell("展厅验收未通过。请检查现场。", "red"),
            f"data modify storage {storage} gallery_finish_v2 set value 1b",
            tell("街坊展厅已更新。照片沿用原编号陈列。", "green"),
        ],
        "finish/check": [*check, "return 1"],
        "finish/conflict": [
            "$" + tell("施工暂停。请查看已改动的方块（$(x) $(y) $(z)）。", "red"),
            "return fail",
        ],
        "finish/build": build,
        "finish/verify": [
            *verify,
            f"execute unless function {ns}:verify_exhibits run return fail",
            "return 1",
        ],
    }


def assemble_data(source, destination, plan):
    functions = compile_functions(plan)
    path = destination / f'data/{plan["namespace"]}/function'
    with ZipFile(source) as archive:
        for name in archive.namelist():
            entry = PurePosixPath(name)
            if entry.is_absolute() or ".." in entry.parts:
                raise ValueError(f"Unsafe entry in the data pack: {name}")
            if (entry.parts[0] == "data" or name == "pack.mcmeta") and not name.endswith("/"):
                target = destination.joinpath(*entry.parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(archive.read(name))
    (path/"ensure_layout.mcfunction").write_bytes((path/"apply.mcfunction").read_bytes())
    for name, lines in functions.items():
        target = path / f"{name}.mcfunction"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")


def assemble_frames(source, destination, namespace):
    folder = f"assets/{namespace}/models/block"
    with ZipFile(source) as archive:
        names = set(archive.namelist())
        photos = sorted(name for name in names if
            name.startswith(folder+"/") and re.fullmatch(r"photo_\d+\.json",name.rsplit("/",1)[-1]))
        if not photos:
            raise ValueError("The photo pack has no matching photo models")
        (destination/folder).mkdir(parents=True, exist_ok=True)
        pack = json.loads(archive.read("pack.mcmeta"))
        pack["pack"]["description"] = "Heritage Gallery · Slim frames"
        (destination/"pack.mcmeta").write_text(json.dumps(pack,ensure_ascii=False)+"\n",encoding="utf-8")
        for name in photos:
            model = json.loads(archive.read(name))
            photo_namespace, texture = model["textures"]["photo"].split(":", 1)
            if f"assets/{photo_namespace}/textures/{texture}.png" not in names:
                raise ValueError(f"Missing texture for {name}")
            model["textures"].update(edge="minecraft:block/gray_concrete",mount="minecraft:block/white_concrete")
            edge, mount, photo = model["elements"]
            edge.update({"from":[0,3.4,7.65],"to":[16,12.6,8.35]})
            mount.update({"from":[.32,3.69,7.59],"to":[15.68,12.31,8.41]})
            photo.update({"from":[.70,3.89375,7.55],"to":[15.30,12.10625,8.45]})
            (destination/name).write_text(json.dumps(model,separators=(",",":"))+"\n",encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--data-pack", type=Path, required=True)
    parser.add_argument("--photo-pack", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Use a new output directory")
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    compile_functions(plan)
    assemble_data(args.data_pack, args.output/"datapack", plan)
    assemble_frames(args.photo_pack, args.output/"frame-overlay", plan["namespace"])


if __name__ == "__main__":
    main()
