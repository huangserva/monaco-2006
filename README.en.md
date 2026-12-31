# Monaco 2006

![Casino Square, car No. 5 ahead of No. 1](film/images/square.png)

[中文](README.md) · [Contents](CONTENTS.md) · [Licenses](LICENSE.md) · [Sources](film/SOURCES.md)

A fictional 13-shot chase in tribute to Schumacher and Alonso in 2006. No video model was used. Every image comes from a 3D scene, and the full project is here.

1. **Modelling**. Codex with GPT Astra 6.3 wrote the Blender scripts that build both cars from scratch.
2. **World**. Casino Square, the hairpin, the tunnel and the harbour join into a 3,337 m Monaco circuit, built from public maps, terrain data and reference photos.
3. **Rendering**. The cars and circuit were imported into UE 5.9 for lighting, cameras and animation. All 13 shots were rendered in native 4K on one RTX 4090.

| Hairpin | Tunnel | Harbour |
|---|---|---|
| ![Hairpin](film/images/hairpin.png) | ![Tunnel](film/images/tunnel.png) | ![Harbour](film/images/harbour.png) |

These four scene images are low-sample previews rendered from the open project. The open project removes car badges, sponsor marks and the score, so they look somewhat different from the published film. The film itself is not in this repository. This project has no authorization from or affiliation with any brand or team.

**Where to start**

- To look at the cars, install Blender, restore the film assets as described below, then open the two models in `film/cars/models/`.
- To shoot your own two-car scene, install Blender and run RoadShot. No extra download is needed.
- To rebuild the film, restore the assets, install UE 5.9 and follow the [film guide](film/README.en.md).

Tested on Linux only.

## Rebuild the 13 film shots in UE5

| No. 5 | No. 1 |
|---|---|
| ![Red car](film/images/F05.png) | ![Blue car](film/images/R01.png) |

[Open the film guide](film/README.en.md). Open the models in Blender, regenerate the cars, base city and 3,337 m circuit with Python and Blender and export the 95 supplied meshes, then use UE 5.9 to assemble, animate and render. The edit uses 864 frames at 24 fps. The finishing pipeline produces 1080p, 4K and silent 4K masters.

The film directory includes debranded meshes, motion, grade, title, five stems and an effects mix. Supply your own engine installation. The AI score and scored masters are left out while we check redistribution permissions. Use our [original Lyria prompt, tempo and edit sheet](film/audio/score.md) to create and mix your own music. See [sources and exceptions](film/SOURCES.md).

Python and Blender rebuild the cars and the base geometry of the track and city. The normal export uses the supplied final meshes. For shot edits, trees and textures follow the [manual production sequence](film/city/production/README.md) and [per-layer inputs and test results](film/city/production/INDEX.tsv). Four road contact layers also require UE5 readback.

### Restore the film assets

RoadShot runs from the repository alone. **If you only have `Monaco-2006-repo.zip`**, check the files present from the repository root. The checksum list also covers 280 files in the asset archive, so a full check would report them missing.

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

This option skips all missing files and only verifies the contents of files present. To run the film project, reserve at least 2.5 GB of free space and use **one** of the commands below from the repository root. Skip installation if you extracted the full `Monaco-2006.zip`.

```bash
python3 fetch_assets.py --url https://github.com/huangserva/monaco-2006/releases/download/v1.0.0/Monaco-2006-assets.zip
python3 fetch_assets.py --archive ../Monaco-2006-assets.zip
```

The Python 3 script checks the attachment size and SHA-256 before extraction, checks each file against SHA256SUMS and stops on local changes. Use a fresh checkout when changing versions.

**After installing the assets or extracting the full archive**, run both checks from the root before rebuilding. Keep the original archive as rebuilding overwrites some files.

```bash
sha256sum -c SHA256SUMS
python3 film/verify.py
```

Map © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), database under [ODbL](film/odbl/LICENSE.md). Terrain produced using Copernicus WorldDEM-30. Retain the [required notices](film/SOURCES.md#dem).

## Blender only: shoot your own two-car scene with RoadShot

RoadShot is a small two-car shot tool taken from the film pipeline. It uses two simplified demo cars by default, so its frames do not look like the film. [Sample render](examples/roadshot.png)

On Linux with Python 3, Bash and standard utilities, install Blender 4.2.0 or later. The default path uses Cycles on the CPU. Put blender on PATH or set BLENDER_BIN to its absolute path. Start in the extracted directory. Use a new output path for each run.

```bash
cd RoadShot
bash run.sh "../双车 试拍"
```

Open `../双车 试拍/frames/S04Test.1008.png`. Edit route.csv and shot.json for your own road, speed, car spacing and camera. Blender also supports frame ranges. The optional UE5 still, map import, lofted cars and video finishing have additional dependencies. See the [RoadShot manual](RoadShot/README.md) and [tool sources](RoadShot/SOURCES.md).

### Optional fast rendering with EEVEE

From RoadShot run `bash run.sh --engine eevee ../preview` or `bash run.sh --engine eevee --frames 1008:1015 --samples 8 ../preview-seq`. The default and `--engine cycles` both use Cycles CPU. Omit this option with UE5.

Use EEVEE for previews. Shadows are lighter and reflections may be noisy. We recommend Cycles for final frames. On a Colab NVIDIA A100, Blender 4.2.0, 4.5.18, 5.0.1 and 5.3.1 all rendered frame 1008 (960 × 540) using the command above. EEVEE tests on the first three versions covered only that frame. The 84-frame EEVEE sequence (1008–1091) was tested only on Blender 5.3.1 with an A100. Median render and write time was 0.317 s per frame, with peak total GPU memory use of about 1.3 GB. EEVEE on 4.0.2 is untested.

We also ran the default Cycles CPU command before and after the backend change. For each of the four versions, both runs exited successfully and frame 1008 matched pixel for pixel.

The script checks `blender --help` and passes `--gpu-backend vulkan` only when Vulkan is supported. On headless Linux, GPU rendering on NVIDIA hardware depends on the driver and the NVIDIA EGL or Vulkan libraries for the selected backend. In our A100 tests, the official Blender 4.2.0 build used its default OpenGL backend with NVIDIA EGL. Blender 4.5.18, 5.0.1 and 5.3.1 used Vulkan. If the required libraries are missing, OpenGL may fall back to slow llvmpipe software rendering.

Check the console or `render.log` in the output directory. Our 5.3.1 run reported `GRAPHICS_DEVICE VULKAN NVIDIA A100-SXM4-80GB`. In background mode, 4.2.0, 4.5.18 and 5.0.1 may be unable to query the device name. Seeing `GRAPHICS_DEVICE unavailable` in this case is normal. Use `nvidia-smi` during rendering to check the Blender process and GPU memory use. llvmpipe indicates CPU rendering. `EEVEE_OK` confirms only the engine and sample count.
