# CSU Roam · 骑遇潇湘

用浏览器漫游中南大学潇湘校区。骑电动车穿过教学区，在 B 座图书馆侧下车，沿折返梯上五楼，也可以从二层走过 B、C 连廊。

[进入校园](https://ride.zonenan.pro/) · [GitHub Pages](https://iamnavy.github.io/CSU-Roam/) · [从 B 座东端五楼开始](https://iamnavy.github.io/CSU-Roam/?start=32&mode=stick) · [试走东天桥](https://iamnavy.github.io/CSU-Roam/?start=34)

这是非官方三维校园项目。模型依据公开地图、校园照片、全景和实地观察制作。部分层高、楼梯位置、门厅、施工区域与室内布局按视觉估计，不能用作现实导航。欢迎通过 [Issues](https://github.com/IAMNAVY/CSU-Roam/issues) 报告差异，或提交 PR。

## 下载 Blender 全校模型

[下载 CSU-Roam.blend](https://github.com/IAMNAVY/CSU-Roam/releases/download/campus-v1.4.0/CSU-Roam.blend) · [版本说明和 SHA-256 校验文件](https://github.com/IAMNAVY/CSU-Roam/releases/tag/campus-v1.4.0)

用 Blender 5.3.1 直接打开，40 张贴图已打包在文件中。场景含 113 台相机，可以切换机位查看建筑、修改模型或渲染。骑行和步行交互在网页版中运行。

## 从前坪走进内庭

从[生命科学大楼前坪](https://ride.zonenan.pro/?start=50)上台阶，穿过玻璃门，沿门厅走到内庭。可在[内庭](https://ride.zonenan.pro/?start=46)回头看玻璃连廊和院墙。

| 直达地点 | 可以查看的细节 |
| --- | --- |
| [体育馆](https://ride.zonenan.pro/?start=47) | 南面大阶梯、平台、分格幕墙和侧面校名墙。体育场环廊下补了出入口、闸机和排水管。 |
| [图书馆](https://ride.zonenan.pro/?start=31)和[中南讲堂](https://ride.zonenan.pro/?start=48) | 图书馆前阶、石材接缝、门厅设备，讲堂后门的排水沟、百叶和外摆桌椅。 |
| [一食堂临窗餐区](https://ride.zonenan.pro/?start=51) | 高窗后方有餐台、吊灯、座椅和走道。 |
| [西区宿舍样板间](https://ride.zonenan.pro/?start=49) | 四张上床下桌、柜子、书架和阳台门。 |

临窗餐区和宿舍样板间可通过地图单独进入，点“返回电动车”或重新选择地点离开。两处室内布置为示意，未连通楼梯。楼栋施工阶段、内庭尺寸和后侧通道均有推定。其他学院楼主要细化了入口、雨棚照明、门框和门槛。

参考了[生命科学大楼走访](https://www.douyin.com/video/7649699911008611569)、[四人间展示](https://www.douyin.com/video/7649687366525363822)、[体育馆亮灯照片](https://www.xiaohongshu.com/explore/6951d747000000001e021f25)和[图书馆馆舍风貌](https://lib.csu.edu.cn/tsgold/gk/gsfm.htm)。

## 试走教学楼

| 起点 | 路线 |
| --- | --- |
| [A 座北门](https://ride.zonenan.pro/?start=36) | 走进[穿堂](https://ride.zonenan.pro/?start=44)，中间通向院内，两侧可上楼。 |
| [B 座北梯](https://ride.zonenan.pro/?start=43) | 二楼北侧梯口，面向梯间，靠右上楼。 |
| [B 座五楼由东向西](https://ride.zonenan.pro/?start=40&mode=stick) | 沿五楼走廊向西，过中部走廊，在西端左转进防火门下楼。 |
| [B 座西端五楼](https://ride.zonenan.pro/?start=33) | 面向长窗下楼，经过四个标准层和下方较矮的架空层。 |
| [C 座圆厅](https://ride.zonenan.pro/?start=30) | 从北门上二楼，向南从圆厅后廊转到东西两侧的连廊。 |
| [D 座南门](https://ride.zonenan.pro/?start=37) | 从两侧通道前往楼梯。二楼从侧廊接入 [西连廊](https://ride.zonenan.pro/?start=38) 或 [东连廊](https://ride.zonenan.pro/?start=39)。 |
| [D 座东侧](https://ride.zonenan.pro/?start=41) · [D 座西侧](https://ride.zonenan.pro/?start=42) | 从二楼沿箭头下四段楼梯，第三处平台折返后再到一楼。 |

参考了校内楼层索引与行走视频。A、B 的梯间布局和 D 座四段折返分别参照[教学楼上集](https://www.xiaohongshu.com/explore/6888745d0000000025026185)与[教学楼下集](https://www.xiaohongshu.com/explore/6889b585000000002501bf83)，A 座门厅、连廊走向还参考了[进楼实拍](https://www.douyin.com/video/7668017430472265371)与[课间行走视频](https://www.douyin.com/video/7570974450645783153)。楼梯尺寸、具体朝向、未拍到的对侧梯间及 C 座楼梯均有推定。欢迎在 [Issues](https://github.com/IAMNAVY/CSU-Roam/issues) 注明楼栋、楼层、朝向和应当转弯的位置。

## 在本机运行

安装 Node.js 18 或更新版本。在仓库根目录运行以下命令，然后打开 [本机试玩](http://127.0.0.1:8765/)。

```sh
node 03_Ride/serve.cjs
```

无需安装前端依赖。浏览器需支持 WebGL 2 和 DecompressionStream。地图与模型分批加载，独显电脑可以在设置中启用高细节画质。

| 操作 | 键盘或触屏 |
| --- | --- |
| 前进、转向、倒车 | WASD、方向键或虚拟摇杆 |
| 刹车、上下车 | 空格、E 或操作按钮 |
| 视角、缩放 | V、拖动、滚轮或双指捏合 |
| 地图、帮助 | M、H |
| 脱离卡死 | U 或设置里的“脱离卡死” |
| 回到停车处或安全位置 | R |

## 从哪里改

- GitHub Pages 和 Cloudflare Pages 都从主分支的 `docs/` 发布。网页使用 Three.js，模型、碰撞层和材质均在本地加载。
- `docs/ride.mjs` 处理步行、骑行、碰撞与脱困。`docs/levels.mjs` 判断所在楼层。
- `01_Campus/` 包含生成校园的 Blender Python 脚本和米制基础数据，东为 X 正方向，北为 Y 正方向。`passages18.py` 同时生成楼梯几何和 `docs/scene/steps.json`。
- `03_Ride/source/` 包含场景导出、路网、地面碰撞和光影数据处理脚本。可编辑的 Blender 主场景和静态 GLB 由脚本在本机生成。
- [贡献指南](CONTRIBUTING.md) 包含建模方法、测试命令和 PR 约定。

## 许可与来源

原创程序代码采用 [GNU GPL v3.0](LICENSE)，标识为 `GPL-3.0-only`。本项目自制的模型和渲染内容按同一许可提供，第三方素材、底图和衍生地理数据库保留各自许可。详细来源见 [素材说明](NOTICES.md)。
