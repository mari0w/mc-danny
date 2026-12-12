"""Minimal read-only NBT reader for the terrain survey."""

from io import BytesIO
import struct

FORMATS = {1: ">b", 2: ">h", 3: ">i", 4: ">q", 5: ">f", 6: ">d"}


def read(raw):
    f = BytesIO(raw)

    def num(kind):
        fmt = FORMATS[kind]
        return struct.unpack(fmt, f.read(struct.calcsize(fmt)))[0]

    def string():
        return f.read(num(2)).decode("utf-8", "replace")

    def payload(t):
        if t in FORMATS:
            return num(t)
        if t == 8:
            return string()
        if t == 7:
            return f.read(num(3))
        if t in (11, 12):
            n = num(3)
            code = "i" if t == 11 else "q"
            return list(struct.unpack(f">{n}{code}", f.read(n * (4 if t == 11 else 8)))) if n else []
        if t == 9:
            subtype, n = num(1), num(3)
            return subtype, [payload(subtype) for _ in range(n)]
        if t == 10:
            d = {}
            while kind := num(1):
                k = string()
                d[k] = kind, payload(kind)
            return d
        raise ValueError(t)

    assert num(1) == 10
    name = string()
    return name, payload(10)
