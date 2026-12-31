# SPDX-License-Identifier: MIT
set -euo pipefail
cd "$(dirname "$0")"
export D="$PWD/build" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1
mkdir -p build/{geo,work,logs,frames}
for script in track circuit city worldB;do "${PY:-python3}" "city/$script.py";done
if [[ "${DETAILS:-1}" == 1 ]];then
 for script in square hairpin tunnel barriers gardens spectators yachts;do "${PY:-python3}" "city/$script.py";done
fi
bash cars/build.sh
bash city/export.sh
