# 城市精修与植被制作原件

[逐层对照表](INDEX.tsv) 列出 95 个多边形层、4 个接地面和 95 张场景与树木贴图。表内路径以 film 为起点，脚本名相对本目录。只想按电影机位出图时，直接按 [film 指南](../../README.md) 操作。这里的脚本用于修改制作过程，普通导出以包内 NPZ 为准。

制作时有些脚本会截取其他脚本的一段源码再执行。保留了这些依赖，调整了读写路径、地名牌和输出范围。历史中间件相互覆盖，单独试一个分支时请新建工作区，不要格式化脚本或在包内就地运行。脚本会读写 pickle，只读自己刚生成的中间件。重做表中未比对的层时，人工筛选、随机数顺序、地名牌替换或软件版本可能影响结果。

## 准备与小规模试跑

在 Linux Bash 进入 film，按主指南激活 Python 环境。安装 requirements.txt 的依赖。D 指向一个新建的临时工作区。每项以单独 Python 进程运行，保留当前工作目录和环境变量。

```bash
export FILM="$PWD" D="$PWD/build/recipes"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p "$FILM/build"
mkdir "$D" && cp -R "$FILM/city/production" "$D/production"
cp "$FILM/city/"{boards.py,stands.json,berths.json} "$D/"
cd "$D/production"
mkdir -p "$D"/{geo,work,layers} checks
cp inputs/{trees,initial-treesF}.json .
echo '{}' > "$D/geo/extra.json"
echo '{}' > "$D/geo/pbr.json"
python track.py
python walkG.py
python streetV.py
python supportRiv3.py U
python pack_layer.py TrottoirG LintelV PrintGV BelvedereU
```

查看 `$D/layers`。以 TrottoirG 为例，逐数组检查顶点、索引、面长、材质编号、槽名和可选 UV。比对时不要用 ZIP 容器的时间戳判断几何差异。

```bash
python - <<'PY'
import os, numpy as np
from pathlib import Path
k = 'TrottoirG.npz'
a = np.load(Path(os.environ['D'])/'layers'/k)
b = np.load(Path(os.environ['FILM'])/'city/layers'/k)
assert set(a.files) == set(b.files)
for field in a.files:
    print(field, np.array_equal(a[field], b[field]))
PY
```

同样可单跑 turnG、tailN、fillY、planted、finalbed、canari、rev2assets、commonG、fixBeds，再依次跑 tribuneR、trimStand。再运行 finalHbed、regatta、safeFront、hotelC、printF、casinoG、capG。加上示例，这组共 26 层全部数组相同，名称见表。没有 CornicheH 时 tribuneR 仅写 RakeFinal。对照表里的“基础准备后可单跑”指完成上面的准备直至 track.py，仍需包内 Python 模块和输入文件。

## 城市基底的两版中心线

仅在重做城市基底时执行以下步骤。接续上面的准备，在 `$D/production` 运行。建筑和地形使用早期中心线，路面与后续工程使用当前中心线。因几个模块会导入 track，早期脚本只在新建的独立副本中改名，供 track → circuit → city → worldB 四步使用。

```bash
(
  set -e
  base="$D/city-base"
  mkdir "$base"
  mkdir "$base/geo"
  cp -R "$FILM/city/production" "$base/production"
  cp "$base/production/track_city.py" "$base/production/track.py"
  (
    export D="$base"
    cd "$D/production"
    for step in track circuit city worldB; do python "$step.py"; done
  )
  cp "$base"/{terrain.npz,buildings.json} "$D/"
  cp "$base"/geo/{Earth,TerraB,District0,District1,District2}.pkl "$D/geo/"
  for step in track circuit hist riviere; do python "$step.py"; done
)
```

不要复制早期的 track.npz 或 CTrack 网格。上段已完成下表的基底工序。制作脚本复跑共比对了 90 层，其中 88 层全部数组一致。CapJ 有少量面和墙色差异，RoadE2P 的贴图坐标有偏移，详见对照表。其余 9 层为 5 个树木和灌木层、4 个 UE 回读层。贴图对照表汇总了 86 张场景图和 2 张树木图的逐像素验证。

