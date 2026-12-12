import struct
from io import BytesIO
from nbt import FORMATS


def write(name, root):
    f = BytesIO()

    def num(t, v):
        f.write(struct.pack(FORMATS[t], v))

    def string(v):
        b = v.encode("utf-8")
        f.write(struct.pack(">H", len(b)))
        f.write(b)

    def payload(t, v):
        if t in FORMATS:
            num(t, v)
        elif t == 8:
            string(v)
        elif t == 7:
            num(3, len(v))
            f.write(v)
        elif t in (11, 12):
            num(3, len(v))
            code = "i" if t == 11 else "q"
            f.write(struct.pack(f">{len(v)}{code}", *v))
        elif t == 9:
            subtype, elements = v
            num(1, subtype)
            num(3, len(elements))
            for e in elements:
                payload(subtype, e)
        elif t == 10:
            for k, (kind, data) in v.items():
                num(1, kind)
                string(k)
                payload(kind, data)
            num(1, 0)
        else:
            raise ValueError(t)

    num(1, 10)
    string(name)
    payload(10, root)
    return f.getvalue()
