# 成都理工大学 · 成都校区 3D 漫游

从西门沿成功大道经过校庆群雕，绕到砚湖看水上图书馆，再去珙桐花园餐厅和香樟操场。这个非官方项目提供可编辑的 Blender 模型、建模与渲染源码、两款离线网页游戏和 UE5 原型。

![西门校庆夜景，Blender 模型渲染](gallery/west-gate.jpg)

**[下载完整源码和模型](https://github.com/huhuhao96-wq/cdut-campus/archive/refs/heads/main.zip)** · [看 12 张渲染图](gallery/README.md) · [6 条漫游视频](https://github.com/huhuhao96-wq/cdut-campus/tree/codex/renders) · [下载视频合集](https://github.com/huhuhao96-wq/cdut-campus/archive/refs/heads/codex/renders.zip) · [署名与许可](NOTICE.md)

## 从哪里开始

| 想做什么 | 打开哪个文件 |
| --- | --- |
| 直接玩《成理巡逻队》 | 解压后双击 [game/index.html](game/index.html)，用支持 WebGL 的浏览器打开。90 秒内拦停 5 位骑手，也可选不限时漫游。[按键说明与初版](game/README.md) |
| 在 Blender 里逛校园 | 用 Blender 4.5 打开 [CDUT-Yanhu-Gongtong.blend](blender/CDUT-Yanhu-Gongtong.blend)，从右上角切换日景、夜航或竖屏近景。按小键盘 0 切换相机，空格播放。 |
| 做自己的镜头 | 打开 [相机轨迹](src/flight.py) 或 [竖屏运镜](src/detail_track.py)，参照[构建与渲染说明](src/README.md)重新生成动画。 |
| 在 UE5 中开发 | [砚湖场景与巡逻原型](ue5/README.md) 包含两个 UE 5.6 工程、关卡生成脚本、校园和电动车 GLB。 |
| 只看模型 | [砚湖环线 GLB](ue5/SourceArt/CDUT-Yanhu.glb) 可直接导入 Blender，范围覆盖西区部分地标。 |

## 沿着镜头找地标

单独播放或下载 [日景漫游](https://raw.githubusercontent.com/huhuhao96-wq/cdut-campus/refs/heads/codex/renders/01-CDUT-Day.mp4)、[夜航漫游](https://raw.githubusercontent.com/huhuhao96-wq/cdut-campus/refs/heads/codex/renders/02-CDUT-Night.mp4) 或 [水图与珙桐竖屏近景](https://raw.githubusercontent.com/huhuhao96-wq/cdut-campus/refs/heads/codex/renders/03-Yanhu-Gongtong.mp4)。视频无配乐，单独存放在 [视频分支](https://github.com/huhuhao96-wq/cdut-campus/tree/codex/renders)，主分支的 ZIP 只包含项目和图片。

| 砚湖 · 水上图书馆 | 珙桐花园餐厅 |
| --- | --- |
| ![水图的退台、柱廊和湖面倒影](gallery/library-night.jpg) | ![红砖店面和咖啡外摆区](gallery/patio-night.jpg) |
| 成功大道 · 校庆群雕 | 香樟操场 · CDUT 1956 |
| ![校庆倒计时花坛和金属群雕](gallery/sculpture.jpg) | ![看台的拼字座椅](gallery/stadium.jpg) |

最新版横屏漫游以 30 fps 播放，共 1,237 帧。把时间轴定位到第 224 帧看群雕，400 帧看水图，680 帧看餐厅入口，760 帧看庭院，968 帧看东区图书馆，1,097 帧看看台拼字。竖屏近景另有三个镜头，从第 1、181 和 301 帧开始。

三个场景共用建筑网格，修改建筑会同步影响其他场景。历史版本保留在 [blender](blender/) 目录，依次为月夜飞行、东西区漫游和校庆群雕版。四份工程都带有内嵌贴图，公开版移除了原配乐。

## 重建与渲染

在仓库根目录使用 Python 3.12 和独立虚拟环境。以下命令生成渲染所需的数据并输出日景预览。

```shell
python -m pip install -r requirements.txt
python src/build.py --verify
python src/render.py test 480 2.21 13.35 22.65 36.53 --day
```

要生成三场景的 Blender 工程，改用 `python src/build.py --blender blender --verify`。成片通过独立的 OpenGL 渲染器输出，水面反射、夜间灯光和运动效果与 Blender 内置渲染器有差异。[完整教程](src/README.md) 说明了显卡要求、输出路径和如何修改招牌。

## 还原范围与贡献

项目以米为单位，依据公开地图、全景与实拍照片近似还原。199 组地图图斑中包含楼体分翼和建筑组团。楼高、背立面、商户分布和地形存在估算，画面也包含 70 周年校庆布置。请勿据此做实地测量。网页游戏和 UE5 原型聚焦局部路线，UE5 尚未实机编译。

欢迎在 Issues 里写下地标、观察方向和对应帧号，也可以直接提交改进模型或代码的 PR。请只提交有权公开的材料，照片中的人脸、车牌和个人信息请先遮挡。

## 许可

原创代码采用 [MIT](LICENSE)，原创模型和渲染作品采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。地图数据来自 [OpenFreeMap](https://openfreemap.org/) / OpenMapTiles / [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，衍生数据库按 ODbL 1.0 提供。第三方标识与依赖的说明见 [NOTICE](NOTICE.md)。
