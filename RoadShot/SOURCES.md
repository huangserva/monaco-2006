# RoadShot 的代码与输入边界

署名 huangserva。适用[统一许可](../LICENSE.md)。

## 哪些代码来自实际制作

| 本包入口 | 沿用的项目实现 | 这次的适配 |
|---|---|---|
| `cars.py` | 参数网格、分面 UV 与材质、截面插值、车壳放样、翼型、管件、回转胎肩、胎纹、轮辐和制动钳 | 自备截面，中性车壳和新尺寸。连杆、车漆隔离、导出和默认简版车仍沿用 v3 |
| `survey.py` | 关系成员读取、近端拼接、切向补段、局部平滑、纵断面插值和切平面 | 用户指定关系、顺序、投影中心、控制表及区间，数学构造 XML 样例 |
| `production.py` | 多边形、筋条、螺栓和折板，旋转胎面与三角形接触、车身动态、轮组与连杆、镜头微动和光轴对焦 | 改用 v3 引导线、新轮位与配置。正式攻防与机位见 film/shots |
| `place_ue.py` | 太阳灯色、曝光、快门、阴影饱和度和对比度 | 改为配置输入，保留 v3 导入、装配、材质检查及新工程 |
| `finish.py` | 亮度和色度遮罩、时变局部调色、片尾淡出和透明叠加、解码检查 | 自备 PNG，窗口随分辨率缩放，逐帧计算替代预缓存，沿用 v3 无声编码 |
| `circuit.py`、`motion.py`、`queue_ue.py`、`render_ue.py` | 生产流程的米制道路、68 通道接口、变换和光学轨、渲染队列 | 保留 v3 重写与兼容修正，未重复移入旧工程启动器。`demo.py` 只用于测试 |

以上生产片段经整理、变量与输入替换，成品行为会因输入和组合变化。实际地图与车体见 [film](../film/README.md)。不会自动下载数据或依赖。

## 本次新增

`render_blender.py` 为此示例新写，依据随包的 OBJ、MTL、blend 和 68 通道约定装配、换轴、布光和渲染。镜头规格与远景尺寸沿用 `place_ue.py` 的设置，使用 Blender 自带的 Cycles 和天空节点。未移入引擎资产或外部车模。`run.sh` 新增渲染器选择及帧范围等选项。

## 自包含的部分

- 环路、高度、道路截面、车身轮廓、轮位、漆色、摄像机和连杆参数为此演示重新设计。测试 XML、关系及纵断面表为数学构造，`example.csv` 由椭圆公式生成，`route.csv` 另加三倍角变化的半宽和二倍角变化的横坡，`reference.json` 由默认演示计算。演示默认使用构造数据，完整工程见同包 film 目录。
- Python 脚本分别由普通解释器、用户自备的 Blender 或 UE 启动。Blender 生成车模并可直接读取本地文件出图，选用 UE 时由 UE 读 FBX 和 OBJ，二者无跨进程代码加载。请分别审查代码和数据的适用许可。
- [Blender 官方授权说明](https://www.blender.org/about/license/) 对公开使用其 Python API 的脚本提出 GPL 合规要求，创作输出另行判断。本包通过命令行运行独立脚本，不向扩展平台提交。调用 Blender Python API 的 cars.py 和 render_blender.py 采用 GPL-3.0-or-later。
- [UE EULA](https://www.unrealengine.com/eula/unreal) 第 4、5、6 节区分渲染结果、引擎代码与不兼容许可。模板和接口调用不包含引擎实现，不能将项目许可扩展到引擎或第三方内容。另见 [Epic 内容许可](https://www.unrealengine.com/eula/content)及 [Fab 条款](https://www.fab.com/eula)。
- [OpenCV Python wheel 说明](https://pypi.org/project/opencv-python-headless/4.11.0.86/) 列出包装层、核心及 wheel 内嵌 FFmpeg 的不同许可，其中内嵌 FFmpeg 标为 LGPL 2.1。外部 [FFmpeg](https://ffmpeg.org/legal.html) 的构建选项也会影响其许可。这里仅列依赖和调用方式，若打包二进制或容器请另查各组件的实际构建、版权及源码提供义务。

## 自备地图和高程

自定义线路可提供其他实地输入，默认测试使用合成环路。使用 OSM 时标注 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，说明数据适用 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。对外提供数据库、衍生数据库或渲染作品时分别核对第 4.2 至 4.6 节的通知、相同方式共享、适用限制和衍生数据获取义务。按 [OSMF 署名指南](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) 选择足够醒目的位置，并保留输入版本和处理记录。不要将所有输出一概视作相同类型。

如将 [Copernicus DEM](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) 用作自己的 CSV 高程依据，先区分地表与路面。按 [WorldDEM-30 原始许可第 6 条 a、b、c](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf#page=2) 取用对应逐字声明。原始版用 a，插值、重采样等修改版核查 b 的 produced using 前缀。公开或分发时另核对 c 中对后续使用者的通知义务。完整工程提供 DEM 及[声明](../film/SOURCES.md#dem)。
