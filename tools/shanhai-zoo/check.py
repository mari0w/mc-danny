"""Clearance and climb test. Heights use half blocks. Requires no game installation."""

from collections import deque
import build as b
import math
from models import proportions


def sight(a, p):
    x, z = p
    v = b.grade(x, z) + 2.62
    s, u, h, w, *_ = a
    x += 0.5
    z += 0.5
    u -= b.X
    w -= b.Z
    h += proportions[s][0] * 1.15 if s in proportions else 1.02
    if s == "giraffe":
        h += 1.68
    if s == "otter":
        h -= 0.83
    for j in range(2, 48):
        k = j / 50
        q = b.get(
            math.floor(x * (1 - k) + k * u),
            math.floor(v * (1 - k) + k * h),
            math.floor(z * (1 - k) + k * w),
        )
        if (
            q
            not in (
                "light",
                "grass",
                "short_grass",
                "barrier",
                "water",
                "air",
                "oxeye_daisy",
                "dandelion",
                "cornflower",
                "seagrass",
                "poppy",
            )
            and "glass" not in q
            and "light[" not in q
        ):
            return q
    return None


def walk():
    nodes = set()
    junction = {(x, z) for x in range(1, 10) for z in (191, 192, 193)}
    for x, z in sorted(b.paths | junction):
        low = b.base(x, z)
        hi = 97 if 126 <= x <= 136 and 113 <= z <= 123 else low + 2
        for y in range(low - 1, hi + 1):
            s = b.get(x, y, z)
            if s in {
                b.wood,
                b.oak,
                b.pale,
                b.tan,
                b.quartz,
                "oak_slab",
                "spruce_slab",
                "smooth_sandstone_slab",
            }:
                if all(b.get(x, y + j, z) in [b.air, b.light] for j in [1, 2]):
                    nodes.add((x, z, 2 * y - (1 if s.endswith("slab") else 0)))
    start = 74, 247, 168
    assert start in nodes
    seen = {start}
    todo = deque([start])
    while todo:
        x, z, y = todo.popleft()
        for u, v in b.adj(x, z):
            for d in [-1, 0, 1]:
                n = u, v, y + d
                if n in nodes and n not in seen:
                    seen.add(n)
                    todo.append(n)
    bypos = {(x, z) for x, z, y in seen}
    missed = b.paths - bypos
    print(
        "walkable",
        len(bypos),
        "excluded",
        len(missed),
        "of",
        len(b.paths),
        "highest",
        max(y for x, z, y in seen) / 2,
    )
    for k, v in b.routes.items():
        diff = v - bypos
        if diff:
            print(k, len(diff), sorted(diff)[:15])
    assert junction <= bypos, junction - bypos
    assert all(path <= bypos for path in b.routes.values())
    assert all(b.raw(x, 82 + (x - 68), 247).endswith("_stairs") for x in range(68, 71))
    for x in range(67, 74):
        assert all(
            b.get(x, h, 247) in ("air", "light") for h in range(min(84, x + 14) + 1, min(84, x + 14) + 4)
        )
    assert any((x == 135 and z == 118 and y == 190) for x, z, y in seen)
    for s, pos, rim in b.waypoints:
        assert pos in bypos, (s, pos)
    assert all(
        any((x, z) in bypos for x, z in b.disk(i, j, 1.5)) for road in b.roads.values() for i, j in road
    )
    for i, a in enumerate(b.D):
        assert sum(s == b.species[i] for s, *_ in b.anchors) == a["num"]
    # An approximate, deliberately conservative centre ray to the primary animal.
    for s, _, _ in b.waypoints:
        a = next(v for v in b.anchors if v[0] == s)
        centre = a[1] - b.X, a[3] - b.Z
        assert any(not sight(a, p) for p in sorted(bypos & b.paths) if math.dist(p, centre) < 29), s
    print("reachable viewing points", len(b.waypoints))


if __name__ == "__main__":
    b.make()
    walk()
