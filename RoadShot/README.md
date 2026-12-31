# RoadShot · 《摩纳哥 2006》的道路与双车镜头工具

**出图必需 Python 和 Blender，UE5 可选。** 默认用 Cycles CPU 渲染，无需独立显卡，速度会较慢。简化车从 CSV 到 PNG 只需标准库、Blender 和 Linux 常用命令，无需设置 `UE_EDITOR`、`GPU_LOCK` 或安装第三方 Python 包。放样车和视频合成另需第三节依赖。署名 huangserva，详见[统一许可](../LICENSE.md)。

在 Ubuntu 24.04 x86_64 和 CPython 3.12.3 上实测 Blender **4.2.0、4.5.18、5.0.1、5.3.1**。脚本在创建输出目录前检查版本，低于 4.2.0 会停止，高于 5.3.1 会提示并继续。以上均用独立 Linux 安装包，未实测 Snap 发行版或其余版本的出图。需要 Bash 和 GNU coreutils，Blender 构建须包含 FBX 导出、Cycles 和 OpenImageDenoise。Windows 和 macOS 均未测试，`run.sh` 只接受 Linux。解压后进入 `RoadShot`，让 `blender` 在 PATH 中可用，或将 `BLENDER_BIN` 设为可执行文件的完整路径。

```sh
bash run.sh "../双车 试拍"
```

查看 `../双车 试拍/frames/S04Test.1008.png`。每次换一个尚不存在的输出目录。两种渲染器共用车模、轨迹和镜头数据，Blender 用自身的车漆节点、道路底色、太阳与天空、AgX 和逐帧采样。UE 的材质、灯光、曝光、时间采样和运动模糊不会原样搬到 Blender，反射、颜色、阴影和轮廓会有差别。

### Ubuntu 24.04 的运行环境

即使后台出图，Blender 的 Linux 二进制文件也需要系统图形库。以下列出本次 x86_64 环境的常用依赖，适合给精简系统补包，Blender 本身另装。第三节创建虚拟环境需要 `python3.12-venv`，仅跑简化车时可以省略它。

```sh
sudo apt install python3 python3.12-venv bash coreutils grep libstdc++6 zlib1g \
  libx11-6 libxcb1 libxext6 libxrender1 libxxf86vm1 libxfixes3 libxi6 \
  libxkbcommon0 libsm6 libice6 libgl1
```

可先运行 `blender --version`。若提示找不到 `libX11.so.6`，检查 `libx11-6`。Ubuntu 仓库中的 Blender 版本可能低于实测下限，请核对实际调用的程序。

| 想验证的内容 | 入口 | 来源和范围 |
|---|---|---|
| 路面、轮高与镜头数据 | 第一节 | v3 标准库重写。只需示例 CSV 和 JSON |
| 双车出图 | 第二节 | Blender 单帧或连续帧，另可选 UE5 单帧。默认简化车壳 |
| 生产代码 | 第三节 | 从项目脚本拆出的车壳放样、局部道路修补、双层护栏、胎面接触、动态姿态、跟拍、光照与分区调色，接入上述流程 |
| 快速冒烟检查 | 第四节 | 独立圆环，只检查工具能否工作 |

**示例与正片**　这里用自备的五列 CSV 或示例线路运行一个独立镜头。实际车模、路网、地标、13 镜攻防、现场声和剪辑数据在 [film](../film/README.md)。[工具来源](SOURCES.md) 逐项说明适配。

## 一 · 主流程，标准库离线运行

解压后在 `RoadShot` 下使用 CPython 3.12。输出目录须不存在。默认数值流程不联网，不依赖地图快照、NumPy、SciPy 或 UE。

```sh
python3 -I -S -B regression.py
python3 -I -S -B circuit.py route.csv shot.json ../road
python3 -I -S -B motion.py ../road/surface.json shot.json ../road/shot04.json
python3 -I -S -B verify.py ../road/shot04.json
```

