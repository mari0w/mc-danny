"""Extract a reviewed, staged construction into a separate release directory.
Never write into the source repository or the running staging world.
"""

from terrain import nbt, repo, base
from encode_nbt import write
from layout import D
from pathlib import Path
import sys, zlib, json, struct, math, subprocess, gzip, shutil, collections
import functools

work, world, dst = map(Path, sys.argv[1:])
reg = Path("dimensions/minecraft/overworld")


def file(k):
    return reg / k / f"r.10.{rz}.mca"


def orig(path):
    return subprocess.check_output(["git", "-C", str(repo), "show", base + ":" + str(path)])


def baseof(k):
    return readm(orig(file(k)))


def readm(p):
    b = p if isinstance(p, bytes) else p.read_bytes()
    entries = {}
    for i in range(1024):
        start = int.from_bytes(b[4 * i : 4 * i + 3], "big") * 4096
        if not start:
            continue
        length = int.from_bytes(b[start : start + 4], "big")
        assert b[start + 4] == 2
        entries[i] = b[start : start + 4 + length]
    return entries


def decode(c):
    return nbt.read(zlib.decompress(c[5:]))[1]


def encode(d):
    a = zlib.compress(write("", d))
    return struct.pack(">IB", len(a) + 1, 2) + a


def tags(e):
    return e.get("Tags", (9, (8, [])))[1][1]


def sections(chunk):
    return {s["Y"][1]: s for s in chunk["sections"][1][1]}


