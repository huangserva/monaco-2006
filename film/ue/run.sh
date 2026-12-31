# SPDX-License-Identifier: MIT
set -euo pipefail
cd "$(dirname "$0")"/..
export S="$PWD/ue" D="$PWD/build"
: "${UE:?Set UE to the full path of UnrealEditor}"
mkdir -p "$D"/{project/Content,project/Config,logs,zen,user,cache,frames,home}
cp "$S/Monaco.uproject" "$D/project/"
cp "$S/DefaultEngine.ini" "$D/project/Config/"
export XDG_CACHE_HOME=$D/cache HOME="${FILM_HOME:-$D/home}"
export XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
export DISPLAY="${DISPLAY:-:0}"
args=("$D/project/Monaco.uproject" "-ZenDataPath=$D/zen" "-UserDir=$D/user" -unattended -nosplash -nosound -NoLoadingScreen -NoCrashDialog -NoCrashReportClient -ini:EditorPerProjectUserSettings:[/Script/ModelContextProtocol.ModelContextProtocolSettings]:bAutoStartServer=False -ini:EditorSettings:[/Script/UnrealEd.AnalyticsPrivacySettings]:bSendUsageData=False -NoAnalytics -NoEditorAnalytics -NoTelemetry -NoSendAnalytics -DisableAllInterchangeDebugLogs -notraceserver -notracethreading -DisablePlugins=ModelContextProtocol,RemoteControl,RemoteControlWebInterface,AnalyticsET -corelimit=7 -stdout -FullStdOutLogOutput)
case "$1" in
 setup)
  export TAKES="${2-GPCD01L GPCD02P GPCD03Z GPCD04R GPHD05P GPHD06P GPHD07R GPTD08W GPTD09W GPTD10W GPPD11JF GPPD12U GPPD13V}"
  "$UE" "${args[@]}" -nullrhi "-ExecutePythonScript=$S/setup.py" > "$D/logs/setup.log" 2>&1
  grep FILM_SETUP_COMPLETE "$D/logs/setup.log";;
 render)
  LEVEL=$2
  name=$2${3:-Q}
  test ! -d "$D/frames/$name"
  "$UE" "${args[0]}" "/Game/MC/${LEVEL}" "${args[@]:1}" -game "-MoviePipelineConfig=/Game/MC/Q_$name" -MoviePipelineLocalExecutorClass=/Script/MovieRenderPipelineCore.MoviePipelineInProcessExecutor -RenderOffscreen -windowed -ResX=3840 -ResY=2160 "-ExecCmds=r.SkyAtmosphere.EditorNotifications 0,DisableAllScreenMessages,r.ScreenPercentage 100,r.MipMapLODBias -0.5,r.ToneMapper.Sharpen 0.35" >"$D/logs/run_$name.log" 2>&1
  test -n "$(find "$D/frames/$name" -name '*.png' -print -quit)";;
 *) exit 2;;
esac