1. `circuit.py` 按平面里程重采样，计算横坡和左右边界。默认得到 478 个断面，`Road.obj` 有 13,076 个三角面、8 个材质段，`Road.mtl` 给出底色。`surface.json` 保存断面和与 OBJ 逐顶点一致的 956 个铺装三角形。
2. `motion.py` 根据车速和车距生成两车的纵向位置，以平滑曲线改变横向位置，按局部曲率计算前轮内外转角。每轮取胎面三圈，每圈在底部 36 度内采 13 个点，以三角形重心插值找出避免穿入路面的轮高。轮滚累积各轮的三维行程。由前后和左右轮高计算车体姿态，求出每轮 6 根连杆的起点、朝向和缩放。这是几何近似，未模拟刚体、弹簧、轮胎变形或路缘碰撞。接地只计算铺装。中线标线是高出路面 8 毫米的薄片，车轮压线时可能与标线相交，样例复核见到约 6 毫米。
3. `verify.py` 检查 68 个标签、各 104 键、正缩放和光学参数、轮架对齐、滚动差、连杆长度与基本车距。`regression.py` 另查路面三角形、UV、材质、平路轮高、接缝、转向、缺通道、越界和拒绝覆盖。它不保证任意输入都不会撞车或穿帮。
4. `shot04.json` 含 2 车身、8 轮、8 轮架、48 连杆、Pilot、Optics。每个变换按厘米 XYZ、滚转俯仰偏航角度、XYZ 缩放排列。Optics 为对焦距离厘米和焦距毫米。24 fps，84 帧正片，前后各留 8 帧余量和 2 个插值键，从 998 写键，1008 对应下标 10。

### 换成自己的数据

- `route.csv` 是本地米制坐标，按行车顺序列出 `x,y,z,half_width,bank_deg`，末行重复首行。车头局部 +X，左为 +Y，Z 向上。正横坡表示左边高。至少 8 点，最多 50,000 点，平面周长 160–5,000 米。半宽 3–15 米，横坡绝对值不超过 12 度。建议每隔几米取点，避免急折及重叠。地图需先投影拼接并由使用者提供路面高程。
- `shot.json` 的 geometry 包含断面间距、路缘与隧道起止里程、门架里程。可将后三项设为空数组，里程不能越界。motion 的 start_m 为起点，speed_mps 和 gap_m 分别给出首尾速度与间距，left_m 以归一化时间、向左偏移米数成对排列，时间从 0 严格递增到 1。速度建议用温和平顺变化，给前后余量留出路段。
- camera.offset_m 是相对后车的首尾位置，focal_mm 控制两端焦距，focus_a 是对前车的目标权重。rig 给出示例网格的轴距位置、半轮距、轮胎和 6 组车体端与轮架端铰点。左右镜像复用。修改尺寸时同步修改车模并给校验器传 `--radius-cm`。整套渲染脚本固定用随包车和 35 厘米半径。
- 将输入另存后可直接执行 `bash run.sh ../custom-run ../inputs/route.csv ../inputs/shot.json`，需要下一节的环境。先单独跑数值检查，再检查视线、弯道、护栏、尺寸和坡度。若报接触超出局部道路，检查偏移、曲率、路线方向和断面间距。

## 二 · 从头出图

### 默认 Blender

```sh
bash run.sh --frames 1020 ../single
bash run.sh --renderer blender --frames 1008:1031 --width 480 --samples 4 ../sequence
```

- 选项写在输出目录之前。默认第 1008 帧，960×540，16 次采样上限。帧范围两端都包含，可选 998–1101，正片 1008–1091。宽度 64–7680，须是 32 的倍数，高度按 16∶9 自动计算。采样 1–4096，低采样预览可能有噪点、细节损失或闪烁。
- `run.sh` 计算并核验道路和 68 通道运动，`cars.py` 生成两份 blend 及配套 FBX。`render_blender.py` 直接从 blend 读取局部网格，按车名复用连杆，解析本包 OBJ 三角面与 MTL 底色。只支持随包生成的格式，未读取 UV 或外部贴图。远景用同色草地平面，比道路最低点低半米，每侧至少延伸两公里。
- 道路保留米制原坐标。对于变换键，位置换为 (X, −Y, Z)/100，旋转依次绕固定 X、Y、Z 轴施加滚转、负俯仰、负偏航。相机局部 −Z 对应车系前方，+Y 对应上方。画幅 36×20.25 毫米，光圈 f/11，逐键设置焦距和米制对焦距离。放样车读取太阳方位、高度、暖色和曝光参数，未模拟 UE 快门。天空按运行时可用类型选择，实测 4.x 用 Nishita，5.x 用单次散射。道路、护栏和远景草地都用显式漫反射节点。不同版本的光照、降噪和色彩输出会有小幅差别。
- 看 `geometry.log`、`model.log` 和 `render.log`，成功时有 `BLENDER_RENDER_DONE`。每帧的实际世界矩阵和光学参数在 `poses.jsonl`。PNG 采用四位帧号。装好第三节合成依赖后可直接执行 `nice -n 19 ../venv/bin/python -I -B finish.py ../sequence/frames ../clip.mov`，示例得到 24 帧无声短片。

