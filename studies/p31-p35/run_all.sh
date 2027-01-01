#!/usr/bin/env bash
# Calculates P31 to P35, checks them with every solver on this computer and draws the figure. Works on macOS and Linux.
# Use another Python with: PY=/path/to/python ./run_all.sh     The script ends with an error if one comparison fails.
set -euo pipefail
cd "$(dirname "$0")"
if [ -z "${PY:-}" ]; then
  for p in "$HOME/anaconda3/bin/python" "$HOME/opt/anaconda3/bin/python" "$(command -v python3)"; do [ -x "$p" ] && PY="$p" && break; done
fi
# GAMS and MATLAB are often installed on a Mac without being in the search path
for d in /Library/Frameworks/GAMS.framework/Versions/Current/Resources /Applications/MATLAB_R20*.app/bin; do [ -d "$d" ] && PATH="$PATH:$d"; done
export PATH
"$PY" models.py > /dev/null && echo "models.py  done"
"$PY" figure.py && echo "figure.py  done"
"$PY" check.py
