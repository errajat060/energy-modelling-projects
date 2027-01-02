# fresh copy of every new project: commit, clone, clean Python, tests, model and own example, no leftover changes
S=/tmp/claude-0/s/529646054002/scratchpad/b8; rm -rf $S/fresh3; mkdir -p $S/fresh3; cd /home/user/new3
one(){ r=$1; (cd $r; PATH=/home/user/tools/energy/bin:$PATH python -B figure.py; rm -rf __pycache__ tests/__pycache__ .pytest_cache; [ -d .git ] || git init -q -b main; git add -A; git diff --cached --quiet || git commit -q -m "Add the model, its data, checks, tests and results

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Fz5E5G254QQMReaGbnpqXW")
git clone -q $r $S/fresh3/$r; cd $S/fresh3/$r; PY=$S/venv/bin/python; echo "$r $($PY -m pytest -q 2>&1 | tail -1) | $(grep -A2 'Try your own' README.md >/dev/null; c=$(grep -A4 'Try your own' README.md | grep '^python model'); $PY ${c#python } | tr -d '\n ' | cut -c1-230)"; $PY model.py >/dev/null; git diff --stat | tail -1; grep -ohE '\]\(([a-zA-Z./_-]+)\)' README.md | tr -d '](' | tr -d ')' | sort -u | while read f; do [ -e $f ] || echo "  missing $f"; done; }
for r in */; do one ${r%/} & done; wait