## 分支顺序

下表每个名字表示 `python 名字.py`，带参数时把参数放在 .py 后。按需完成依赖分支。脚本在同一工作区共享 geo 和 work，有的只作为模板或模块被读取。track 通过 osmbase 读 PBF 和 DEM，geo、commonG 提供建模函数。placenames 从上一级 boards 读取地名。立面不再挤出原文字，赛道面板由导出器分配红绿两张地名牌。

| 工序 | 文件顺序和运行条件 |
|---|---|
| 基底 | 按上方命令在独立副本用 track_city.py 跑 track → circuit → city → worldB，再在主工作区用 track.py 跑 track → circuit → hist → riviere。hist 从 TerraB 和 District0–2 切出历史岸线范围，保留 H 前缀中间件。 |
| 路面基础 | roadC TrackSteel（读 bolts）→ slope → balcon。将 `$D/geo/TrackSlope.pkl` 复制成同目录 TrackHB.pkl。未找到独立的改名脚本，制作存档两者的顶点、面与槽内容相同。tubeE 读取 CTrack4900，写 TubeRoad。 |
| 四区路面 | pavementE C H T P → rubberF C H T P。逐区运行 `python maskG.py C`，把 C 依次换成 H、T、P。执行 `python -c "from commonG import rmesh; [rmesh(k) for k in 'CHTP']"`，再运行 zebra2。breakwater 还需要港口的 Harbour2。 |
| 场景材质 | pbr → maskD、stone → `python -c "from commonG import paint; paint()"`。另可独立运行 roof、signC、tubeD、lawn、texture、patina。patina 使用 inputs/palette.json 的原始颜色。桶瓦图由 jettyH 末段生成。roof 的原始调用行没有找到，沿用 pbr.scan 并从终图恢复颜色、强度、法线和粗糙度参数。三图像素一致。 |
| 广场 | place（PalmK）、hotelC（导入 casinoC）、printF（读取 place、finalmeet、finalbed）、casinoG（执行 dialE）→ capG → neutralWing。canari、finalbed、walkG、turnG 可独立生成局部。 |
| 酒店 | 完成基底和路面基础，再运行 fairD → rebed → hotel_source → fairE2 → lastH → apronF（需 stone）→ hotelG → commonG → polishH → planterH → suiteL → shore。hotel_source 是生成 FairF 的早期同名脚本，facelift 负责后续街景。shore 恢复 RivageL 到 RivageM 的 7,240 个顶点坐标，末次改点脚本未找到。只可对同一顶点序列使用。 |
| 花坛 | 先备好 H 区 TarmacEGH、planterH，再运行 refineH。它从 planterH 生成 generated_bed.py 并执行。bedJ 是保存下来的原始片段，供 finalHbed、fillY、planted、rev2assets、fixBeds、coveFix 等读取，不能直接运行。 |
| 海岸及港口 | 基底后运行 coast → terracesD，另跑 portD、esplanadeD。接着 rivesE → harborF → tribuneG → quayG → jettyH → quayJ → dockK。jettyH 和 quayJ 从 scrimG 抽取桅杆结构。art2 还需 capG，之后 breakwater → portB2 → safetyQuay。再运行 tribuneR → trimStand。regatta 读 quayLink 的帐篷和车辆片段。 |
| 隧道及连接街景 | tubeE、terracesD、portD 完成后运行 tunnelE2 → tunnelG → coastFix。streetV → tailN → facelift（还需 SortieG 和 CapMartin）→ bore、coveFix。coveFix 另写 RoadECove，归档的 RoadEGT 保留 rmesh 输出。moreM 是 tailN 的模板处理器，产物另写 generated_tail.py。再运行 zinguerie → zincCorner，lointain 单独读取 RimN。 |
| 山坡 | facelift → bankBase → escalier → stoneApron（需 RoadEGH）→ bankGarden → villaFinish（先跑 planted）→ shadeSlope。rearStone 用 buildings.json。fastWall、supportRiv3 U 可单跑。 |
| 观众和终调 | 分别运行 fillRows 11、fillRows 12、fillRows 13，之后 safeRed、dressRows 11、dressRows 13、summerHair。safeFront 与 safetyQuay 分别使用近景筛选相机。inputs 的 JSON 只保留所需相机轨道与树位，counts 两表保存观众顺序和分组。garde 读 Canari 与 RoadE2C，lastFix 读 Canari、Palace2 和 RivageM。 |

