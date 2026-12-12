"""Launch the separate macOS development world using Nina’s existing local profile."""

import hashlib
import json
import os
import subprocess
import uuid
import re
import sys
from pathlib import Path

root = Path.home() / "Library/Application Support/Nina"
runtime = root / "runtime"
version = "26.3"
loader = "0.20.1"
mc = json.loads((runtime / "versions" / version / (version + ".json")).read_text())
fabric = json.loads((runtime / "metadata" / f"fabric-{version}-{loader}.json").read_text())
target = Path(__file__).resolve().parents[3] / "EastBay-26.3"
world = target / "saves/MC-Danny-EastBay"
player = (root / "player-name.txt").read_text().strip()
if not player or not (world / "level.dat").is_file():
    raise SystemExit("找不到本地玩家名或东部乐园存档。请检查目录。")
native = target / "natives"


def allowed(entry):
    rules = entry.get("rules")
    if rules is None:
        return True
    result = False
    for rule in rules:
        os_rule = rule.get("os", {})
        if rule.get("features"):
            continue
        if "name" in os_rule and os_rule["name"] != "osx":
            continue
        if "arch" in os_rule and os_rule["arch"] not in {"aarch64", "arm64"}:
            continue
        result = rule["action"] == "allow"
    return result


libraries = []
for entry in fabric["libraries"]:
    m, a, v = entry["name"].split(":")
    libraries.append(runtime / "libraries" / m.replace(".", "/") / a / v / f"{a}-{v}.jar")
for entry in mc["libraries"]:
    if allowed(entry):
        libraries.append(runtime / "libraries" / entry["downloads"]["artifact"]["path"])
libraries.append(runtime / "versions" / version / (version + ".jar"))
for path in [
    *libraries,
    target / "mods/Nina.jar",
    target / "mods/Fabric-API.jar",
    world / "datapacks/EastBay.zip",
    world / "resourcepacks/resources.zip",
]:
    if not path.is_file():
        raise SystemExit(f"缺少游戏文件 {path}")
token = bytearray(hashlib.md5(("OfflinePlayer:" + player).encode()).digest())
token[6] = token[6] & 0x0F | 0x30
token[8] = token[8] & 0x3F | 0x80
values = {
    "natives_directory": str(native),
    "classpath": os.pathsep.join(map(str, libraries)),
    "launcher_name": "Nina",
    "launcher_version": "0.10.38",
    "auth_player_name": player,
    "version_name": version,
    "game_directory": str(target),
    "assets_root": str(runtime / "assets"),
    "assets_index_name": mc["assetIndex"]["id"],
    "auth_uuid": token.hex(),
    "auth_access_token": "0",
    "clientid": "",
    "auth_xuid": "",
    "version_type": "release",
}


def args(spec, kind):
    out = []
    for entry in spec["arguments"][kind]:
        if isinstance(entry, str):
            out.append(entry)
        elif allowed(entry):
            value = entry["value"]
            out.extend([value] if isinstance(value, str) else value)
    return [re.sub(r"\$\{([^}]+)\}", lambda m: values[m[1]], x) for x in out]


java = "/opt/homebrew/opt/openjdk@25/bin/java"
if not Path(java).is_file():
    java = str(
        Path(subprocess.check_output(["/usr/libexec/java_home", "-v", "25"], text=True).strip()) / "bin/java"
    )
command = [
    java,
    "-Xmx4096m",
    *args(mc, "jvm"),
    *args(fabric, "jvm"),
    fabric["mainClass"],
    *args(mc, "game"),
    *args(fabric, "game"),
    "--quickPlaySingleplayer",
    world.name,
]
if any("${" in arg for arg in command):
    raise SystemExit("游戏参数不完整。请检查本机 26.3 运行环境。")
if "--check" in sys.argv:
    if not (world / "players/data" / (str(uuid.UUID(bytes=bytes(token))) + ".dat")).is_file():
        raise SystemExit("当前玩家名与恢复档的角色不匹配。")
    subprocess.run([java, "-version"], check=True)
    print("本地游戏文件和玩家档案已核对。")
    sys.exit(0)
native.mkdir(exist_ok=True)
os.chdir(target)
os.execv(java, command)
