# SPDX-License-Identifier: MIT
set -euo pipefail
cd "$(dirname "$0")"/..
export D="$PWD/build"
files=()
for file in city/layers/*.npz odbl/District*.npz odbl/TerraB.npz;do n=$(basename "$file" .npz); files+=("$n"); done
"${CITY_BLENDER:-blender}" -t 4 -b --factory-startup --python-exit-code 2 --python city/export.py -- "${files[@]}"