### 可选 UE5 单帧

另需 UE 5.9.0 Linux Vulkan、支持 Vulkan 的 GPU 和 flock。启用引擎自带 PythonScriptPlugin、EditorScriptingUtilities、SequencerScripting、MovieRenderPipeline。使用无空格的脚本和输出路径，设置 `UE_EDITOR` 为 UnrealEditor 完整路径，`GPU_LOCK` 为本机共用的显卡队列锁文件路径。仅此分支检查两项变量。UE 保留原 MRQ 设置，不能传 Blender 的帧号、宽度和采样选项。

```sh
bash run.sh --renderer ue5 ../frame-run
```

1. `run.sh` 复制空白工程模板及渲染设置。`cars.py` 用后台 Blender 生成 `models` 下每车 10 个 FBX 和一个编辑用 blend。连杆在 FBX 中只需一根，由 UE 复用。所有材质在导出前设置节点并加车名前缀，车漆名为 A_Paint 和 B_Paint。
2. `place_ue.py` 先向同一个 Geo 目录导入 A、B 车身，再按相同顺序覆盖重导。在另一个干净 Reverse 目录按 B、A 顺序重复。逐次检查两车材质路径和 DiffuseColor，结果写到 `paint.json`。之后装配全部车轮、轮架、连杆及相机。此 UE 版本导入 OBJ 时自动翻转 Y，未将米换算为厘米，脚本把道路缩放为 (100,100,100)，不要再次翻转。其他导入器需重新核对轴向。
3. `queue_ue.py` 读取已保存场景，经 `root_component` 核查可动性并写入 68 个 Sequencer 绑定。仅建立一个 Movie Render Queue 作业。`render_ue.py` 由 `-ExecCmds="py …"` 启动，等待 PIE 异步完成后才退出。前两步使用 `-ExecutePythonScript` 和 NullRHI。
4. 预期得到 `../frame-run/frames/S04Test.1008.png`，960×540、8 次时间采样、1 次空间采样。只取第 1008 帧。核对两车颜色、轮胎和道路，再检查 `place.log`、`queue.log`、`render.log` 的 LOOP_STAGE_OK、LOOP_QUEUE_OK、LOOP_RENDER_DONE True。

此配置用引擎内置的光源和天空。UE 可使用随引擎安装的压缩派生数据及标准本机 Zen 缓存，缺失时会重新编译着色器。无需复制旧工程、烘焙结果、材质库或既有项目缓存。为避免同版本 Linux Vulkan 在另一组高面数网格上出现的 ShadowSetup.cpp 断言，模板在该测试工程内禁用虚拟阴影贴图（`r.Shadow.Virtual.Enable=0`）。该现象不足以证明根因。本例没有验证启用 VSM 时的阴影质量或稳定性。

### 网格与阴影

道路两侧的草地只铺到半宽以外 21 米。原先草地与地平线之间没有几何体，俯拍时会露出黑带。UE 路线的两种建车流程都引用 UE 内置的 `/Engine/BasicShapes/Plane`，在新工程内生成灰绿色哑光材质（粗糙度 0.94）。远景平面以道路包围盒为中心，向四周至少再延伸 2 公里，低于整张道路网格最低点 50 厘米，随自备路线的高程和横坡调整。该平面无碰撞，不参与车轮贴地。它只用于补足远景，不能还原真实地形。包内不含引擎资产。

在 `place.log` 查 `GROUND_OK`，在 `queue.log` 查 `GROUND_REOPEN_OK count=1` 和离地间距。脚本复用同名地面，完整流程仍须使用全新输出目录。UE 5.9 在导入放样车身时可能显示 A_Body、B_Body「拥有退化的切线基础」提示。示例采用纯色材质，若换用法线贴图应另查 UV 和切线。

