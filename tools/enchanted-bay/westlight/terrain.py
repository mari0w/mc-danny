import json
import struct
import sys
import zlib
from argparse import ArgumentParser
from collections import defaultdict
from pathlib import Path
from time import time

HERE = Path(__file__).resolve().parent
REGION = Path("dimensions/minecraft/overworld/region")
sys.path[:0] = [str(HERE.parents[1] / name) for name in ("golden-terraces", "shanhai-zoo")]
import encode_nbt
import nbt


def rows(name):
    return json.loads((HERE / (name + ".json")).read_text(encoding="utf-8"))


def plan():
    regions = defaultdict(lambda: defaultdict(list))
    seen = set()
    for group in ("blocks", "indoor"):
        for x, y, z, old, new in rows(group):
            if (x, y, z) in seen:
                raise ValueError(f"Duplicate position {x} {y} {z}")
            seen.add((x, y, z))
            key = REGION / f"r.{x // 512}.{z // 512}.mca"
            index = x // 16 % 32 + 32 * (z // 16 % 32)
            regions[key][index].append((x, y, z, old, new))
    return regions


def records(raw):
    if len(raw) < 8192 or len(raw) % 4096:
        raise ValueError("Invalid region size")
    result = {}
    for index in range(1024):
        location = struct.unpack_from(">I", raw, index * 4)[0]
        if not location:
            continue
        offset = (location >> 8) * 4096
        capacity = (location & 255) * 4096
        if offset < 8192 or not capacity or offset + capacity > len(raw):
            raise ValueError(f"Invalid chunk location {index}")
        size = struct.unpack_from(">I", raw, offset)[0] + 4
        if not 5 < size <= capacity or raw[offset + 4] & 128:
            raise ValueError(f"Invalid or external chunk {index}")
        result[index] = raw[offset : offset + size]
    return result


def unpack(states):
    palette = list(states["palette"][1][1])
    if len(palette) == 1:
        return palette, [0] * 4096
    bits = max(4, (len(palette) - 1).bit_length())
    width = 64 // bits
    data = states["data"][1]
    if len(data) != (4096 + width - 1) // width:
        raise ValueError("Unexpected section width")
    ids = [(data[i // width] >> (i % width * bits)) & ((1 << bits) - 1) for i in range(4096)]
    if max(ids) >= len(palette):
        raise ValueError("Invalid palette index")
    return palette, ids


def pack(palette, ids):
    strings = all(isinstance(entry, str) for entry in palette)
    entries = [s if strings or not isinstance(s, str) else {"": (8, s)} for s in palette]
    states = {"palette": (9, (8 if strings else 10, entries))}
    if len(palette) > 1:
        bits = max(4, (len(palette) - 1).bit_length())
        width = 64 // bits
        words = []
        for start in range(0, 4096, width):
            value = sum(v << (bits * i) for i, v in enumerate(ids[start : start + width]))
            words.append(value if value < 1 << 63 else value - (1 << 64))
        states["data"] = (12, words)
    if unpack(states)[1] != ids:
        raise ValueError("Palette round trip failed")
    return 10, states


def material(entry):
    if not isinstance(entry, str):
        entry = entry["" if "" in entry else "id"][1]
    return entry.removeprefix("minecraft:")


def target(value):
    if value == "light[level=14]":
        return {
            "id": (8, "minecraft:light"),
            "properties": (10, {"level": (8, "14"), "waterlogged": (8, "false")}),
        }
    return "minecraft:" + value


def change(record, changes):
    if record[4] != 2:
        raise ValueError("Expected a zlib chunk")
    raw = zlib.decompress(record[5:])
    name, tree = nbt.read(raw)
    if tree["DataVersion"][1] != 5023 or tree["Status"][1] != "minecraft:full":
        raise ValueError("Requires a complete Java 26.3 chunk")
    if encode_nbt.write(name, tree) != raw:
        raise ValueError("Lossy chunk round trip")
    blocked = {tuple(obj[k][1] for k in "xyz") for obj in tree["block_entities"][1][1]}
    sections = {s["Y"][1]: s for s in tree["sections"][1][1]}
    groups = defaultdict(list)
    for point in changes:
        groups[point[1] // 16].append(point)
    count = 0
    relight = False
    for sy, points in groups.items():
        sec = sections[sy]
        palette, ids = unpack(sec["block_states"][1])
        modified = False
        for x, y, z, before, after in points:
            if (x // 16, z // 16) != (tree["xPos"][1], tree["zPos"][1]) or (x, y, z) in blocked:
                raise ValueError(f"Wrong chunk or protected block entity at {x} {y} {z}")
            at = (y % 16) * 256 + (z % 16) * 16 + x % 16
            current = palette[ids[at]]
            wanted = target(after)
            if material(current) == after or current == wanted:
                continue
            if material(current) != before:
                raise ValueError(f"{x} {y} {z}: expected {before}, found {current}")
            if wanted not in palette:
                palette.append(wanted)
            ids[at] = palette.index(wanted)
            relight |= before == "air" or y <= 71
            modified = True
            count += 1
        if modified:
            sec["block_states"] = pack(palette, ids)
    if not count:
        return record, 0
    if relight:
        tree.pop("Heightmaps", None)
        tree.pop("isLightOn", None)
        for sec in sections.values():
            sec.pop("BlockLight", None)
            sec.pop("SkyLight", None)
    payload = zlib.compress(encode_nbt.write(name, tree), 5)
    return struct.pack(">IB", len(payload) + 1, 2) + payload, count


def patch(raw, chunks):
    entries = records(raw)
    count = changed = 0
    header = bytearray(raw[:8192])
    for index, changes in chunks.items():
        entries[index], n = change(entries[index], changes)
        if n:
            struct.pack_into(">I", header, 4096 + index * 4, int(time()))
            count += n
            changed += 1
    if not changed:
        return raw, 0, 0
    for index, record in entries.items():
        size = (len(record) + 4095) // 4096
        if size > 255:
            raise ValueError("Oversized chunk")
        struct.pack_into(">I", header, index * 4, (len(header) // 4096 << 8) | size)
        header.extend(record.ljust(size * 4096, b"\0"))
    if records(header) != entries:
        raise ValueError("Region round trip failed")
    return header, count, changed


def build(source, destination):
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    outputs = {}
    cells = chunks = 0
    for path, changes in plan().items():
        data, count, changed = patch((source / path).read_bytes(), changes)
        outputs[path] = data
        cells += count
        chunks += changed
    destination.mkdir()
    (destination / REGION).mkdir(parents=True)
    for path, data in outputs.items():
        with (destination / path).open("xb") as stream:
            stream.write(data)
    print(f"Westlight: {cells} blocks changed in {chunks} chunks across {len(outputs)} region files")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("source", type=Path, help="Unopened park snapshot, west layout")
    parser.add_argument("destination", type=Path, help="New overlay directory, must not exist")
    args = parser.parse_args()
    build(args.source, args.destination)
