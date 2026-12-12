"""Read only the two region files of the pre-zoo save, including the carousel relocation."""

from pathlib import Path
import sys, subprocess, zlib, functools

repo = Path(__file__).resolve().parents[2]
sys.path.insert(1, str(repo / "tools/golden-terraces"))
import nbt

base = "863fd27544e4abf6a7bdad706766f76997d336eb"
X, Z = 5200, 4496


@functools.cache
def region(r):
    return subprocess.check_output(
        ["git", "-C", str(repo), "show", base + f":dimensions/minecraft/overworld/region/r.10.{r}.mca"]
    )


@functools.cache
def chunk(x, z):
    assert x // 32 == 10
    b = region(z // 32)
    off = (x % 32 + z % 32 * 32) * 4
    start = int.from_bytes(b[off : off + 3], "big") * 4096
    assert start and b[start + 4] == 2
    return nbt.read(
        zlib.decompress(b[start + 5 : start + 4 + int.from_bytes(b[start : start + 4], "big")])
    )[1]


@functools.cache
def section(x, y, z):
    s = next(s for s in chunk(x, z)["sections"][1][1] if s["Y"][1] == y)["block_states"][1]
    pal = s["palette"][1][1]
    return (
        [(k if isinstance(k, str) else (k.get("id") or k[""])[1]).removeprefix("minecraft:") for k in pal],
        s.get("data", (12, []))[1],
        max(4, (len(pal) - 1).bit_length()),
    )


def raw(x, y, z):
    x += X
    z += Z
    p, a, b = section(x // 16, y // 16, z // 16)
    if len(p) == 1:
        return p[0]
    i, j = divmod(y % 16 * 256 + z % 16 * 16 + x % 16, 64 // b)
    return p[a[i] >> (j * b) & ((1 << b) - 1)]


@functools.cache
def top(x, z):
    return next(
        y
        for y in range(110, 28, -1)
        if raw(x, y, z)
        not in (
            "air",
            "cave_air",
            "light",
            "short_grass",
            "tall_grass",
            "leaf_litter",
            "bush",
            "poppy",
            "cornflower",
            "dandelion",
            "azure_bluet",
            "oxeye_daisy",
        )
    )
