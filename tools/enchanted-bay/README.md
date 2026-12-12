# 小布湾 · 东部乐园

这是 mc-danny 的独立开发存档。以主线 3eba1db 和乐园分支 8fadef7 为基础。游戏版本为 Java 26.3，使用 JDK 25、Fabric Loader 0.20.1、Fabric API 0.168.0 和 Nina 0.10.38 的本地修复版。

## 本机游玩

在原项目目录中双击 Play-EastBay.command。它从本机 Nina 读取玩家名和运行环境，打开项目 run/EastBay-26.3 中的「小布湾 · 东部乐园」。游玩进度只写入这份副本。请保留这个目录。普通 Nina 启动器看不到此目录中的存档。

| 操作 | 方法 |
| --- | --- |
| 进入乐园 | 在主世界输入 `/trigger ebPark` |
| 查找向导和演出 | `/trigger ebGuide` |
| 乘坐与提前下车 | 站到金砖上等 1.5 秒。潜行返回站台 |
| 切换室内外 | 站到绿宝石砖上 |
| 演出和巡游 | 站到紫晶台上。花车起点在 6610、80、4557 |
| 手动转动视角 | `/trigger ebPark set 3`，恢复跟随用 `/trigger ebPark set 4` |
| 返回小布湾 | `/trigger ebPark set 2`，固定返回主城斑马线 |
| 集章和迷宫 | 靠近八位向导自动集章。迷宫中收齐三颗星后走到东北角 |

乐园场地为 1280 × 1152 格，城堡中心为 6880、80、4352。城堡从地面到塔尖共 60 格。地表游玩点和地下入口见 EastBay-Guide.html。图中一像素为一格。导览图为地表数据绘图，不含模型和地下层。

Install-EastBay.command 仅供需要将副本迁往常规 Nina 目录时使用。先退出游戏，再运行。它只复制存档，并拒绝覆盖同名目录。不会更新启动器中的模组。原版 Nina 0.10.38 曾在读取此旧档时跳过医院的病床位置，迁移前请先确认目标 Nina 已包含启动时注册 hospital_beds 的修复。建议使用上面的独立入口游玩。

## 生成存档

仓库中只提交源代码、规划输入和检查工具。在 mc-danny 根目录运行以下命令。使用全新的输出路径。

```sh
python3 -m pip install numpy scipy Pillow
python3 -B tools/enchanted-bay/build.py ../EastBay-build ../EastBay-Guide.html
mkdir -p ../EastBay-26.3/saves
python3 -B tools/enchanted-bay/assemble.py ../EastBay-build ../EastBay-26.3/saves/MC-Danny-EastBay
```

第二个命令生成新增区块、实体、资源包和数据包。最后一个命令需要已存在的父目录。它合并原有运行文件，校验哈希，并在新副本中启用乐园数据包。遇到同名区域文件或实体文件时停止。开发入口还要求 EastBay-26.3/mods 内有与本地修复版匹配的 Nina.jar 和 Fabric-API.jar，直接复用本机 Nina 的 26.3 资源。请勿把用户的玩家档案或模组二进制提交到地图仓库。

## 验收

在 JDK 25 环境下，给出已组装且未启动的世界目录及 26.3 服务端捆绑包路径。脚本仅在临时副本中运行。下列命令中的最后一个参数核对 3eba1db 基准中的 14 条病床记录。其他地图请省略。

```sh
python3 -B tools/enchanted-bay/test/run.py ../EastBay-26.3/saves/MC-Danny-EastBay /path/to/minecraft-server.jar --check-beds
```

- verify.py 检查地面和地下的步行连通性、站台、两名乘客的路径净空和换场落点。
- test/Models.java 用 Minecraft 26.3 客户端的 CuboidModel.fromStream 解析模型。
- test/Check.java 在加载 Fabric 和 Nina 的 GameTestServer 中创建两位生存模式模拟玩家。测试使用真实的碰撞、实体、指令、记分板和游戏刻。会直接定位到各段的测试起点，固定测试区块。它没有启动图形界面，也没有模拟真实网络延迟。
- 已覆盖主入口、城堡、生肖画廊、两侧商铺楼梯、吊桥双向、登船往返、5 间洗手间门扇、12 个换场点、8 位向导、迷宫收集、花车开始和离场清理、8 处演出启停、往返指令及 18 个项目的双人乘坐。完整花车路线检查了沿途地面及净空。
- 仍需人工验收角色视角、灯光、模型接缝、所有房间内的实际使用、全程花车观感、跳跃防坠、真实联机及帧率。没有现场测绘资料的室内、演出、轨道和人物为原创近似设计。

[施工图与设计容量](DESIGN.md) · [参考资料](REFERENCES.md) · [锚点与规划](park-plan.json)

## 西迁版 · 花朝灯会

[西侧施工图](westlight/DESIGN.md)使用城堡中心 4192、80、5039 的坐标。需要已西迁的 Java 26.3 乐园副本及其中的 EastBay.zip。上文的东部生成命令使用另一套坐标。以下命令只对离线副本运行，保留原存档。

从 mc-danny 根目录运行。将 `base` 指向西迁版副本，`tools` 指向 [Nina 乐园工具](https://github.com/mari0w/nina-mc-mod/tree/3cc6b2ee1e4afd43069b38b420caaa4a18a6feba/tools/west-park)。用 JDK 25 和已安装 requirements.txt 依赖的 Python 环境，另备 GeneralUser-GS.sf2 音色库。

```sh
base=../WestPark-copy
tools=../nina-mc-mod/tools/west-park
plan=tools/enchanted-bay/westlight
out=$(mktemp -d)
cp /path/to/GeneralUser-GS.sf2 "$out/"
python3 -B "$tools/score.py" "$out"
python3 -B "$tools/park.py" "$base/datapacks/EastBay.zip" "$plan/blocks.json" "$out/Westlight.zip"
python3 -B "$tools/resources.py" "$out/music" "$out/Westlight-Art.zip" "$base/resourcepacks/resources.zip" "$out/resources.zip"
python3 -B "$tools/check.py" "$out/resources.zip" "$out/Westlight.zip"
python3 -B "$plan/terrain.py" "$base" "$out/overlay"
```

`blocks.json` 和 `indoor.json` 每行记录 X、Y、Z、旧材质和目标材质。地面 2,547 格，室内 2,542 格。离线工具在新目录输出 4 个区域文件，保留其余区块记录。遇到旧材质不符或方块实体会停止，已经修复的位置跳过。输出只适用于生成它的同一份副本。

在专用测试副本中把 Westlight.zip 放进 datapacks，把合并后的 resources.zip 放进 resourcepacks。运行以下命令时，验证器会在临时目录回放地形、启用两个数据包并检查模型。它使用两名模拟玩家测试签名收集、分区音乐、游乐设施、巡游和步行路线。原有东部验收入口不加 `--westlight`。

```sh
python3 -B tools/enchanted-bay/test/run.py "$base" /path/to/minecraft-server.jar --mods /path/to/mods --westlight
```
