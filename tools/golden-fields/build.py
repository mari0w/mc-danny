import argparse
import importlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import region
from terrain import PACKS, get

PROJECTS = ("frostbite_cottage", "moss_quay", "moss_garden", "garden_trees", "golden_walk")


def xyz(p):
    return " ".join(map(str, p))


def commands(site):
    ns = site.ns
    work = f"{ns}:work"
    done = '{phase:"done"}'
    running = '{phase:"running"}'
    chunks = sorted({(x // 16, z // 16) for x, y, z in site.blocks})
    start = [f"execute if data storage {work} {done} run return 0"]
    start.extend(f"execute unless data storage {dep}:work {done} run return 0" for dep in site.dependencies)
    start.extend(
        [
            f"execute if data storage {work} {running} run return run schedule function {ns}:survey 20t replace",
            f'data modify storage {work} phase set value "running"',
            f"data modify storage {work} attempts set value [1,1,1,1,1,1,1,1]",
        ]
    )
    release = []
    check = []
    for i, (x, z) in enumerate(chunks):
        spot = f"{x * 16 + 8} {z * 16 + 8}"
        select = f"execute if data storage {work} {{keep:{{c{i}:0b}}}} run forceload"
        start.extend(
            [
                f"execute store success storage {work} keep.c{i} byte 1 run forceload query {spot}",
                f"{select} add {spot}",
            ]
        )
        release.append(f"{select} remove {spot}")
        check.append(f"execute unless loaded {x * 16 + 8} 64 {z * 16 + 8} run return run function {ns}:retry")
    start.append(f"schedule function {ns}:survey 25t replace")
    release.extend([f"data remove storage {work} keep", f"data remove storage {work} attempts"])
    retry = [
        f"execute unless data storage {work} attempts[0] run return run function {ns}:pause",
        f"data remove storage {work} attempts[0]",
        f"schedule function {ns}:survey 20t replace",
    ]
    pause = [
        f"function {ns}:release",
        f'data modify storage {work} phase set value "waiting"',
        f'tellraw @a {{"text":"{site.paused}","color":"gold"}}',
    ]
    check.extend(site.players)
    for p in sorted(site.guards):
        check.append(f"execute unless block {xyz(p)} minecraft:{get(*p)} run return run function {ns}:pause")
    check.append(f"function {ns}:build")
    build = []
    if ns != "frostbite_cottage":
        build.append(f"execute unless data storage {work} {running} run return 0")
    for p, b in sorted(site.blocks.items(), key=lambda kv: kv[0][1]):
        full = b if ":" in b else "minecraft:" + b
        opt = "" if ns == "golden_walk" and b == "air" else " strict"
        build.append(f"setblock {xyz(p)} {full}" + opt)
    brightness = "brightness:{block:9,sky:15}," if ns == "moss_garden" else ""
    for x, y, z, w, h, t, b in getattr(site, "decor", []):
        scale = ",".join(f"{n:.3f}f" for n in (w, h, t))
        build.append(
            f'summon minecraft:block_display {x:.3f} {y:.3f} {z:.3f} {{Tags:["{site.display_tag}"],{brightness}block_state:{{id:"minecraft:{b}"}},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[{scale}],right_rotation:[0f,0f,0f,1f]}}}}'
        )
    build.extend(site.finish)
    build.extend([f'data modify storage {work} phase set value "done"', f"function {ns}:release"])
    return {
        "release": release,
        "retry": retry,
        "install": start,
        "pause": pause,
        "survey": check,
        "build": build,
    }


def generate(site):
    content = {
        "pack.mcmeta": json.dumps(
            {"pack": {"description": site.title, "min_format": [121, 0], "max_format": [121, 0]}},
            ensure_ascii=False,
        ),
        "data/minecraft/tags/function/load.json": json.dumps({"values": [site.ns + ":install"]}),
    }
    for func, lines in commands(site).items():
        content[f"data/{site.ns}/function/{func}.mcfunction"] = "\n".join(lines) + "\n"
    return content


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("project", choices=PROJECTS)
    parser.add_argument("region", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without -O to retain the terrain checks.")
    if not args.region.is_dir():
        parser.error("Pass the region directory from the pre-build snapshot.")
    region.REGION = args.region
    site = importlib.import_module(args.project)
    content = generate(site)
    with ZipFile(PACKS / site.name) as reference:
        if set(reference.namelist()) != set(content):
            raise ValueError("Unexpected pack layout")
        for filename, text in content.items():
            if reference.read(filename) != text.encode():
                raise ValueError(f"Snapshot or layout differs from the checked pack in {filename}")
    if args.output:
        args.output.mkdir(parents=True, exist_ok=True)
        with ZipFile(args.output / site.name, "x", ZIP_DEFLATED) as out:
            for filename, text in content.items():
                out.writestr(filename, text)
    print(site.name, len(site.blocks), "blocks,", len(content), "files matched")


if __name__ == "__main__":
    main()