普通多边形结果由 pack_layer 读取同名 pickle 和可选 UV，再写入 layers。要试用生成的层，在另一份工程中替换同名 NPZ，然后运行 city/export.sh。接地数据另走 UE5。先将四区 RoadEGC、RoadEGH、RoadEGT、RoadEGP 打包，在工作区复制 `cp "$FILM/city/export.py" "$D/"`，再运行 `blender -b --factory-startup -P "$D/export.py" -- RoadEGC RoadEGH RoadEGT RoadEGP`。在独立 UE 工程按 film 的静态网格导入设置加载到 /Game/MC/Geo，确保进程继承 D，用 UE Python 运行 readback.py 导出 LOD0 FBX。回到工作区 production 运行 `blender -b --factory-startup -P getlod.py`，生成四个含 v、a 的接地 NPZ。已附的 odbl 接地层可直接使用。

## 悬铃木和灌木

使用 Blender 5.0.1。以下命令接续准备步骤，在工作区运行。graft 处理四株树，graft2 以同一份备份重做第一株。shrubs 复用场景布置，从树篱筛选枝叶，finish_shrubs 检查本地化后的 186 个对象。

```bash
cd "$D/production/trees"
mkdir -p scans FBX work/v5
cp "$FILM/city/trees/PlaneMottle.jpg" scans/japanese_sycamore_Diffuse_4k.jpg
cp "$FILM/city/trees/Rind.jpg" scans/bark_platanus_Diffuse_2k.jpg
cp "$FILM/city/trees/"*Displacement*.jpg scans/
python veins.py
python wood.py
run_tree_step() { blender -b --factory-startup --python-exit-code 2 -P "$@"; }
run_tree_step plane.py -- 0 1 2 3
run_tree_step finish.py
run_tree_step extend.py
cp A{1,2,3,4}.blend work/v5/
run_tree_step graft.py
run_tree_step graft2.py
run_tree_step orchard.py
run_tree_step shrubs.py -- row 1 1000 600 cpu site
run_tree_step finish_shrubs.py
blender -b PlaneGrove.blend --python-exit-code 2 -P extract.py
blender -b Shrubs.blend --python-exit-code 2 -P extract.py
```

输出位于 trees/layers。叶脉 lamina.png 对应 Vein.png。程序树皮 FBX/GrowthB.png 对应同名贴图。这两张已逐像素验证。完整树木 Blender 链和 UE 回读没有在本次脚本整理后重跑。

## English notes

[INDEX.tsv](INDEX.tsv) maps 99 layers and 95 textures to their last producers and inputs. Follow the preparation block from film, then run the relevant rows above in order. Each bare name means a separate Python invocation with a .py suffix. Keep the working directory at the copied production folder except for the trees section. Source fragments are read by other scripts, so preserve formatting. Use only trusted local pickle intermediates. The normal film export consumes 95 final meshes. The other four layers come from UE5 LOD0 readback. The recovered roof call matches all three textures pixel for pixel. The shoreline patch preserves the last 7,240 vertex edits in original order. For the city base, run the second Bash block from the copied production directory. Use track_city.py as track.py only in the separate city-base copy for track → circuit → city → worldB. Transfer only the listed terrain, building data and meshes. Use the current track.py for the road and all later steps. Of 90 layers compared across runs, 88 matched in every array. CapJ has small face and wall color differences. RoadE2P has a UV offset along the track. The full manual chain has not been tested end to end.