本版将同材质的面集中写出，保留顶点顺序、绕向及逐角 UV。旧版简化路和历史路分别出现过 6,916 和 33,783 个材质分段。该 UE 构建在超过 64 段时报告无法构建 Nanite，并自动回退到普通静态网格。默认 8 段，第三节加护栏后预期 10 段，简化回归例 6 段。重开关卡时 `REOPEN_OK` 打印 LOD0 实际分段数、材质槽数和双车部件数，超过 64 段将停止本次验证。段数合格不能证明实际启用了 Nanite，运行时仍可能用普通网格。未做 Nanite 性能验收。车辆采用纯色材质，提供逐面局部 UV，允许重叠，不用于烘焙光照或整车贴图。旧版无 UV 的车辆有切线提示。VSM 与 Nanite 是分开的设置，本版继续关闭 VSM。

## 三 · 使用原制作代码

### 准备可选环境

`requirements.txt` 固定 Linux x86_64、CPython 3.12 对应的 wheel 摘要。可在同平台联网机预备文件，再将 `wheels` 目录带到离线机。默认软件源受限时可在下载命令指定可信的 PyPI 镜像，保留哈希检查。

```sh
python3 -m pip download --require-hashes --only-binary=:all: -r requirements.txt -d ../wheels
```

离线机执行以下步骤。前两节无需安装这些包。平滑插值依赖 NumPy 2.2.6、SciPy 1.15.3，合成依赖 NumPy、opencv-python-headless 4.11.0.86（导入名 cv2）和系统 FFmpeg、ffprobe 6.1.1，编码器须支持 libx264。

```sh
python3 -m venv ../venv
../venv/bin/python -m pip install --no-index --no-cache-dir --find-links ../wheels --require-hashes -r requirements.txt
nice -n 19 ../venv/bin/python -I -B demo.py ../smooth --csv example.csv --smooth
nice -n 19 ../venv/bin/python -I -B test_finish.py
```

### 开启车体放样、轮端建模和动态跟拍

在 Linux 上完成安装。只算数值时，先执行第一节命令生成 `../road`，再执行下列命令。已有虚拟环境时，直接设置 `STUDIO_PY` 即可。

```sh
export STUDIO_PY="$(cd ../venv && pwd -P)/bin/python"
nice -n 19 "$STUDIO_PY" -I -B production.py ../road shot.json studio.json ../detail
python3 -I -S -B verify.py ../detail/shot04.json
```

- `production.py` 读取 v3 的路面三角形和车身引导线，沿后轴建立三次样条，用曲率、各轮累计行程和旋转后两圈 64 边胎肩求接地高度，叠加加速、横向载荷和路感引起的姿态变化。按光轴投影求焦距平面，保留跟拍微动与相位补偿。控制取景的 `focus_a` 与实际对焦主体 `focus_car` 分开。接触面限近水平路面，坡度与横坡合成角须小于约 14.5°。车轮使用回转胎肩、四道纵槽和简化斜纹，轮辐随轮旋转，制动组件随轮架转向。只用两侧胎肩环算接地，不解算胎纹、刹车盘转速或材料形变。默认车轮尺寸、采样和铰点要与车模一致，过陡坡、立交重叠或越界不适用。
- `studio.json` 的 A、B 两组 body 和 roof 每行是纵坐标 X、中心 Y、中心 Z、横向半径和高度半径，单位米。foil 每行为翼展位置 Y、X、Z、弦长、高差、厚度。各表首列严格递增。`rail_m` 为双层折板和立柱的局部起止里程。照明用 azimuth 和 elevation 角度，warm 切换色温方案，ev 控制曝光补偿，shutter 为运动模糊量。
- `../detail` 内仍为 Road.obj、Road.mtl、surface.json、shot04.json。默认新增 5,664 个顶点，合计 17,444 个三角面，贴地仍用 956 个铺装三角形。校验应见 `MOTION_OK tracks=68 keys=104`。该结果只表示运动与结构通过检查。

设置好 `STUDIO_PY`，使用下列任一命令。第四个位置参数启用放样车。第二条命令另需第二节的 UE 环境。