def palette(s):
    d = s["block_states"][1]
    pal = d["palette"][1][1]
    a = d.get("data", (12, None))[1]
    pal = [v[""][1] if isinstance(v, dict) and "" in v else v for v in pal]
    b = max(4, (len(pal) - 1).bit_length())
    size = 64 // b
    mask = (1 << b) - 1
    return (
        [pal[0]] * 4096
        if len(pal) == 1
        else [pal[(a[j // size] >> (j % size * b)) & mask] for j in range(4096)]
    )


def changes(d, e):
    a, b = sections(d), sections(e)
    for y, s in a.items():
        if not "block_states" in s or s["block_states"] == b[y]["block_states"]:
            continue
        for i, (f, t) in enumerate(zip(palette(s), palette(b[y]))):
            if f != t:
                yield (
                    d["xPos"][1] * 16 + i % 16,
                    y * 16 + i // 256,
                    d["zPos"][1] * 16 + i // 16 % 16,
                ), f, t


def putdat(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(write("", data), mtime=0))


def makefile(k, updates):
    path = file(k)
    b = bytearray(orig(path))
    old = bytes(b)
    # Preserve all unmodified compressed chunks and their timestamps.
    for i, r in updates.items():
        start = int.from_bytes(b[4 * i : 4 * i + 3], "big")
        size = b[4 * i + 3]
        n = (len(r) + 4095) // 4096
        if n > size:
            if start:
                b[start * 4096 : (start + size) * 4096] = bytes(size * 4096)
            start = math.ceil(len(b) / 4096)
            b.extend(bytes(start * 4096 - len(b)))
        b[start * 4096 : (start + max(n, size)) * 4096] = r.ljust(max(n, size) * 4096, b"\0")
        b[4 * i : 4 * i + 4] = ((start << 8) + n).to_bytes(4, "big")
    (dst / path).parent.mkdir(parents=True, exist_ok=True)
    (dst / path).write_bytes(b)
    chunks = readm(dst / path)
    base = readm(old)
    assert chunks == {**base, **updates}
    print(k, len(updates), "chunks", len(chunks), "total")


def repack(s, vals):
    pal = []
    index = {}
    values = []
    for v in vals:
        key = str(v)
        if key not in index:
            index[key] = len(pal)
            pal.append(v)
        values.append(index[key])
    if all(isinstance(v, str) for v in pal):
        t = 8
    else:
        pal = [{"": (8, v)} if isinstance(v, str) else v for v in pal]
        t = 10
    obj = {"palette": (9, (t, pal))}
    if len(pal) > 1:
        bits = max(4, (len(pal) - 1).bit_length())
        size = 64 // bits
        raw = [
            sum(v << (bits * j) for j, v in enumerate(values[i : i + size]))
            for i in range(0, len(values), size)
        ]
        obj["data"] = (12, [v if v < 2**63 else v - 2**64 for v in raw])
    s["block_states"] = (10, obj)
    assert palette(s) == vals


def posof(e):
    return tuple(e[j][1] for j in "xyz")


assert not dst.exists(), "Specify a new staging output directory"
edits_all = {(x, y, z): b for x, y, z, b in json.loads((work / "changes.json").read_text())}
names = set()
animals = []
seen = set()
expected = len((work / "animals.mcfunction").read_text().splitlines())
for rz in [8, 9]:
    marks = {p for p in edits_all if p[2] // 512 == rz}
    hot = {(z // 16 % 32) * 32 + x // 16 % 32 for x, y, z in marks}
    region = baseof("region")
    stage = readm(world / file("region"))
    edits = {}
    cnt = 0
    newbe = 0
    for i in sorted(hot):
        old = decode(region[i])
        d = decode(region[i])
        e = decode(stage[i])
        a = sections(d)
        b = sections(e)
        excluded = collections.defaultdict(dict)
        for (x, y, z), v, w in changes(old, e):
            if (x, y, z) not in marks:
                excluded[y // 16][y % 16 * 256 + z % 16 * 16 + x % 16] = v
        for y in a:
            if y not in b:
                continue
            s, t = a[y], b[y]
            if "block_states" in s and "block_states" in t and 3 <= y <= 6:
                if palette(s) != palette(t):
                    if y in excluded:
                        vals = palette(t)
                        for j, val in excluded[y].items():
                            vals[j] = val
                        repack(s, vals)
                    else:
                        s["block_states"] = t["block_states"]
            for name in ["BlockLight", "SkyLight"]:
                if name in t:
                    s[name] = t[name]
                else:
                    s.pop(name, None)
        d["Heightmaps"] = e["Heightmaps"]
        assert all(posof(ent) not in marks for ent in d["block_entities"][1][1])
        extra = [ent for ent in e["block_entities"][1][1] if posof(ent) in marks]
        if extra and not d["block_entities"][1][1]:
            d["block_entities"] = (9, (10, []))
        d["block_entities"][1][1].extend(extra)
        newbe += len(extra)
        changed = list(changes(old, d))
        assert all(pt in marks for pt, _, _ in changed)
        assert all(pt not in marks for pt, _, _ in changes(d, e))
        cnt += len(changed)
        edits[i] = encode(d)
    print("installed", cnt, "blocks", newbe, "block entities")
    makefile("region", edits)
    assert newbe == 0

    @functools.lru_cache(None)
    def values(i, y):
        return palette(sections(decode(edits[i]))[y])

    def block(x, y, z):
        i = (z // 16 % 32) * 32 + x // 16 % 32
        if i not in edits or not 48 <= y < 112:
            return None
        t = values(i, y // 16)[y % 16 * 256 + z % 16 * 16 + x % 16]
        return t if isinstance(t, str) else t["id"][1]

    for x, y, z in marks:
        v = block(x, y, z)
        assert v == "minecraft:" + edits_all[x, y, z].split("[")[0], (x, y, z, v, edits_all[x, y, z])
    # Keep original data and UUIDs. Only adjust the elevation of wild entities affected by grading.
    original = baseof("entities")
    staged = readm(world / file("entities"))
    updated = {}
    for index in sorted(original.keys() | staged.keys()):
        current = decode(original[index]) if index in original else None
        if current:
            for e in current["Entities"][1][1]:
                uid = tuple(e["UUID"][1])
                assert uid not in seen
                seen.add(uid)
                x, y, z = map(int, e["Pos"][1][1])
                if (x, y, z) in marks or (x, y - 1, z) in marks:
                    assert not tags(e) and not any(
                        k in e for k in ["CustomName", "Owner", "Passengers", "Leash"]
                    )
                    free = (
                        "minecraft:air",
                        "minecraft:light",
                        "minecraft:short_grass",
                        "minecraft:dandelion",
                        "minecraft:oxeye_daisy",
                    )
                    # Lower or raise to the nearest dry block with clearance.
                    levels = [
                        k
                        for k in range(51, 106)
                        if block(x, k - 1, z) not in free + (None, "minecraft:water")
                        and all(block(x, k + j, z) in free for j in (0, 1))
                    ]
                    if levels:
                        h = min(levels, key=lambda v: abs(v - y))
                        if h != y:
                            e["Pos"][1][1][1] = float(h)
                            updated[index] = current
        if index not in staged:
            continue
        stage_chunk = decode(staged[index])
        zoo = [e for e in stage_chunk["Entities"][1][1] if "shanhai" in tags(e)]
        if not zoo:
            continue
        if current is None:
            current = {**stage_chunk, "Entities": (9, (10, []))}
        if not current["Entities"][1][1]:
            current["Entities"] = (9, (10, []))
        for ent in zoo:
            uid = tuple(ent["UUID"][1])
            assert uid not in seen
            seen.add(uid)
            names.add(uid)
            if "sh_animal" in tags(ent):
                animals.append(next(t for t in tags(ent) if t.startswith("sh_w")))
            current["Entities"][1][1].append(ent)
        updated[index] = current
    makefile("entities", {i: encode(d) for i, d in updated.items()})
assert len(names) == expected and sorted(animals) == sorted(
    "sh_w" + str(i) for i in range(sum(a["num"] for a in D))
)
level = nbt.read(gzip.decompress(orig("level.dat")))[1]
level["Data"][1]["DataPacks"][1]["Enabled"][1][1].append("file/Shanhai-Data.zip")
putdat(dst / "level.dat", level)
(dst / "resourcepacks").mkdir()
(dst / "datapacks").mkdir()
shutil.copyfile(world / "resourcepacks/resources.zip", dst / "resourcepacks/resources.zip")
shutil.copyfile(work / "Shanhai-Data.zip", dst / "datapacks/Shanhai-Data.zip")
assert (world / "datapacks/Shanhai-Data.zip").read_bytes() == (
    dst / "datapacks/Shanhai-Data.zip"
).read_bytes()
print(
    "Preserved original UUIDs and added", len(names), "zoo displays with", len(animals), "wildlife models"
)
