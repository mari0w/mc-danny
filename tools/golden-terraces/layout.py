"""Read the unbuilt site from Git. Fit five terraces to its existing paths and terrain."""

import numpy as np
import st
from scipy.interpolate import splprep, splev
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt, label, binary_opening


def survey():
    skip = set(
        "air cave_air barrier light structure_void short_grass tall_grass short_dry_grass tall_dry_grass bush fern vine".split()
    )
    heights = np.full((120, 160), 127)
    surface = np.full((120, 160), "air", dtype="U64")
    for i in range(130):
        for j in range(120):
            for y in range(127, 31, -1):
                m = st.block(i + 4990, y, j + 4794)
                if m not in skip:
                    heights[j, i], surface[j, i] = y, m
                    break
    return heights, surface


# local coordinates relative to the same X/Z origin as the survey
def smooth(pts, closed=False):
    pts = list(pts)
    if closed:
        pts.append(pts[0])
    a = np.asarray(pts)
    t = splprep(a.T, s=0, per=closed, k=min(3, len(pts) - 1))[0]
    return np.array(splev(np.linspace(0, 1, len(pts) * 15), t)).T


# Shared boundaries between the large contour strips, north to south.
edges = [
    [
        (63, 23),
        (53, 23),
        (44, 22),
        (33, 22),
        (24, 26),
        (18, 31),
        (14, 36),
        (14, 40),
        (13, 47),
        (17, 53),
        (17, 61),
        (22, 68),
        (23, 75),
        (23, 83),
        (26, 89),
    ],
    [
        (78, 19),
        (76, 22),
        (70, 27),
        (56, 29),
        (46, 27),
        (38, 28),
        (32, 34),
        (31, 44),
        (33, 52),
        (41, 60),
        (46, 65),
        (42, 71),
        (35, 78),
        (32, 86),
        (34, 93),
    ],
    [
        (89, 11),
        (86, 21),
        (79, 28),
        (70, 32),
        (56, 35),
        (47, 34),
        (42, 39),
        (44, 48),
        (52, 55),
        (57, 61),
        (54, 71),
        (51, 79),
        (45, 87),
        (47, 95),
    ],
    [
        (98, 8),
        (96, 18),
        (90, 27),
        (80, 34),
        (72, 39),
        (63, 42),
        (56, 46),
        (58, 52),
        (65, 60),
        (64, 70),
        (58, 83),
        (59, 91),
        (62, 97),
    ],
    [
        (108, 10),
        (106, 21),
        (102, 32),
        (90, 36),
        (82, 37),
        (75, 43),
        (70, 51),
        (74, 59),
        (76, 66),
        (73, 76),
        (72, 84),
        (78, 92),
        (80, 100),
    ],
    [
        (113, 14),
        (113, 23),
        (110, 33),
        (105, 39),
        (93, 39),
        (88, 45),
        (84, 51),
        (84, 58),
        (89, 66),
        (95, 70),
        (97, 79),
        (99, 91),
        (96, 98),
        (91, 101),
    ],
]
# Trim near existing homesteads and trees.
direct = [
    (100, 80),
    (88, 81),
    (77, 78),
    (66, 70),
    (58, 60),
    (44, 51),
    (42, 43),
    (47, 35),
    (46, 29),
    (43, 22),
    (42, 15),
]
back = [
    (43, 22),
    (55, 21),
    (66, 21),
    (73, 24),
    (79, 18),
    (87, 10),
    (99, 6),
    (109, 8),
    (115, 15),
    (115, 28),
    (113, 36),
    (108, 38),
    (103, 39),
    (102, 42),
    (102, 45),
    (101, 48),
]
south = [
    (88, 81),
    (87, 91),
    (81, 100),
    (65, 98),
    (48, 96),
    (35, 94),
    (26, 90),
    (22, 81),
    (20, 69),
    (17, 60),
    (14, 51),
    (12, 45),
    (13, 37),
    (19, 29),
    (29, 23),
    (43, 22),
]
old = [(80, 41), (80, 48), (100, 48), (100, 80)]
paths = [smooth(k) for k in [direct, back, south]]
W, D = 160, 120


def mask(points, stroke=0):
    S = 5
    im = Image.new("L", (W * S, D * S))
    dr = ImageDraw.Draw(im)
    p = [((x + 10.5) * S, (y + 6.5) * S) for x, y in points]
    if stroke:
        dr.line(p, fill=1, width=int(round(stroke * S)), joint="curve")
    else:
        dr.polygon(p, fill=1)
    return np.array(im, dtype=bool)[2::5, 2::5]


rows = [smooth(e) for e in edges]
C = np.zeros((D, W), np.uint8)
for i in range(5):
    poly = np.vstack([rows[i], rows[i + 1][::-1]])
    area = mask(poly)
    C[area] = i + 1
zz, xx = np.indices((D, W))
xx -= 10
zz -= 6
ground, block = survey()
roads = block == "dirt_path"
house = np.isin(block, ["oak_planks", "oak_stairs", "cobblestone", "oak_log", "oak_fence"])
protected = (
    roads
    | house
    | np.char.endswith(block.astype(str), "leaves")
    | (block == "water")
    | (ground < 62)
    | (ground >= 95)
)
hill = np.isin(
    block,
    [
        "stone",
        "grass_block",
        "fern",
        "dandelion",
        "poppy",
        "cornflower",
        "oxeye_daisy",
        "azure_bluet",
        "allium",
        "coarse_dirt",
        "dirt",
    ],
)
pad = (xx - 87) ** 2 / 104 + (zz - 81) ** 2 / 59 <= 1
C[
    ~hill
    | pad
    | (distance_transform_edt(~protected) < 2.1)
    | (distance_transform_edt(~(roads | house)) < 3.1)
] = 0
for j, line in enumerate(paths):
    C[mask(line, [3.6, 3.1, 3.1][j])] = 0
for i, line in enumerate(rows[1:-1]):
    C[mask(line, 1.5)] = 0
# Keep a wide natural buffer along the ravine, retain one isolated hollow as a tiny wet meadow.
C[(distance_transform_edt(~((ground < 62) | (ground >= 95))) < 4)] = 0
for k in range(1, 6):
    sub, n = label(binary_opening(C == k, iterations=1))
    sizes = np.bincount(sub.ravel())
    C[(C == k) & ((sub == 0) | (sizes[sub] < 40))] = 0