```sh
bash run.sh ../studio-run route.csv shot.json studio.json
bash run.sh --renderer ue5 ../studio-ue route.csv shot.json studio.json
```

`../studio-run/base` 保留基础解，`road` 存最终道路和动画。模型日志应有两次 `LOFT_OK` 和八次 `CAST_OK`，可在两种输出的 `frames` 目录查看 PNG。UE 分支另在 `place.log` 检查 `LOOP_LIGHT_OK`，关卡重开与双车检查同第二节。未指定第四参数时不读取该配置。

### 自备线路与纵断面

直接使用第一节 CSV 时跳过这一段。需要处理本地 relation 时，另备 `map-requirements.txt` 锁定的 osmium 4.0.2、pyproj 3.7.1 和相关包。只为这一步可单独安装该表。第一行在联网的同平台环境执行，其余在离线机执行，`PROJ_NETWORK=OFF` 禁用投影网格联网获取。

```sh
python3 -m pip download --require-hashes --only-binary=:all: -r map-requirements.txt -d ../wheels
"$STUDIO_PY" -m pip install --no-index --no-cache-dir --find-links ../wheels --require-hashes -r map-requirements.txt
PROJ_NETWORK=OFF nice -n 19 "$STUDIO_PY" -I -B survey.py survey.json ../mapped.csv --fixture
python3 -I -S -B circuit.py ../mapped.csv shot.json ../mapped
python3 -I -S -B motion.py ../mapped/surface.json shot.json ../mapped/shot04.json
nice -n 19 "$STUDIO_PY" -I -B production.py ../mapped shot.json studio.json ../mapped-detail
python3 -I -S -B verify.py ../mapped-detail/shot04.json
```

`--fixture` 纯数学构造两个方向相反的 way，离线输出约 642 米闭环、1,286 行含首尾点的 CSV 数据。使用自己的小型可信 XML 或 PBF 时，改用 `--osm ../inputs/local.osm`，同时将 `survey.json` 换成自己的配置。`origin_lon_lat` 按经度、纬度给投影中心，`relation` 填关系号，`order` 是 way 成员从零开始的完整索引排列，空数组沿用原顺序。首段按原方向，后续按近端连接，断口超过 2 米或不能闭合即拒绝。需自行预裁、确认关系顺序和行驶方向，不解析嵌套关系、角色或多环。所有 way 入内存，禁止直接输入大型区域库。

原型先按约半米间距重采样，首尾循环平滑。`bridges_m` 是按原始里程替换为切向 Hermite 曲线的区间，`smooth_m` 依次填中心米数、窗口半宽米数及高斯标准差采样点数。`height_m` 和 `half_width_m` 每行为处理后里程占比与米值，两端占比分别为 0、1，端值相等。用保形插值生成高程和半宽。`planes_m` 各对位置的中点用于局部切平面过渡，离首尾留足 28 米。修补、局部平滑和切平面均可传空数组。地图只给平面几何，另备核准的路面高度与宽度。不要将地表高程直接当作路面。

### 调色和静音合成

色条测试会生成 13 张临时 PNG，应用统一亮度曲线，编码并逐帧核验无声 MOV，预期 `MOV_OK 960 540 24/1 13 silent`。可换用其他分辨率，要求各帧相同且宽高均为偶数。自备该尺寸、按补零文件名排序的 PNG 目录可执行 `nice -n 19 ../venv/bin/python -I -B finish.py ../frames ../clip.mov`。它处理该目录内所有 PNG，开始前请核对是否缺帧。默认使用统一曲线。也可对本次单帧跑一次原项目调色和编码检查。

```sh
nice -n 19 "$STUDIO_PY" -I -B finish.py ../studio-run/frames ../check.mov --look 4
```

`--look` 选择全局色彩处理 4、6、8、9 或 10。`--window` 可单独用或在全局处理后用，选 canopy、road、hotel、navy、11、12 或 13。它们分别做局部压绿、下部路面、移动亮度窗、蓝色校正、两种阴影提亮和动态软窗。窗口按画幅缩放，要求宽高至少 32 像素，时间从输入目录第一帧计数。所选窗是原项目的创作预设，不会识别新画面的物体。若均不选才走默认曲线。片尾可传 `--tail ../inputs/end.png`，需同尺寸 RGBA8 自备透明图和至少 105 帧。以零起算，70 至 104 帧叠加图层，85 至 103 帧将底图淡出。请只用目标片尾段，过长时后段将为黑场。输出为 24 fps 无声 MOV，核对流参数并完整解码该短样。原片剪辑表、片名和现场声见 [film](../film/README.md)。

