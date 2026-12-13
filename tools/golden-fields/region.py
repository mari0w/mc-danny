import gzip
import struct
import zlib
from functools import lru_cache
from io import BytesIO

REGION = None


def nbt(raw):
    stream = BytesIO(raw)

    def get(fmt):
        return struct.unpack(">" + fmt, stream.read(struct.calcsize(">" + fmt)))[0]

    def string():
        return stream.read(get("H")).decode("utf-8", errors="replace")

    def tag(kind):
        if kind in range(1, 7):
            return get(" bhilfd"[kind] if kind != 4 else "q")
        if kind == 7:
            return stream.read(get("i"))
        if kind == 8:
            return string()
        if kind == 9:
            inner = get("B")
            return [tag(inner) for _ in range(get("i"))]
        if kind == 10:
            members = {}
            while inner := get("B"):
                name = string()
                members[name] = tag(inner)
            return members
        if kind in (11, 12):
            count = get("i")
            fmt = ("i", "q")[kind - 11]
            return struct.unpack(f">{count}{fmt}", stream.read(count * (4, 8)[kind - 11]))
        raise ValueError(kind)

    kind = get("B")
    string()
    return tag(kind)


@lru_cache
def chunk(cx, cz):
    path = REGION / f"r.{cx // 32}.{cz // 32}.mca"
    with path.open("rb") as handle:
        handle.seek(4 * ((cx % 32) + 32 * (cz % 32)))
        offset = int.from_bytes(handle.read(3), "big")
        if not offset:
            raise ValueError(f"Missing chunk at {cx}, {cz}")
        handle.seek(offset * 4096)
        size = int.from_bytes(handle.read(4), "big")
        codec, *_unused = handle.read(1)
        data = handle.read(size - 1)
    return nbt({1: gzip.decompress, 2: zlib.decompress, 3: lambda data: data}[codec](data))


@lru_cache
def section(cx, cy, cz):
    data = chunk(cx, cz)
    return next((s.get("block_states", {}) for s in data.get("sections", []) if s["Y"] == cy), {})


def normalize(value):
    if isinstance(value, str):
        return {"id": value}
    if "id" in value:
        return value
    return {"id": value.get("Name", value.get("")), "properties": value.get("Properties", {})}


def block(x, y, z):
    sec = section(x // 16, y // 16, z // 16)
    palette = sec.get("palette", [{"id": "minecraft:air"}])
    if len(palette) == 1:
        return normalize(palette[0])
    bits = max(4, (len(palette) - 1).bit_length())
    entries = 64 // bits
    index = (y % 16) * 256 + (z % 16) * 16 + (x % 16)
    value = (sec["data"][index // entries] >> (bits * (index % entries))) & ((1 << bits) - 1)
    return normalize(palette[value])
