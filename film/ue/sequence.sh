#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
set -euo pipefail
cd "$(dirname "$0")"/..
takes=(GPCD01L GPCD02P GPCD03Z GPCD04R GPHD05P GPHD06P GPHD07R GPTD08W GPTD09W GPTD10W GPPD11JF GPPD12U GPPD13V)
case "${1:-check}" in
 check) takes=(GPCD02P GPHD06P GPTD08W GPPD13V);suffix=Check;;
 all) suffix=Q;;
 *) echo 'Choose check or all' >&2;exit 2;;
esac
bash ue/run.sh setup "${takes[*]}"
for t in "${takes[@]}"; do
 bash ue/run.sh render "$t" "$suffix"
done
