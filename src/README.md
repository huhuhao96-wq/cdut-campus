# 成都校区建模和渲染

这里是水上图书馆与珙桐花园餐厅版的生成代码。以下命令均从仓库根目录运行。只想查看或编辑成品时，直接打开 [Blender 工程](../blender/CDUT-Yanhu-Gongtong.blend) 即可。

## 一、准备环境

在 64 位 Windows、Python 3.12、Blender 4.5 和 RTX 3060 笔记本显卡上测试。建议新建虚拟环境。PowerShell 示例

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

- 场景生成使用 NumPy、Pillow、SciPy、Shapely 和 mapbox-earcut。
- 独立渲染器使用 ModernGL 和 glcontext。驱动需支持 OpenGL 3.3 及以上，最大纹理边长至少 12288。它需要可用的图形上下文。
- 生成 MP4 时需要能从命令行运行带 libx264 的 FFmpeg。输出无音轨。
- 只有重建可编辑工程时才需要 Blender。使用 Blender 自带的 Python 运行构建脚本，无需向其安装仓库中的依赖。

## 二、构建模型

选择以下一种方式。两种方式都会生成渲染所需的几何数据、纹理和相机轨迹。所有输出都保存在 `src/build/`，重跑会覆盖同名输出，请先备份手工编辑的版本。

**仅生成渲染输入**

```powershell
python src/build.py --verify
```

**同时生成三场景工程**

```powershell
python src/build.py --blender blender --verify
```

若 Blender 未加入 PATH，把第二个 `blender` 替换成带引号的可执行文件完整路径。最终工程为 `src/build/CDUT-Yanhu-Gongtong.blend`，中间文件 `base.blend` 只有一个场景。动画按每秒 30 帧播放，夜航和日景各 1237 帧，竖屏近景 450 帧。

`--verify` 会检查主镜头轨迹与静态几何的相交情况。启用 Blender 时，还会重新打开工程，抽检横屏运镜，验证竖屏相机各帧和内嵌贴图。测试使用原版场景的集合、网格和相机数量作为基准，增删模型时请同步更新断言。

## 三、出图和视频

先生成四个时间点的缩略图，确认日夜两套光照。

```powershell
python src/render.py test 480 2.21 13.35 22.65 36.53
python src/render.py test 480 2.21 13.35 22.65 36.53 --day
```

输出为 `night-check.jpg` 和 `day-check.jpg`。也可以单独渲染某个时间或固定机位。

```powershell
python src/render.py still 1920 7.43 13.3 22.63 36.53 --day
python src/look.py water 1280 2 --day
python src/look.py garden 1170 7 --day
python src/look.py cafe 1170 8 --day
python src/look.py still 2560 2 7 8
```

完整视频命令如下。横屏参数依次为宽度、每帧采样次数、总帧数。调试时可以改成 `video 640 2 30`，先查看一秒成片。

```powershell
python src/render.py video 1920 7 1237 --day
python src/render.py video 1920 8 1237
python src/detailfilm.py water 1440
```

生成 `day.mp4`、`night.mp4` 和 `portrait.mp4`。第三条命令使用三段竖屏运镜。改成 `python src/detailfilm.py water 240` 可生成九宫格预览。独立渲染器读取构建时保存的 `stage.npz`。在 Blender 中手动修改完成的工程后，这些修改不会自动写回该文件。Blender 内置渲染器与独立渲染器的水面反射、灯光、窗户和动态效果有差异。

## 四、从哪里开始改

| 内容 | 文件 |
| --- | --- |
| 道路、树阵、建筑和地图投影 | `campus.py`、`grove.py`、`building.py`、`base.py` |
| 西门、群雕花坛、水图、珙桐与操场 | `gate.py`、`plaza.py`、`waterside.py`、`courtyard.py`、`stands.py` |
| 电动车、东区建筑 | `detailed_scooter.py`、`east.py` |
| 运镜与定点机位 | `flight.py`、`detail_track.py`、`cameras.json` |
| 独立渲染器、顶点、夜间和白天着色 | `render.py`、`stage.vert`、`stage.frag`、`day.frag` |
| 组装 Blender 工程 | `blend.py`、`bundle.py`、`editions.py` |

窗户与树叶由代码绘制。招牌和跑道使用预绘制的 `title.png` 与 `track.png`，无需安装特定字体。若要换字，可修改 `paint.py`，指定你有权使用的中西文字体重新生成纹理。

```powershell
python src/paint.py --chinese "your-cjk-font.otf" --latin "your-latin-font.ttf"
python src/build.py --custom
```

此时构建脚本从 `src/custom/` 取用纹理。仓库未附字体文件，也未附用于核对外观的实拍图片和参考视频。招牌中的学校及商户名称用于识别场景。

## 地图数据及精度

地图数据来自 [OpenFreeMap](https://openfreemap.org/) / [OpenMapTiles](https://openmaptiles.org/) / [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。`areas.json`、`west.json` 和据此生成的建筑轮廓数据库采用 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。请保留来源与许可信息。

`areas.json` 保存筛选、去重、换算后的地图要素，代码按数组索引引用，直接重排会改变楼栋对应关系。`west.json` 保留西区湖岸和图书馆所用的局部轮廓。两者由缩放级别 14 的矢量瓦片按北纬 30.676 度附近的比例转为局部米制坐标。西区数据在生成时旋转，`areas.json` 已经旋转。坐标系与 Blender 相比 Y 方向相反。

当前选择了 199 组带编号的建筑图斑。建筑估高、商户布局、部分背立面及校外天际线均有推测成分，不能据此测量真实校园。详见 [建模说明及参考来源](guide.txt)。

