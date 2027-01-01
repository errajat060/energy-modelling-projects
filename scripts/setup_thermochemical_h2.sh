#!/usr/bin/env bash
# Calculates TC-01 to TC-04, draws the figure and checks the numbers with every program on this computer.
# Works on macOS and Linux. Another Python: PY=/path/to/python scripts/setup_thermochemical_h2.sh
# Ends with an error if one comparison fails. A missing program is SKIP, never PASS.
set -euo pipefail
cd "$(dirname "$0")/.."
study=studies/tc01-tc04
if [ -z "${PY:-}" ]; then
  for p in "$HOME/anaconda3/bin/python" "$HOME/opt/anaconda3/bin/python" "$(command -v python3)"; do [ -x "$p" ] && PY="$p" && break; done
fi
# GAMS, MATLAB and COMSOL are often installed on a Mac without being in the search path
for d in /Library/Frameworks/GAMS.framework/Versions/Current/Resources /Applications/MATLAB_R20*.app/bin /Applications/COMSOL*/Multiphysics/bin; do [ -d "$d" ] && PATH="$PATH:$d"; done
export PATH
"$PY" "$study/models.py" && echo "[Python] results written"
"$PY" "$study/figure.py" && echo "[Python] figure written"
(cd "$study" && "$PY" check.py)
mph="$study/models/comsol/mh_purification_compression.mph"
if [ ! -f "$mph" ]; then
  echo "[COMSOL] no solved model yet, see $study/models/comsol/README.md"
elif command -v comsol >/dev/null; then
  comsol batch -inputfile "$mph" -outputfile "${mph%.mph}_solved.mph"
else
  echo "[COMSOL] model found, but the program comsol was not found"
fi
