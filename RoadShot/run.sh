#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Linux. The default path uses only Python, Blender and shell utilities.
set -euo pipefail
usage() {
    echo 'bash run.sh [--renderer blender|ue5] [--engine cycles|eevee] [--frames N|N:M] [--width W] [--samples N] NEW_DIR [CSV [SHOT [STUDIO]]]'
}
renderer=blender
engine=cycles
frames=1008
width=960
samples=16
custom=0
while [[ $# -gt 0 ]]; do
    case $1 in
        --renderer) renderer=${2:?missing renderer} ;;
        --engine)
            case ${2-} in
                cycles|eevee) engine=$2; custom=1 ;;
                *) echo 'Invalid or missing --engine. Choose cycles or eevee.' >&2; exit 2 ;;
            esac ;;
        --frames) frames=${2:?missing frames}; custom=1 ;;
        --width) width=${2:?missing width}; custom=1 ;;
        --samples) samples=${2:?missing samples}; custom=1 ;;
        -h|--help) usage; exit 0 ;;
        --) shift; break ;;
        -*) usage >&2; exit 2 ;;
        *) break ;;
    esac
    shift 2
done
for arg in "${@:2}"; do
    if [[ $arg == --* || $arg == -h ]]; then
        echo "选项 $arg 必须写在输出目录之前，例如 bash run.sh --frames 1020 ../single" >&2
        exit 2
    fi
