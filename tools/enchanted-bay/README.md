# 小布湾东部乐园 · 开发快照

适配 mc-danny 的 Java 版 26.3 存档结构。测试环境使用 Nina 0.10.38。此分支只提交生成器和规划输入。建筑按每格约一米布置，地标位置和高度为近似值。室内布景和乘坐路线采用原创设计。

## 本地构建

在仓库根目录运行，使用尚不存在的输出目录。生成器会读取本仓库的 golden-terraces 和 shanhai-zoo 工具。

```sh
python -m pip install numpy scipy Pillow
python tools/enchanted-bay/build.py ../EastBay-build
```

生成器先检查步行可达性、乘坐净空和换场入口，再输出区块、实体、数据包和资源包。检查失败会停止生成。重复构建请指定新的输出目录。

## 在副本里加载

1. 关闭游戏，复制一份与本分支相同的完整地图存档。
2. 检查副本中是否已有与输出目录同名的区域和实体文件。若存在，请保留这些文件，另用干净的基准副本。整文件替换会丢失本地建造内容。
3. 把生成目录中的 dimensions、datapacks 和 resourcepacks 三个目录合入副本根目录。生成的 resources.zip 已保留基准资源包中的原有资源。多人游玩时，每个客户端都需要启用该资源包。
4. 打开副本。在主世界使用 `/trigger ebPark` 进园。管理员也可用 `/function eastbay:enter`。金砖乘坐，潜行提前下车，绿宝石砖切换室内外，紫水晶砖启动演出。主城返程用 `/trigger ebPark set 2`。

## 修改入口

- `park-plan.json` 保存参考点、道路和出处。实际建造坐标以代码为准。
- `park.py`、`streets.py` 控制地形、钟楼、街道、城堡和候乘入口。
- `attractions.py`、`rides.py`、`shows.py` 控制 12 条室外路线、6 条室内路线、上下车、换场及演出。
- `props.py` 创建模型。`world.py` 写入地图和资源包。`verify.py` 执行几何检查。

已在单人存档副本中验证进场、上楼、木马中途下车、光轮返站和地下船程往返。多人同乘、全部项目的实机全程与低配性能仍待测试。
