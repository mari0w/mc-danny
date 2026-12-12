#!/bin/zsh
set -eu
cd "${0:A:h}"
src="${PWD:h:h:h}/EastBay-26.3/saves/MC-Danny-EastBay"
saves="$HOME/Library/Application Support/Nina/instances/nina/minecraft/saves"
if [[ ! -d "$saves" || ! -f "$src/level.dat" ]]; then
  print "找不到 Nina 存档目录或已生成的东部乐园。请保留原来的目录结构。"
  exit 1
fi
if [[ -e "$saves/MC-Danny-EastBay" || -L "$saves/MC-Danny-EastBay" ]]; then
  print "东部乐园已存在，未覆盖任何存档。"
  exit 1
fi
/usr/bin/python3 -B assemble.py --install "$src" "$saves/MC-Danny-EastBay"
print "安装完成。在单人游戏中打开「小布湾 · 东部乐园」，输入 /trigger ebPark 进园。"
print "原存档 mc-danny 保持原样。"

print "如需保留全部医院病床记录，请用含病床修复的 Nina 打开副本。"
