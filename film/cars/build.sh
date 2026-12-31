# SPDX-License-Identifier: MIT
set -eu
cd "$(dirname "$0")"
mkdir -p checks models tex
export CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1
for script in build split mirror; do
 "${BLENDER:-blender}" -b -t 4 --factory-startup --python-exit-code 2 --python src/$script.py
done
