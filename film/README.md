# 摩纳哥 2006 · 短片工程

![赌场广场，镜头 02](images/square.png)

[English](README.en.md) · [内容与大小](CONTENTS.md) · [来源与例外](SOURCES.md) · [许可](LICENSE.md)

**v1.0.0** 这里保存了 36 秒、24 fps 的 13 个镜头、两台赛车、赛道、城市、灯光、声音与后期工程。5 号和 1 号分别参考 2006 年的 Ferrari 248 F1 和 Renault R26。颜色、号码和干地胎保留，车身、头盔及场边去标。没有品牌授权或背书。攻防是编排的动作，城市采用现代测绘底图。

| 5 号 | 1 号 |
|---|---|
| ![5 号](images/F05.png) | ![1 号](images/R01.png) |
| ![费尔蒙发夹弯](images/hairpin.png) | ![隧道](images/tunnel.png) |

![海港，镜头 13](images/harbour.png)

## 选择起点

- **直接看车**　用 Blender 打开 cars/models/F05.blend 或 R01.blend，保持相邻 tex 目录。25 份 FBX 包括车体、轮毂、轮胎、连杆、握持组件、拆开的壳体和镜中镜版本。
- **修改几何和运动**　默认脚本生成 3337 米基础赛道、路面、护栏和城市中间件，再用 Blender 导出随包的 95 个终版网格。要重做精修建筑、植物、游艇、看台和人群，请按下文制作顺序分步运行。可离线读取终版多边形、贴图和关键帧，查看 13 镜的焦点、焦距、车体姿态、悬挂、车轮和攻防。
- **还原电影机位画面**　关卡、灯光、雾、反射、风动、后视镜、Sequencer、Movie Render Queue 需要 UE。效果图采用 1080p 单帧检查队列并套用后期。完整队列输出 4K 序列，后期另用 Python 与 FFmpeg。
- **声音**　提供六条 CC0 录音、定稿五分轨及现场声，默认成片只用现场声。我们仍在核对 Google Lyria 4 生成音频的再分发范围，因此暂不打包配乐及含乐混音。这是交付选择，未作法律判断。见[原始提示词、速度和 13 镜剪点表](audio/score.md)。使用仓库版请先按[根目录说明](../README.md#补齐短片资产)恢复资产。

## 从干净目录运行

在 Linux x86-64 / Bash 下解压到可写目录，进入 film。建议使用本地 SSD 或快速存储，完整输出另留至少 100 GiB 用于缓存、帧和母版。以下路径换成所安装的程序。建议 Python 3.12、Blender 4.2.0（赛车）、Blender 5.0.1（城市场景）、FFmpeg 与 ffprobe（libx264、AAC、PCM、ebur128）及 libsndfile。地图依赖使用二进制轮子。检查脚本先运行一次，重建将改写车模和检查数据。

```bash
python3 verify.py
python3.12 -m venv ../film-env
source ../film-env/bin/activate
python -m pip install -r requirements.txt
export PY="$(command -v python)"
export BLENDER=/opt/blender-4.2.0/blender
export CITY_BLENDER=/opt/blender-5.0.1/blender
bash rebuild.sh
python motion/solve.py
for c in F05 R01; do
  "$BLENDER" -b cars/models/$c.blend --python-exit-code 2 --python cars/src/studio.py
done
```

车棚图生成到 build。只重建双车可用 bash cars/build.sh。车身截面与零件在 cars/src，悬挂锚点和接地采样在 cars/rig，随包材质无需下载。可选用 python cars/src/surfaces.py 再用 python cars/src/compound.py 重算程序表面。印刷数字是独立透明图。

Python 与 Blender 可从头重建双车、基础赛道和基础城市。标准流程导出随包的终版网格。要重做逐镜修形、植被和贴图，请按[制作脚本顺序](city/production/README.md)手动运行，并查看[逐项输入与重跑结果](city/production/INDEX.tsv)。四个路面接地层还要用 UE5 回读。

**城市数据如何衔接**　rebuild.sh 先从包内 PBF、DEM、泊位及看台坐标生成工程中间件，再将 95 个终版多边形图层导出到 build/geo。中间件仅供编辑与检查，终版以 city/layers 与 odbl 的 NPZ 为准，保留了镜头特有的删改和装饰。它们是可编辑源数据，包含 vertices、loops、sizes、materials、slots 及可选 uv。修改图层后用 bash city/export.sh 重新导出。基础生成器的修改不会自动覆盖终版图层。无需加载外来的 pickle。UE 直接采样包内树皮和叶脉图。红绿地名牌已有成图，如需重绘，在 UE 建场前安装 DejaVu Sans Bold 并运行 `python city/boards.py`。另有 4 个路面接地 NPZ，合计 99 层。制作原件经过路径和地名牌适配，末次手工调整与复原调用在对照表中单列。

可选运行 python city/materials.py C，从 city/maps 的 CC0 原图重算主要外墙、植被和赌场路面材质到 build/materials。省略 C 可计算四区。

**时间线**　shots/edit.json 依剪辑顺序列出各镜头的场景、部件和灯光。各镜 N 含头尾各 8 帧，关键帧再各多 2 帧。数组下标 10 对应 UE 1008 及镜头有效首帧。Pilot 使用厘米、欧拉角度和缩放，Optics 为对焦距离（厘米）与焦距（毫米）。第 9 镜另有 Rear。求解器在 build/work 写出结果，按终版展开角度，并应用 motion/edits.json 中从终版与重算结果相减得到的修正。用 --raw 跳过修正，用镜号限制计算，例如 python motion/solve.py --raw 6。UE 直接读 shots 下的终版 JSON。要采用新运动，请先检查并用重算数据替换相应镜头文件。

## UE 与后期

安装 Linux UE 5.9，启用 Python Editor Script、Editor Scripting Utilities、Sequencer Scripting、Movie Render Queue 和项目列出的 Niagara 插件。使用支持 Vulkan SM6 的 GPU 与正常图形会话。实测硬件为 48 GB 版 RTX 4090。1080p 赌场广场一镜 UE 峰值约 12.7 GB，建议启动前至少留出 16 GB 空闲显存。24 GB 显卡和 4K 队列峰值未测。遇到 `Out of memory on Vulkan` 或直接段错误，先用 `nvidia-smi` 检查空闲显存。UE 生成的工程和缓存放在 build，HOME 应位于可执行文件系统。不要在原有 UE 工程中运行脚本。

```bash
export UE=/opt/UnrealEngine/Engine/Binaries/Linux/UnrealEditor
export FILM_HOME="$(mktemp -d)"
bash ue/sequence.sh check
# 需要全片时继续
bash ue/sequence.sh all
python post/finish.py
```

检查模式分别渲染第 02、06、08、13 镜的 30、24、38、47 帧（从零计）。结果在 build/frames，日志在 build/logs。单镜示例为 bash ue/run.sh setup GPCD02P 和 bash ue/run.sh render GPCD02P Check。全分辨率用 Q。完整队列每帧 64 次时间采样，检查为 32 次。已存在的关卡和材质会复用，输出帧目录不可重复写入。改动输入后换新目录重建，或先移走对应的 build/project 和输出目录。

片名已预渲染。如需修改，安装 Noto Serif CJK Bold 和 DejaVu Serif，用 NOTO、DEJAVU 指定字体文件，执行 python post/title.py。post/finish.py 读取各镜 Q 序列有效帧，调色、叠字、淡出并在 build/movies 输出 1080p 和 4K MOV 以及无声 4K 母版。现有输出须先移走。

如有自行获授权的 36 秒、48 kHz、双声道 WAV，可在后期前执行以下命令。程序会重新计算与音乐联动的效果电平，因此新分轨会与随包分轨不同。

```bash
python audio/mix.py ../score.wav
MIX="$PWD/build/audio/mix/mix.wav" python post/finish.py
```

署名 huangserva。地图 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，数据库按 [ODbL](odbl/LICENSE.md) 单独提供。地形使用 Copernicus WorldDEM-30，详见 [地形声明](SOURCES.md#dem)。

### 重建程序天空

在 film 目录运行，生成 build/sky/T_Rivage.hdr。

```bash
mkdir -p build/sky && (cd build/sky && python ../../city/rivage.py)
```
