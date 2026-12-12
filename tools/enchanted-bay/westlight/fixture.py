import gzip
import shutil
from pathlib import Path

from assemble import encode_nbt, read_level

from .terrain import HERE, REGION, build, rows


def prepare(source, folder):
    world = folder / "testgame"
    name, tree = read_level(source / "level.dat")
    data = tree["Data"][1]
    if data["DataVersion"][1] != 5023:
        raise ValueError("Expected Minecraft Java 26.3")
    data["DataPacks"][1]["Enabled"][1][1][:] = [
        "vanilla",
        "fabric-convention-tags-v2",
        "nina_mc_mod",
        "file/EastBay.zip",
        "file/Westlight.zip",
    ]
    build(source, world)
    (world / "level.dat").write_bytes(gzip.compress(encode_nbt.write(name, tree), mtime=0))
    for file in ("datapacks/EastBay.zip", "datapacks/Westlight.zip", "data/minecraft/world_gen_settings.dat"):
        (world / file).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / file, world / file)
    paths = [
        Path("data/minecraft") / (k + ".dat") for k in ("game_rules", "world_clocks", "weather", "scoreboard")
    ]
    paths.append(Path("data/eastbay/command_storage.dat"))
    for rx in range(7, 10):
        for rz in range(8, 11):
            for kind in ("region", "entities", "poi"):
                paths.append(REGION.parent / kind / f"r.{rx}.{rz}.mca")
    for path in paths:
        if not (world / path).exists() and (source / path).is_file():
            (world / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / path, world / path)
    shutil.copyfile(HERE / "cast.txt", folder / "cast.txt")
    for group in ("blocks", "indoor"):
        text = "".join(f"{x} {y} {z} {new.split('[')[0]}\n" for x, y, z, _, new in rows(group))
        (folder / (group + ".txt")).write_text(text, encoding="utf-8")
