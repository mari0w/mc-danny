"""Build a checked, two-stage Minecraft Java 26.3 garden and courtyard pack."""
import argparse
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

STATE = re.compile(r"[a-z0-9_]+(?:\[[a-z0-9_]+=[a-z0-9_]+(?:,[a-z0-9_]+=[a-z0-9_]+)*\])?")
META = {"pack": {"description": "Museum | South garden and stone court",
                 "min_format": [121, 0], "max_format": [121, 0]}}


def combine(plan):
    if not isinstance(plan, dict) or set(plan) != {"garden", "court"}:
        raise ValueError("Expected garden and court lists")
    edits = {}
    for stage in ("garden", "court"):
        if not isinstance(plan[stage], list):
            raise ValueError("Each stage must be a list")
        seen = set()
        for x, y, z, before, after in plan[stage]:
            pos = x, y, z
            if (any(type(n) is not int for n in pos) or not -64 <= y <= 319
                    or max(abs(x), abs(z)) >= 29999984):
                raise ValueError(f"Invalid overworld position {pos}")
            if not all(isinstance(s, str) and STATE.fullmatch(s) for s in (before, after)):
                raise ValueError(f"Invalid block state at {pos}")
            if pos in seen:
                raise ValueError(f"Duplicate in {stage} at {pos}")
            seen.add(pos)
            original, expected = edits.get(pos, (before, before))
            if before != expected:
                raise ValueError(f"Stage mismatch at {pos}")
            edits[pos] = original, after
    result = {p: pair for p, pair in edits.items() if pair[0] != pair[1]}
    if not 1 <= len(result) <= 12000:
        raise ValueError("Expected 1 to 12000 net edits")
    return result


def stop(condition, message):
    chat = json.dumps({"text": message}, ensure_ascii=False)
    return f"execute {condition} run return run tellraw @s {chat}"


def render(edits):
    start = tuple(map(min, zip(*edits)))
    end = tuple(map(max, zip(*edits)))
    if max(b-a for a, b in zip(start, end)) > 192:
        raise ValueError("The site must fit in a 193-block box")
    x, y, z = start
    dx, dy, dz = (b-a for a, b in zip(start, end))
    selector = f"@a[gamemode=!spectator,x={x},y={y},z={z},dx={dx},dy={dy},dz={dz}]"
    lines = [
        stop("unless dimension minecraft:overworld", "请在主世界运行。"),
        stop("if data storage bay_grounds:state installed", "花园与石庭已安装。"),
        stop("if entity " + selector, "请让所有玩家先离开施工区域。"),
    ]
    for cx, cz in sorted({(x//16, z//16) for x, y, z in edits}):
        lines.append(stop(f"unless loaded {cx*16} 64 {cz*16}", "请靠近场地，等区块加载后重试。"))
    writes = []
    for (x, y, z), (before, after) in edits.items():
        pos = f"{x} {y} {z}"
        lines.append(stop(f"unless block {pos} minecraft:{before}", f"原地块不符，未施工。请检查 {pos}。"))
        writes.append(f"setblock {pos} minecraft:{after} strict")
    lines.extend(writes)
    lines.extend(["data modify storage bay_grounds:state installed set value 1b",
                  'tellraw @s {"text":"南门花园与石庭已完成。"}'])
    return "\n".join(lines) + "\n"


def build(plan, output, notes=None):
    edits = combine(plan)
    commands = render(edits)
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as pack:
        pack.writestr("pack.mcmeta", json.dumps(META))
        pack.writestr("data/bay_grounds/function/apply.mcfunction", commands)
        pack.writestr("grounds-plan.json", json.dumps(plan, separators=(",", ":")))
        if notes:
            pack.writestr("README.txt", notes)
    return len(edits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--notes", type=Path)
    args = parser.parse_args()
    count = build(json.loads(args.plan.read_text(encoding="utf-8")), args.output,
                  args.notes.read_text(encoding="utf-8") if args.notes else None)
    print(f"Packed {count} net edits")