## 四 · 简化测试

`demo.py` 只保留作标准库回归测试。默认 110 米半径圆环，33,920 个顶点，8,480 个四边形，按 6 种材质分组。它近似放置轮心，不做主流程的三角形接触求解。`check.py` 会比对 `reference.json`，并检查中文空格路径、确定性、缺依赖及临时构造的 OSM XML。`example.csv` 只含 x,y,z 三列，供该测试使用。

```sh
python3 -I -S -B check.py
python3 -I -S -B demo.py "../简化 测试"
```

可用 `python3 -I -S -B demo.py ../way --osm ../inputs/local.osm --way "$WAY_ID"` 读取自备的完整小型、本地可信 OSM XML 闭合 way。该辅助入口使用局部近似投影，路面高程默认为零，不支持 PBF 或历史关系拼接。要接入主流程需自行准备五列 CSV。地图与高程的署名条件见 [SOURCES.md](SOURCES.md)。

## 排错

输入文件或版本预检失败时，先看屏幕提示。计算、建模或渲染中途失败会显示阶段、退出码和相应日志的最后 30 行，保留目录供排查。输出已存在时更换新目录，不覆盖旧场景。缺 scipy 或 cv2 时核对第三节解释器，`-S` 会屏蔽第三方包。缺 libx264 时检查系统 FFmpeg 的构建选项。UE 启动失败先查四个插件与绝对路径，材质检查失败先核实导入器和同名资产，首次着色器编译可能较久。每次编辑器调用限时 900 秒，队列等待另计。重试使用新输出目录。日志、生成的项目配置和素材含运行环境信息，请仅在本地保管。

### 可选的 EEVEE 快速渲染

在 RoadShot 目录运行 `bash run.sh --engine eevee ../preview`。序列可用 `bash run.sh --engine eevee --frames 1008:1015 --samples 8 ../preview-seq`。省略引擎或传 `--engine cycles` 都使用 Cycles CPU。UE5 模式不接受此参数。

EEVEE 适合快速预览，阴影较浅，反光处可能有噪点，正式出图建议用 Cycles。在 Colab 的 NVIDIA A100 上，Blender 4.2.0、4.5.18、5.0.1、5.3.1 均通过上述命令渲出了第 1008 帧（960 × 540）。前三个版本仅验证了 EEVEE 首帧。仅在 Blender 5.3.1 和 A100 上测过 84 帧 EEVEE 序列（1008–1091），渲染加写盘的中位数为每帧 0.317 秒，整卡显存峰值约 1.3 GB。4.0.2 的 EEVEE 未测。

我们还在调整后端选择逻辑前后分别运行了默认的 Cycles CPU 命令。四个版本均正常退出，同一版本改动前后的第 1008 帧逐像素一致。

脚本检查 `blender --help`，仅在支持 Vulkan 时传入 `--gpu-backend vulkan`。在无界面的 Linux 上，能否使用 NVIDIA 显卡取决于驱动和对应后端所需的 NVIDIA EGL 或 Vulkan 库。实测官方 Blender 4.2.0 使用默认的 OpenGL 后端，通过 NVIDIA EGL 在 A100 上渲染。4.5.18、5.0.1 和 5.3.1 使用 Vulkan。缺少所需的库时，OpenGL 可能退回很慢的 llvmpipe 软件渲染。

查看终端或输出目录的 `render.log`。5.3.1 实测显示 `GRAPHICS_DEVICE VULKAN NVIDIA A100-SXM4-80GB`。4.2.0、4.5.18 和 5.0.1 在后台模式下可能取不到设备名，显示 `GRAPHICS_DEVICE unavailable` 属正常现象。此时请在渲染期间用 `nvidia-smi` 查看 Blender 进程和显存占用。出现 llvmpipe 表示在用 CPU。`EEVEE_OK` 只确认引擎和采样数。

