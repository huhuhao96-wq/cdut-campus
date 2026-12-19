# 成理巡逻队

下载仓库并解压，双击 [index.html](index.html)，用支持 WebGL 的浏览器打开。只下载这一个 HTML 文件也能离线游玩。GitHub 的文件预览页只显示源码。

- **[砚湖环线](index.html)** 沿砚湖、水上图书馆和西六教一带骑行。选择「地标视角」后可按 V 切换机位，拖动查看四周，滚轮变焦。
- **[初版](classic.html)** 使用早期设计的校园路线，保留巡逻和漫游玩法。

## 玩法

选择「开始巡逻」，在 90 秒内拦停 5 名骑手。靠近至 8 米以内，左右移动对准目标，出现「可以吹哨」后按空格。撞到锥桶会减速。只想看风景时，选择不限时的「校园漫游」。

| 操作 | 按键 |
| --- | --- |
| 加速、刹车 | W、S 或 ↑、↓ |
| 左右移动 | A、D 或 ←、→ |
| 冲刺 | Shift |
| 吹哨 | 空格 |
| 暂停、重新开始 | Esc、R |
| 音效、全屏 | M、F |

触屏设备可使用画面中的按钮。网页用 Web Audio 合成音效，最佳成绩保存在浏览器本地。

## 修改源码

每个页面都包含两个脚本块。第一个是内嵌的 Three.js，第二个是可编辑的场景和游戏代码。搜索 `spawn()` 查看目标生成规则，`inReach()` 判断距离，`step(dt)` 更新车辆运动与计时。页面无需安装依赖或启动服务器。

## 第三方代码与地图

页面内保留了 Three.js r160 的 MIT 授权全文，版权归 Three.js authors 所有。砚湖版嵌入的地图数据来自 [OpenFreeMap](https://openfreemap.org/) / OpenMapTiles / © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)。地图衍生数据按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供，另见 [west.json](../ue5/SourceArt/west.json)。校园外观与路线均为近似建模。
