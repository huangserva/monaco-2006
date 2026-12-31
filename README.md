# 摩纳哥 2006

![赌场广场，5 号车领先 1 号车](film/images/square.png)

[English](README.en.md) · [文件清单](CONTENTS.md) · [许可](LICENSE.md) · [素材来源](film/SOURCES.md)

致敬 2006 年的舒马赫和阿隆索，用 13 个镜头拍的一段虚构追逐。没有用视频模型，画面全部来自三维场景，整套工程都在这里。

1. **建模**　Codex + GPT Astra 6.3 写 Blender 脚本，从零建出两台车。
2. **搭场景**　赌场广场、发夹弯、隧道、海港连成 3337 米摩纳哥赛道，照公开地图、地形数据和实拍照片搭建。
3. **全片渲染**　车和赛道导进 UE 5.9，打光、摆机位、跑动画，13 个镜头用一张 4090 渲成原生 4K。

| 发夹弯 | 隧道 | 海港 |
|---|---|---|
| ![费尔蒙发夹弯](film/images/hairpin.png) | ![隧道](film/images/tunnel.png) | ![海港](film/images/harbour.png) |

这四张场景图都是用开源工程渲染的低采样预览。开源工程去掉了车标、赞助商标识和配乐，所以画面跟我发布的短片会有些不同。原片不在这个仓库里。本项目没有品牌或车队的授权与合作。

**从哪里开始**

- 只想看车：装 Blender，[补齐短片资产](#补齐短片资产)后打开 `film/cars/models/` 里的两台车。
- 想自己拍双车镜头：装 Blender，运行 [RoadShot](#只装-blender用-roadshot-自己拍双车镜头)，不用下载附件。
- 想重做整部短片：补齐资产，再装 UE 5.9，照 [film 工程](film/README.md)操作。

目前只在 Linux 上测过。

## 用 UE5 重建 13 个电影镜头

| 5 号 | 1 号 |
|---|---|
| ![5 号赛车](film/images/F05.png) | ![1 号赛车](film/images/R01.png) |

[进入 film 工程](film/README.md)。用 Blender 可直接打开随包赛车。用 Python 与 Blender 重建 3337 米基础线路、城市中间件与赛车，导出 95 个随包终版网格，再用 UE 5.9 建场、加载最终动画与出图。按 24 fps 取 864 帧，后期合成为 1080p、4K 和无声画面母版。

包含实际使用的去标网格、双车运动、调色、片名、五分轨与现场声。引擎需自行安装。我们还在核对 AI 配乐的再分发范围，所以暂不提供配乐音轨和含乐母带。可用[原始 Lyria 提示词、速度和剪点表](film/audio/score.md)制作自己的音乐并混音。详见[逐项说明](film/SOURCES.md)。

Python 与 Blender 可从头重建双车、基础赛道和基础城市。标准流程导出随包的终版网格。要重做逐镜修形、植被和贴图，请按[制作脚本顺序](film/city/production/README.md)手动运行，并查看[逐项输入与重跑结果](film/city/production/INDEX.tsv)。四个路面接地层还要用 UE5 回读。

### 补齐短片资产

仅跑 RoadShot 无需附件。**只下载了仓库包** `Monaco-2006-repo.zip` 时，在根目录校验已有文件。清单也包含附件里的 280 个文件，直接做完整校验会报缺失。

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

`--ignore-missing` 会跳过所有缺失项，只能检查现有文件的内容。要运行短片工程，请预留至少 2.5 GB 空间，在仓库根目录**任选一条**安装附件。完整包 `Monaco-2006.zip` 已含所有资产，跳过安装。

```bash
python3 fetch_assets.py --url https://github.com/huangserva/monaco-2006/releases/download/v1.0.0/Monaco-2006-assets.zip
python3 fetch_assets.py --archive ../Monaco-2006-assets.zip
```

Python 3 脚本先核对附件大小和 SHA-256，逐文件比对 SHA256SUMS，再装入 film 对应子目录。遇到已修改的资产会停止。切换版本时请换新目录。

**安装附件后或解压完整包后**，在根目录执行完整校验，再检查剪辑和图层。请在重建前校验并保留原始压缩包，重建会改写部分文件。

```bash
sha256sum -c SHA256SUMS
python3 film/verify.py
```

地图 © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，衍生数据库遵循 [ODbL 1.0](film/odbl/LICENSE.md)。地形使用 Copernicus WorldDEM-30，保留[地形声明](film/SOURCES.md#dem)。仅原创贡献采用所列开源与开放内容许可。

## 只装 Blender：用 RoadShot 自己拍双车镜头

RoadShot 是从短片里拆出来的双车镜头小工具，默认用两台简化的示例车，画面和短片不同。[示例效果图](examples/roadshot.png)

在装有 Python 3、Bash 和常用命令的 Linux 上，只需再安装 Blender（4.2.0 起），默认走 Cycles CPU。确认 blender 在 PATH 中，或设置 BLENDER_BIN 为程序绝对路径。解压后从本目录执行以下命令，输出目录必须尚不存在。

```bash
cd RoadShot
bash run.sh "../双车 试拍"
```

打开 `../双车 试拍/frames/S04Test.1008.png`。改 route.csv 可换道路，改 shot.json 可调速度、车距和镜头。Blender 可按帧段渲染。可选的 UE5 单帧、真实地图导入、放样车和视频合成另有依赖，见 [RoadShot 使用手册](RoadShot/README.md) 和 [工具来源](RoadShot/SOURCES.md)。

### 可选的 EEVEE 快速渲染

在 RoadShot 目录运行 `bash run.sh --engine eevee ../preview`。序列可用 `bash run.sh --engine eevee --frames 1008:1015 --samples 8 ../preview-seq`。省略引擎或传 `--engine cycles` 都使用 Cycles CPU。UE5 模式不接受此参数。

EEVEE 适合快速预览，阴影较浅，反光处可能有噪点，正式出图建议用 Cycles。在 Colab 的 NVIDIA A100 上，Blender 4.2.0、4.5.18、5.0.1、5.3.1 均通过上述命令渲出了第 1008 帧（960 × 540）。前三个版本仅验证了 EEVEE 首帧。仅在 Blender 5.3.1 和 A100 上测过 84 帧 EEVEE 序列（1008–1091），渲染加写盘的中位数为每帧 0.317 秒，整卡显存峰值约 1.3 GB。4.0.2 的 EEVEE 未测。

我们还在调整后端选择逻辑前后分别运行了默认的 Cycles CPU 命令。四个版本均正常退出，同一版本改动前后的第 1008 帧逐像素一致。

脚本检查 `blender --help`，仅在支持 Vulkan 时传入 `--gpu-backend vulkan`。在无界面的 Linux 上，能否使用 NVIDIA 显卡取决于驱动和对应后端所需的 NVIDIA EGL 或 Vulkan 库。实测官方 Blender 4.2.0 使用默认的 OpenGL 后端，通过 NVIDIA EGL 在 A100 上渲染。4.5.18、5.0.1 和 5.3.1 使用 Vulkan。缺少所需的库时，OpenGL 可能退回很慢的 llvmpipe 软件渲染。

查看终端或输出目录的 `render.log`。5.3.1 实测显示 `GRAPHICS_DEVICE VULKAN NVIDIA A100-SXM4-80GB`。4.2.0、4.5.18 和 5.0.1 在后台模式下可能取不到设备名，显示 `GRAPHICS_DEVICE unavailable` 属正常现象。此时请在渲染期间用 `nvidia-smi` 查看 Blender 进程和显存占用。出现 llvmpipe 表示在用 CPU。`EEVEE_OK` 只确认引擎和采样数。
