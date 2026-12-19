# 砚湖环线 · Unreal Engine 5.6

本目录提供两个开发原型，范围为砚湖、水上图书馆、西六教等西区地标。建筑尺寸和环线路线依据地图与全景估算。浏览器试玩请打开 [砚湖环线网页版](../game/index.html)。

| 用途 | 入口 | 需要的工具 |
| --- | --- | --- |
| 直接查看校园静态模型 | [CDUT-Yanhu.glb](SourceArt/CDUT-Yanhu.glb) | 支持 glTF 2.0 的查看器或 Blender |
| 在编辑器内查看校园与机位 | [CDUTScene](CDUTScene/CDUTScene.uproject) | UE 5.6 |
| 开发限时巡逻玩法 | [CDUTPatrol](CDUTPatrol/CDUTPatrol.uproject) | UE 5.6 和配套 C++ 编译工具链 |

仓库没有预编译程序，也没有生成好的 `.umap` 或 `.uasset`。当前只做过源文件和 GLB 检查，还未在 UE 里实机编译、导入或打包。

## 生成关卡

1. 保持 `SourceArt`、`CDUTScene`、`CDUTPatrol` 和 `BuildYanhu.py` 在同一目录中。选择一个工程即可，两个工程各自保存导入的资源。
2. 仅开发 C++ 版时，先安装 UE 5.6 对应的编译工具链。在 Windows 上可使用 Visual Studio 2022 的「使用 C++ 的游戏开发」工作负载和对应 SDK。右击 `CDUTPatrol.uproject` 生成 Visual Studio 项目文件，选择 Development Editor / Win64 编译 CDUTPatrolEditor。
3. 打开所选的 `.uproject`，首次进入空白关卡。启用 Python Editor Script Plugin、Editor Scripting Utilities 和 glTF Interchange 导入支持。保存当前工作后，在编辑器菜单中执行「Execute Python Script」，选取 [BuildYanhu.py](BuildYanhu.py)。
4. 脚本导入校园、六辆车与骑手，按湖面边界校准坐标和米制比例，添加光照及四台相机，保存为 `/Game/Yanhu/WestCampus`。以后直接在内容浏览器中打开 WestCampus。脚本检测到已有同名关卡时会停止，避免覆盖。
5. 在世界大纲的 `Yanhu/Cameras` 中右击 Lake、Library、West6 或 Overview，选择 Pilot 查看地标。如果湖面边界校验失败，可在空白关卡中用「Import Into Level」导入校园 GLB，保留原有节点和共同原点。手工导入只用于查看模型，巡逻玩法还需脚本创建的车辆与相机标签。

## 巡逻玩法

在 CDUTPatrol 的 WestCampus 关卡中点击 Play，聚焦游戏视口，按 W 出发。A、D 左右移动，S 刹车，左 Shift 配合 W 冲刺。距离不超过 8 米且横向偏移不超过 2 米时按空格，在 90 秒内拦停 5 人。按 V 循环查看地标并暂停计时，按 R 重开。CDUTScene 仅供看景。

C++ 原型使用英文 HUD，车辆沿预设路线前进，锥桶按路线里程触发减速。没有自由驾驶碰撞和骨骼动画。网页的中文菜单、合成音效和触屏操控仅在网页版提供。

## 数据与坐标

- `SourceArt/CDUT-Yanhu.glb` 含 50 个校园网格、401,015 个三角面，单位为米。Bike0 为巡逻车，Bike1 至 Bike5 为五名学生骑手，各自与车辆合并为单个网格。
- [route.csv](SourceArt/route.csv) 按米采样，列依次为里程、东向、高度和南向。环线长约 1,047 米，末端与起点相连。[cones.json](SourceArt/cones.json) 记录锥桶里程和横向偏移，向右为正。
- [west.json](SourceArt/west.json) 含地图轮廓、估高及路线控制点。编辑器关卡使用 X 东、Y 南、Z 上，单位为厘米。修改路线或路障数据时记得同步 [Route.inl](CDUTPatrol/Source/CDUTPatrol/Route.inl) 并重新编译。

## 来源与许可

视觉参考为 [720 云校园全景](https://www.720yun.com/t/69722wOdata?scene_id=202989) 和 [校方平面图](https://www.cdut.edu.cn/files/mapcl.pdf)。地图数据来自 [OpenFreeMap](https://openfreemap.org/) / OpenMapTiles / © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。地图衍生数据库包括 west.json、路线和对应采样数据，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。

Unreal Engine 需自行安装，仓库未附带引擎。相关参考见 [编辑器 Python 脚本](https://dev.epicgames.com/documentation/en-us/unreal-engine/scripting-the-unreal-editor-using-python) 和 [Interchange 导入选项](https://dev.epicgames.com/documentation/unreal-engine/interchange-import-reference-in-unreal-engine)。