done
[[ $# -ge 1 && $# -le 4 ]] || { usage >&2; exit 2; }
[[ "$(uname -s)" == Linux ]] || { echo 'Requires Linux' >&2; exit 2; }
dir=$(cd "$(dirname "$0")" && pwd -P)
[[ ! -L "$1" ]] || { echo 'Refusing output symlink' >&2; exit 2; }
LOOP_RUN=$(realpath -m -- "$1")
export LOOP_RUN
BLENDER_BIN=$(command -v "${BLENDER_BIN:-blender}") || { echo 'Set BLENDER_BIN or put blender on PATH' >&2; exit 2; }
# Preserve the executable name for launchers that dispatch by symlink.
[[ $BLENDER_BIN == /* ]] || BLENDER_BIN="$PWD/$BLENDER_BIN"
[[ -x "$BLENDER_BIN" ]] || { echo 'Check BLENDER_BIN' >&2; exit 2; }
case $renderer in
    blender)
        [[ $frames =~ ^[0-9]{3,4}(:[0-9]{3,4})?$ && $width =~ ^[0-9]{2,4}$ && $samples =~ ^[0-9]{1,4}$ ]] || { usage >&2; exit 2; }
        first=$((10#${frames%%:*}))
        last=$((10#${frames##*:}))
        (( first >= 998 && last <= 1101 && first <= last && 10#$width >= 64 &&
           10#$width <= 7680 && 10#$width % 32 == 0 && 10#$samples >= 1 &&
           10#$samples <= 4096 )) || { echo 'Check frame range, width and samples' >&2; exit 2; }
        ;;
    ue5)
        (( custom == 0 )) || { echo 'UE5 uses fixed MRQ settings, omit Blender options' >&2; exit 2; }
        : "${UE_EDITOR:?set UE_EDITOR to the UnrealEditor binary}"
        : "${GPU_LOCK:?set GPU_LOCK to the existing local GPU queue lock}"
        [[ "$LOOP_RUN" != *" "* && "$dir" != *" "* ]] || { echo 'Use space-free UE paths' >&2; exit 2; }
        [[ -x "$UE_EDITOR" ]] || { echo 'Check UE_EDITOR' >&2; exit 2; }
        ;;
    *) usage >&2; exit 2 ;;
esac
input_file() {
    if [[ ! -f "$2" || ! -r "$2" ]]; then
        printf '%s文件不存在或不可读  %s\n' "$1" "$2" >&2
        exit 2
    fi
    realpath -e -- "$2"
}
route=$(input_file 路线 "${2:-$dir/route.csv}")
shot=$(input_file 镜头 "${3:-$dir/shot.json}")
base=road
if [[ $# == 4 ]]; then
    profile=$(input_file 放样 "$4")
    : "${STUDIO_PY:?set STUDIO_PY to an absolute path to the Python venv executable}"
    [[ "$STUDIO_PY" = /* && -x "$STUDIO_PY" ]] || { echo 'Check STUDIO_PY' >&2; exit 2; }
    base=base
fi
# Check the actual binary (including dynamic loader errors) before mkdir.
version_text=$(CUDA_VISIBLE_DEVICES="" nice -n 19 "$BLENDER_BIN" --version 2>&1) || {
    rc=$?
    echo "Blender 启动失败（退出码 $rc），请检查可执行文件和系统图形库。版本检查输出如下" >&2
    printf '%s\n' "$version_text" | tail -30 >&2
    exit "$rc"
}
if [[ $version_text =~ Blender[[:space:]]+(([0-9]+)\.([0-9]+)\.([0-9]+)) ]]; then
    version=${BASH_REMATCH[1]}
    major=$((10#${BASH_REMATCH[2]}))
    minor=$((10#${BASH_REMATCH[3]}))
    patch=$((10#${BASH_REMATCH[4]}))
else
    echo "无法识别 Blender 版本，请检查 BLENDER_BIN。版本检查输出如下" >&2
    printf '%s\n' "$version_text" | tail -30 >&2
    exit 2
fi
if (( major < 4 || (major == 4 && minor < 2) )); then
    echo "Blender $version 低于实测下限 4.2.0，请升级后再运行。" >&2
    exit 2
elif (( major > 5 || (major == 5 && (minor > 3 || (minor == 3 && patch > 1))) )); then
    echo "提示：Blender $version 高于实测上限 5.3.1，将继续运行，请检查成图。" >&2
fi

run_logged() {
    local log=$1 stage=$2 rc
    shift 2
    nice -n 19 "$@" >>"$log" 2>&1 || {
        rc=$?
        echo "${stage}失败（退出码 $rc），以下为 $PWD/$log 末尾" >&2
        tail -30 "$log" >&2
        exit "$rc"
    }
}

mkdir "$LOOP_RUN"
cd "$LOOP_RUN"
if [[ $renderer == ue5 ]]; then
    mkdir Config Content frames
    cp "$dir/LoopLab.uproject" .
    cp "$dir/DefaultEngine.ini" Config/
fi
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2
run_logged geometry.log 道路生成 python3 -I -B -S "$dir/circuit.py" "$route" "$shot" "$base"
run_logged geometry.log 运动计算 python3 -I -B -S "$dir/motion.py" "$base/surface.json" "$shot" "$base/shot04.json"
if [[ $base == base ]]; then
    cp "$profile" studio.json
    run_logged geometry.log 放样计算 "$STUDIO_PY" -I -B "$dir/production.py" base "$shot" studio.json road
fi
run_logged geometry.log 运动校验 python3 -I -B -S "$dir/verify.py" road/shot04.json
cat geometry.log
CUDA_VISIBLE_DEVICES="" BLENDER_USER_CONFIG="$PWD/blender-config" run_logged model.log 车辆建模 "$BLENDER_BIN" \
    -b -noaudio --factory-startup -t 2 --python-exit-code 2 -P "$dir/cars.py" -- "$PWD/models"
if [[ $renderer == blender ]]; then
    if [[ $engine == eevee ]]; then
        backend=()
        "$BLENDER_BIN" --help 2>/dev/null | grep -A1 -- '^--gpu-backend' | grep "'vulkan'" >/dev/null && backend=(--gpu-backend vulkan)
        # Background GPU access needs explicit initialization where supported.
        device_probe='
try:
    import gpu
    if hasattr(gpu, "init"):
        gpu.init()
    backend = gpu.platform.backend_type_get()
    renderer = gpu.platform.renderer_get()
    if not backend or backend in ("NONE", "UNKNOWN") or not renderer or renderer == "UNKNOWN":
        raise RuntimeError(f"backend={backend!r}, renderer={renderer!r}")
    print("GRAPHICS_DEVICE", backend, renderer, flush=True)
except Exception as exc:
    print("GRAPHICS_DEVICE unavailable", type(exc).__name__, str(exc), flush=True)
'
        BLENDER_USER_CONFIG="$PWD/blender-config" run_logged render.log 出图 "$BLENDER_BIN" \
            -b -noaudio --factory-startup ${backend[@]+"${backend[@]}"} -t 8 --python-exit-code 2 \
            --python-expr "$device_probe" \
            -P "$dir/render_blender.py" -- "$PWD" --frames "$frames" --width "$width" \
            --samples "$samples" --engine eevee
        grep -iE 'GRAPHICS_DEVICE|Vulkan.*device|llvmpipe|EEVEE_OK' render.log || true
    else
        CUDA_VISIBLE_DEVICES="" BLENDER_USER_CONFIG="$PWD/blender-config" run_logged render.log 出图 "$BLENDER_BIN" \
        -b -noaudio --factory-startup -t 8 --python-exit-code 2 -P "$dir/render_blender.py" -- \
        "$PWD" --frames "$frames" --width "$width" --samples "$samples"
    fi
    grep BLENDER_RENDER_DONE render.log
    sha256sum frames/*.png
    exit 0
fi
ue_failure() {
    local log=$1 rc=$2 reason=$3
    echo "UE5 阶段 $log 失败（退出码 $rc），$reason" >&2
    if [[ -r $log ]]; then
        grep -iE 'fatal error|error:|traceback|assertion failed|exception:|LOOP_RENDER_DONE False' "$log" | tail -5 >&2 || :
        echo "以下为 $PWD/$log 末尾 30 行" >&2
        tail -30 "$log" >&2 || :
    else
        echo "无法读取日志 $PWD/$log" >&2
    fi
    exit "$rc"
}
expect_ue() {
    grep -F "$2" "$1" || ue_failure "$1" 1 "未检测到成功标记 $2"
}
launch() {
    local log=$1
    shift
    timeout 900 nice -n 19 "$UE_EDITOR" "$PWD/LoopLab.uproject" \
        "$@" -unattended -nop4 -nosplash -nosound -stdout -FullStdOutLogOutput 9>&- >"$log" 2>&1 || {
        local rc=$?
        if [[ $rc == 124 ]]; then
            ue_failure "$log" "$rc" "编辑器运行超过 900 秒"
        fi
        ue_failure "$log" "$rc" "编辑器异常退出，检查下方错误信息"
    }
}
exec 9>>"$GPU_LOCK"
flock 9
launch place.log -nullrhi -ExecutePythonScript="$dir/place_ue.py"
expect_ue place.log LOOP_STAGE_OK
if grep -q 'Ensure condition failed: UVs.IsValidIndex' place.log; then
    ue_failure place.log 1 'UE rejected the OBJ UV indices'
fi
launch queue.log /Game/LoopLab/S04 -nullrhi -ExecutePythonScript="$dir/queue_ue.py"
expect_ue queue.log REOPEN_OK
expect_ue queue.log LOOP_QUEUE_OK
launch render.log /Game/LoopLab/S04 -RenderOffscreen -ExecCmds="py $dir/render_ue.py"
flock -u 9
expect_ue render.log 'LOOP_RENDER_DONE True'
test -s frames/S04Test.1008.png || ue_failure render.log 1 "输出帧 S04Test.1008.png 缺失或为空"
sha256sum frames/S04Test.1008.png
