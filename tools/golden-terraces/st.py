"""Block lookup in the original overworld region. No save writes."""

import subprocess, zlib, nbt, functools
from pathlib import Path

repo = Path(__file__).resolve().parents[2]
region_file = "dimensions/minecraft/overworld/region/r.9.9.mca"
baseline = "e169752896347eaf29b0f4fc6035f89e683ed8b9"
region = subprocess.check_output(["git", "-C", str(repo), "show", baseline + ":" + region_file])


@functools.lru_cache(None)
def chunk(x, z):
    off = (x % 32 + z % 32 * 32) * 4
    a = int.from_bytes(region[off : off + 3], "big") * 4096
    return nbt.read(zlib.decompress(region[a + 5 : a + 4 + int.from_bytes(region[a : a + 4], "big")]))[1]


@functools.lru_cache(None)
def section(x, y, z):
    s = next(s for s in chunk(x, z)["sections"][1][1] if s["Y"][1] == y)["block_states"][1]
    p = s["palette"][1][1]
    names = [
        (v if isinstance(v, str) else (v.get("id") or v.get(""))[1]).removeprefix("minecraft:")
        for v in p
    ]
    return names, s.get("data", (None, None))[1], max(4, (len(p) - 1).bit_length())


def block(x, y, z):
    p, buf, b = section(x // 16, y // 16, z // 16)
    if len(p) == 1:
        return p[0]
    i, j = divmod((y % 16) * 256 + (z % 16) * 16 + x % 16, 64 // b)
    return p[(buf[i] >> (j * b)) & ((1 << b) - 1)]
