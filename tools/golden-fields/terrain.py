from functools import lru_cache
from pathlib import Path
from zipfile import ZipFile

import region

PACKS = Path(__file__).resolve().parents[2] / "datapacks"


def footprint(name, ns):
    with ZipFile(PACKS / name) as z:
        lines = z.read(f"data/{ns}/function/build.mcfunction").decode().splitlines()
    return {tuple(map(int, line.split()[1:4])) for line in lines if line.startswith("setblock ")}


air = {"air", "cave_air", "void_air", "light"}
loose = {
    "short_grass",
    "tall_grass",
    "fern",
    "large_fern",
    "seagrass",
    "tall_seagrass",
    "kelp",
    "kelp_plant",
    "lily_pad",
    "dandelion",
    "poppy",
    "oxeye_daisy",
    "pink_tulip",
    "allium",
    "sunflower",
    "cornflower",
    "lilac",
    "rose_bush",
    "dead_bush",
    "white_tulip",
    "orange_tulip",
    "red_tulip",
    "azure_bluet",
    "blue_orchid",
    "lily_of_the_valley",
    "short_dry_grass",
    "tall_dry_grass",
    "vine",
    "glow_lichen",
    "hanging_roots",
    "torchflower",
    "peony",
    "cave_vines",
    "cave_vines_plant",
    "sugar_cane",
    "cocoa",
}


def short(b):
    return b["id"].removeprefix("minecraft:")


@lru_cache(None)
def hmap(cx, cz):
    return region.chunk(cx, cz).get("Heightmaps", {}).get("WORLD_SURFACE", [])


@lru_cache(None)
def column(x, z):
    flat = (z % 16) * 16 + x % 16
    hm = hmap(x // 16, z // 16)
    raw = ((hm[flat // 7] >> (flat % 7 * 9)) & 511) - 65 if hm else 100
    visible = None
    for y in range(raw, -65, -1):
        n = short(region.block(x, y, z))
        if n in air or n in loose:
            continue
        if visible is None:
            visible = (y, n)
        if n.endswith(("_leaves", "_log", "_wood")) or n in {"wheat", "carrots", "potatoes", "beetroots"}:
            continue
        return [*visible, y, n]
    return [raw, "air", -65, "air"]


def get(x, y, z):
    return short(region.block(x, y, z))


@lru_cache(None)
def ground(x, z):
    return next(
        (
            y
            for y in range(88, 33, -1)
            if get(x, y, z)
            in {"grass_block", "dirt", "stone", "sand", "gravel", "clay", "andesite", "granite", "diorite"}
        ),
        0,
    )
