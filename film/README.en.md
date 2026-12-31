# Monaco 2006 · Film project

![Casino Square, shot 02](images/square.png)

[中文](README.md) · [Contents and sizes](CONTENTS.md) · [Sources and exceptions](SOURCES.md) · [Licenses](LICENSE.md)

**v1.0.0** This project contains 13 shots totalling 864 frames at 24 fps. The two cars draw on the 2006 Ferrari 248 F1 and Renault R26. The palette, dry tyres and numbers 5 and 1 remain. The bodywork, helmets and trackside panels are debranded. The racing action is choreographed. The city uses modern map data. No endorsement is implied.

| No. 5 | No. 1 |
|---|---|
| ![Red car](images/F05.png) | ![Blue car](images/R01.png) |
| ![Hairpin](images/hairpin.png) | ![Tunnel](images/tunnel.png) |

![Harbour, shot 13](images/harbour.png)

## What you can do

Open cars/models/F05.blend and R01.blend in Blender, keeping the adjacent tex folder. The 25 FBXs include wheels, hubs, suspension links, separate hands and shells, and the mirror shot variant. Python and Blender can regenerate the cars, the 3,337 m circuit and the base city. Export uses 95 finished meshes. Rebuilding the detailed scenery requires separate manual steps. The film cameras, material graphs, light and fog, wind, animated mirror, Sequencer and Movie Render Queue require Unreal Engine. The four examples use a 1080p check render and the finishing grade. The full queue produces 4K PNGs.

Six CC0 field recordings, five final stems and the effects mix are included. The default export uses this effects mix. The original AI score was generated with Google Lyria 4. The score and all masters containing it remain outside this distribution because we have not confirmed redistribution rights. See the [original prompt, tempo and 13-shot cue sheet](audio/score.md). We have made no legal determination. From a repository checkout, [restore the assets](../README.en.md#restore-the-film-assets) first.

## Build on Linux

Use a writable directory on Linux x86-64 with Bash. Reserve at least 100 GiB of additional scratch space for a full run. Install Python 3.12, libsndfile, FFmpeg and ffprobe with libx264, AAC, PCM and ebur128 support. Use Blender 4.2.0 for cars and 5.0.1 for scenery. Adjust the paths below. Verify before rebuilding, which overwrites the car models and checks.

```bash
cd film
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

Studio images go to build. For cars alone run bash cars/build.sh. Cross sections and part generators live in cars/src, suspension anchors and contact samples in cars/rig. To regenerate procedural car textures run python cars/src/surfaces.py followed by python cars/src/compound.py. Transparent number decals are separate.

Python and Blender rebuild the cars and the base geometry of the track and city. The normal export uses the supplied final meshes. For shot edits, trees and textures follow the [manual production sequence](city/production/README.md) and [per-layer inputs and test results](city/production/INDEX.tsv). Four road contact layers also require UE5 readback.

The city scripts build working geometry from the supplied PBF, DEM, seating and berth coordinates. The 95 final mesh layers include shot-specific art direction. The Blender exporter reads those editable NPZs under city/layers and odbl, using vertices, loops, sizes, materials, slots and optional uv. Edit those arrays and run bash city/export.sh to change exported meshes in build/geo. Intermediate procedural builds do not overwrite the authored layers. Four more NPZs hold road contact surfaces. The adapted production sources are separate manual steps. Recovered edits are listed in the index. UE samples the supplied bark and leaf textures. To redraw the MONACO and MONTE CARLO boards, install DejaVu Sans Bold and run `python city/boards.py` before UE setup. The raster boards are included. Do not load untrusted pickle files.

Optionally, python city/materials.py C regenerates facade, planting and square road textures from CC0 inputs in city/maps under build/materials. Omit C to process all four areas.

shots/edit.json gives the cut order, parts, environment and lighting. N includes eight head and tail frames each. Key tracks have another two samples on either side, so index 10 maps to UE frame 1008 and the first used frame. Pilot stores centimetres, Euler degrees and scale. Optics stores focus distance in centimetres and focal length in millimetres. Shot 9 adds Rear. The solver unwraps rotations against the final tracks and applies motion/edits.json, the measured residuals between the numerical solve and final keyframes. Run python motion/solve.py --raw 6 to inspect a single uncorrected solve. Recalculated files go to build/work. UE reads the final JSON in shots. Review and replace those files to use new motion.

## UE and finishing

Install Linux UE 5.9 with Python Editor Script, Editor Scripting Utilities, Sequencer Scripting, Movie Render Queue and the Niagara plugins enabled in Monaco.uproject. Use a Vulkan SM6 GPU and a working graphics session. Casino Square at 1080p peaked at about 12.7 GB of UE VRAM on a 48 GB RTX 4090. Keep at least 16 GB free. A 24 GB card and peak usage at 4K are untested. Check free VRAM with `nvidia-smi` first after `Out of memory on Vulkan` or a segmentation fault. The generated project and cache go under build. Set FILM_HOME on an executable filesystem. Only use the generated project.

```bash
export UE=/opt/UnrealEngine/Engine/Binaries/Linux/UnrealEditor
export FILM_HOME="$(mktemp -d)"
bash ue/sequence.sh check
# For the full movie
bash ue/sequence.sh all
python post/finish.py
```

The four checks select local frames 30, 24, 38 and 47 of shots 02, 06, 08 and 13, zero-based. Look under build/frames and build/logs. A single example uses bash ue/run.sh setup GPCD02P and bash ue/run.sh render GPCD02P Check. Use Q for full resolution. Q uses 64 temporal samples, Check uses 32. Existing assets and maps are reused, frame folders must be new. After input changes use a fresh working directory or move the generated project and outputs aside.

To redraw the supplied title, install Noto Serif CJK Bold and DejaVu Serif, set NOTO and DEJAVU to the font files and run python post/title.py. The finishing script grades the selected Q frames, adds the title and fade, and writes 1080p, 4K and silent 4K MOVs to build/movies. Move previous outputs aside first.

For an optional licensed 36-second, 48 kHz stereo WAV use this alternative final step. The score controls shot gains so new stems will differ.

```bash
python audio/mix.py ../score.wav
MIX="$PWD/build/audio/mix/mix.wav" python post/finish.py
```

Credit huangserva. Map © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), derivative data under [ODbL](odbl/LICENSE.md). Terrain produced using Copernicus WorldDEM-30. Retain the [DEM notices](SOURCES.md#dem).

### Procedural sky

Run from film to write build/sky/T_Rivage.hdr.

```bash
mkdir -p build/sky && (cd build/sky && python ../../city/rivage.py)
```
