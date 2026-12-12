"""Assemble a separate playable world. Never merge files into a live save."""

import argparse
import gzip
import hashlib
import os
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
sys.path[:0] = [str(HERE.parent / name) for name in ("golden-terraces", "shanhai-zoo")]
import nbt
import encode_nbt

PARTS = (
    "data",
    "players",
    "level.dat",
    "level.dat_old",
    "datapacks",
    "resourcepacks",
    "icon.png",
    "dimensions",
)
RESOURCE = Path("resourcepacks/resources.zip")
PACK = Path("datapacks/EastBay.zip")
WORLD_NAME = "小布湾 · 东部乐园"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.sha256(stream.read()).digest()


def files(root):
    for part in PARTS:
        src = root / part
        if not src.exists():
            raise ValueError(f"缺少 {src}")
        for path in src.rglob("*") if src.is_dir() else [src]:
            if path.is_symlink():
                raise ValueError(f"不复制符号链接 {path}")
            if path.is_file():
                yield path.relative_to(root)


def read_level(path):
    raw = gzip.decompress(path.read_bytes())
    name, tree = nbt.read(raw)
    if raw != encode_nbt.write(name, tree):
        raise ValueError("存档元数据不能无损往返")
    return name, tree


def enable(path):
    name, tree = read_level(path)
    data = tree["Data"][1]
    if data["DataVersion"][1] != 5023:
        raise ValueError("需要 Java 26.3 存档")
    enabled = data["DataPacks"][1]["Enabled"][1][1]
    enabled.append("file/EastBay.zip")
    data["LevelName"] = (8, WORLD_NAME)
    path.write_bytes(gzip.compress(encode_nbt.write(name, tree), mtime=0))
    if read_level(path) != (name, tree):
        raise ValueError("元数据回读不一致")


def check_packs(root):
    _, tree = read_level(root / "level.dat")
    data = tree["Data"][1]
    if data["LevelName"][1] != WORLD_NAME:
        raise ValueError("地图名称不符")
    enabled = data["DataPacks"][1]["Enabled"][1][1]
    if enabled.count("file/EastBay.zip") != 1:
        raise ValueError("乐园数据包未正确启用")
    for k in enabled:
        if k.startswith("file/") and not (root / "datapacks" / k[5:]).exists():
            raise ValueError(f"地图中缺少 {k}")
    for pack in (PACK, RESOURCE):
        with ZipFile(root / pack) as archive:
            if archive.testzip() is not None:
                raise ValueError(f"损坏的压缩包 {pack}")


def assemble(source, dest, overlay=None):
    if os.path.lexists(dest):
        raise FileExistsError(f"目标已存在，已保留原样 {dest}")
    entries = {key: source / key for key in files(source)}
    if overlay is not None:
        with ZipFile(source / RESOURCE) as old, ZipFile(overlay / RESOURCE) as new:
            for key in old.namelist():
                if old.read(key) != new.read(key):
                    raise ValueError(f"旧资源发生变化 {key}")
        for path in overlay.rglob("*"):
            if not path.is_file():
                continue
            key = path.relative_to(overlay)
            if key not in (PACK, RESOURCE) and not (
                key.parts[:3] == ("dimensions", "minecraft", "overworld")
                and key.parts[3] in ("region", "entities")
                and path.suffix == ".mca"
            ):
                raise ValueError(f"未知文件 {key}")
            if key in entries and key != RESOURCE:
                raise ValueError(f"与旧地图重叠，停止生成 {key}")
            entries[key] = path
    total = sum(p.stat().st_size for p in entries.values())
    if shutil.disk_usage(dest.parent).free < total + 256 * 1024**2:
        raise OSError("剩余空间不足")
    with TemporaryDirectory(dir=dest.parent, prefix=".eastbay-") as tmp:
        world = Path(tmp) / "world"
        for key, path in entries.items():
            target = world / key
            target.parent.mkdir(exist_ok=True, parents=True)
            shutil.copy2(path, target)
            if digest(target) != digest(path):
                raise OSError(f"复制校验失败 {key}")
        if overlay is not None:
            enable(world / "level.dat")
        check_packs(world)
        if os.path.lexists(dest):
            raise FileExistsError(dest)
        world.rename(dest)
    print(f"校验完成，共 {len(entries)} 个文件，{total / 1024**2:.1f} MiB")
    print(dest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path, help="生成目录。使用 --install 时传入已组装的存档")
    parser.add_argument("destination", type=Path, help="新建目录，必须不存在")
    parser.add_argument("--install", action="store_true")
    args = parser.parse_args()
    if args.install:
        assemble(args.source, args.destination)
    else:
        assemble(BASE, args.destination, args.source)
