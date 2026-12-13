# 小布湾田园施工包

这里保存 Minecraft Java 26.3 的五个施工包生成器。可执行的函数和加载入口随存档放在 [datapacks](../../datapacks) 中。后续变更遵循[存档变更交付](../../city-planning/README.md#存档变更交付)和[施工必查项](../../city-planning/README.md#施工必查项)。

| 生成器 | 正式包 | 对应的施工前现场 |
| --- | --- | --- |
| `frostbite_cottage` | Frostbite-Cottage.zip | 西湾花田和麦田瀑布已完成 |
| `moss_quay` | Moss-Quay.zip | 西湾花田和麦田瀑布已完成 |
| `moss_garden` | Moss-Garden.zip | 苔湾水屋已完成 |
| `garden_trees` | Garden-Twin-Trees.zip | 水屋和后花园已完成，保留原树的位置 |
| `golden_walk` | Golden-Windmill-Walk.zip | 已有泳池、村路及金穗磨坊，步道尚未铺设 |

这些包按各自交付时的地形校验现场。两座小屋依赖已有的 `west_bay_flowers` 和 `wheatfield_falls` 完成记录。旧存档缺少前置工程时，复制这五个包不能补齐前置工程。不要伪造完成记录或直接调用内部施工函数。

## 重建与核对

在本目录用 Python 3.10 或更高版本运行。每个项目使用其施工前的主世界区块备份。保留备份在仓库外。生成器只读取指定目录内的区块文件以及仓库中的参考包，不接触玩家记录或运行中的世界。

```sh
python3 -B build.py golden_walk /path/to/before/dimensions/minecraft/overworld/region
python3 -B build.py golden_walk /path/to/before/dimensions/minecraft/overworld/region --output /path/to/new-output
```

第一条命令在内存中重建并逐文件比较正式包内容。第二条命令在比对通过后另存 ZIP，目标同名文件已存在时停止。压缩时间不参与比较。每次调用只核对一个项目，后花园和双树会读取此前施工包的占地范围。完成后的区块不能用来复现施工前的地形。

交付前在运行中的副本验证加载、重复重载和通行。磨坊步道从小区西门外经泳池前场、草坡到磨坊门内，再从村路经木桥走回花园。两个方向都要按正常步行检查净空、临空护栏、路牌朝向和树根支撑。
