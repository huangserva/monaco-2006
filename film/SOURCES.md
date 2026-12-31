# 原始来源与例外 / Sources and exclusions

本清单与 [许可](LICENSE.md) 合用。软件环境由使用者安装。照片只列 [来源页、署名和许可](REFERENCES.md)。

## 地图与地形

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). 参见 [实际快照与 ODbL 声明](odbl/LICENSE.md)。城市以当代测绘数据重建，年代化细节由美术调整。它不能用于测量或比赛裁定。

<a id="dem"></a>
### Copernicus GLO-30

[原始 N43 E007 栅格](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N43_00_E007_00_DEM/Copernicus_DSM_COG_10_N43_00_E007_00_DEM.tif) 随包存于 terrain/dem.tif。按 [原许可第 4–6 条](https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf) 保留原始及加工数据声明。转交时须传递许可、署名和免责信息。

© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

Terrain produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

依法或受委托负责哥白尼计划的机构对 Copernicus WorldDEM-30 的任何使用均不承担责任。The institutions responsible for the Copernicus programme by law or delegation accept no liability for use of the data.

## 场景、演员与图案

- huangserva 自建两套车体、驾驶舱、车手、头盔、转向和干地胎。仅保留配色与数字图，移除原商标图集及标志几何。地名牌由 huangserva 使用 [DejaVu Sans Bold](https://dejavu-fonts.github.io/License.html) 重新排版，仅用 MONACO、MONTE CARLO 两组文字和红绿底色。提供栅格图和 city/boards.py，不打包字体。带标文字、赞助图、带标定妆照片、原工程的带标模型和含这些内容的影片均不再分发。
- 看台与观众由座位、扫掠轮廓、四肢与服装颜色参数生成，最终人群网格在 city/layers，轻微动作由 ue/wind.py 驱动。无需导入第三方人物。船体、甲板、舷窗、桅杆与泊位由 yachts.py、berths.json 和港区终版网格提供。
- 棕榈、花坛、多肉与草地由 plants.py、gardens.py 和终版网格提供。四株悬铃木原型和灌木来自自建程序植被库，以 Plane1–4 / Shrub 的可编辑网格交付。树皮与叶脉源图见 city/trees，UE 将 PlaneMottle、Rind 和 GrowthB 分配给树皮、枝条和树干，用 Vein 调制树叶颜色，并保留程序风动。
- 天空为自写海岸云层算法 city/rivage.py，结果为 city/tex/T_Rivage.hdr。路面细石法线为自制湿沥青库的程序纹理，海水、金属与涂层含程序细节。无外购天空、角色或游艇模型。
- 片名使用 [Noto Serif CJK Bold](https://github.com/notofonts/noto-cjk/tree/main/Serif)（SIL OFL 1.1）和 [DejaVu Serif](https://dejavu-fonts.github.io/License.html)（Bitstream Vera 许可与 DejaVu 增补条款）。包内保存栅格片名，按需安装系统字体以重绘。原广告字库不再需要。
- UE 编辑器、运行时、模板、基础球体、插件、着色器、编译缓存及旧工程打包资产不随包再分发。由安装的 [Unreal Engine](https://www.unrealengine.com/eula/unreal) 提供。原天幕已用 Python 新建材质取代。Blender、字体、Python 库和 FFmpeg 均为独立依赖。

## Poly Haven

以下九项 [素材许可均为 CC0](https://polyhaven.com/license)。包里给出实际加工过的基础色、法线、粗糙度或遮罩，保留原始成分的 CC0。网站预览图与网站文字不在包内。

| 原素材 | 作者 | 用途 |
|---|---|---|
| [Asphalt Track](https://polyhaven.com/a/asphalt_track) | Dimitrios Savva | 路面与边缘 |
| [Leafy Grass](https://polyhaven.com/a/leafy_grass) | Charlotte Baglioni | 草坪 |
| [Metal Plate 02](https://polyhaven.com/a/metal_plate_02) | Rob Tuytel | 金属 |
| [Yellow Plaster](https://polyhaven.com/a/yellow_plaster) | Rob Tuytel | 暖墙 |
| [White Plaster 02](https://polyhaven.com/a/white_plaster_02) | Rob Tuytel | 酒店、石面和隧道 |
| [Roof Slates 02](https://polyhaven.com/a/roof_slates_02) | Rob Tuytel | 板岩屋顶 |
| [Farm Soil](https://polyhaven.com/a/farm_soil) | Amal Kumar | 花土 |
| [Japanese Sycamore](https://polyhaven.com/a/japanese_sycamore) | Charlotte Baglioni | 斑驳树皮 |
| [Bark Platanus](https://polyhaven.com/a/bark_platanus) | Dimitrios Savva | 树皮细节 |

## Freesound

下列六份 MP3 按各自页面的 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) 随包提供。文件名是录音编号。用作拟音设计，不代表 2006 年两车的独立现场录音。

| 页面及作者 | 用途 |
|---|---|
| [181187 · Ears68](https://freesound.org/people/Ears68/sounds/181187/) | 2012 年 V8 起步与加速 |
| [150337 · Ears68](https://freesound.org/people/Ears68/sounds/150337/) | 墨尔本练习赛掠过声 |
| [150338 · Ears68](https://freesound.org/people/Ears68/sounds/150338/) | 墨尔本站重发车声 |
| [128611 · Heigh-hoo](https://freesound.org/people/Heigh-hoo/sounds/128611/) | 富士赛道 GT 赛车，追车层 |
| [254130 · clif_creates](https://freesound.org/people/clif_creates/sounds/254130/) | 港口水波和船声 |
| [348978 · Kinoton](https://freesound.org/people/Kinoton/sounds/348978/) | 球场欢呼，远处观众层 |

audio/stems/01 至 05 依次为 5 号车、1 号车、路肩、掠过气流、环境。audio/effects.wav 是实际使用的 36 秒现场声轨。以上创意编排、合成及混音由 huangserva 完成。

## AI 配乐与含乐母带 / AI score

原片配乐 C2 由 Google Lyria 4 API 生成，原始输出含 SynthID。[Gemini API 附加条款](https://ai.google.dev/gemini-api/terms#use-generated) 说明 Google 不主张对生成内容的所有权，并要求使用者承担责任。[Google API 条款第 5 条](https://developers.google.com/terms) 对内容的分发与再许可另有限制和例外。现有资料无法确认可把该录音向所有接收者开放再分发或按 CC BY 再许可。

因此分别保留在原制作环境的有 C2 原始生成文件、截取整形后的 36 秒音乐、带隧道自动化的音乐分轨、含乐的 C2v3 WAV 与 AAC，以及含乐影片。它们均含同一段权利尚未确认的音乐。本包提供[原创提示词和剪点表](audio/score.md)、实际干声分轨、混音与自动化代码，可代入有权使用的音乐。This is a clearance hold, not a finding that the original film was unlawful.

## 制作输入与纹理

- `city/trees/GrowthB.png` 由 `city/production/trees/wood.py` 生成，`Vein.png` 来自同目录的 `veins.py`（lamina.png）。两张均为 huangserva 程序纹理，CC BY 4.0。PlaneMottle.jpg 与 japanese_sycamore_Displacement_4k.jpg 来自上表 Japanese Sycamore，Rind.jpg 与 bark_platanus_Displacement_2k.jpg 来自 Bark Platanus，四张均为原始 CC0 输入。逐贴图见 [INDEX.tsv](city/production/INDEX.tsv)。
- 从 film 目录运行 `mkdir -p build/sky && (cd build/sky && python ../../city/rivage.py)`，生成 `build/sky/T_Rivage.hdr`，原图在 `city/tex/`。请先安装 requirements.txt 中的依赖。
- ODbL 覆盖 OSM 衍生地理记录，含图层、坐标表与修形输入中的此类记录。取自 DEM 的高程另保留上文声明。程序建模的树木、观众、独立零件、花草网格、材质和镜头创作参数按 CC BY 4.0 使用。含多种成分的文件按具体成分分别适用，见 [地图范围](odbl/LICENSE.md)。这也适用于生产脚本重新生成的数据。
