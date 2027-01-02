#!/usr/bin/env bash
# Starts the built app in an iPhone simulator, opens some pages, takes a picture of each one and stops if the app closes or a page reports an error.
# Run on a Mac: bash scripts/ios_simulator.sh path/to/App.app
set -eu
within() { perl -e 'alarm shift; exec @ARGV' "$@"; }   # a step that hangs is stopped after this many seconds
say() { echo "$(date +%T) $*"; }
app=$1; id=io.github.errajat060.h2hub; mkdir -p shots
phone=$(xcrun simctl list devices available -j | python3 -c '
import json, sys
found = [d for runtime, ds in sorted(json.load(sys.stdin)["devices"].items()) if "iOS" in runtime for d in ds if d["name"].startswith("iPhone")]
best = ([d for d in found if d["name"].endswith("Pro")] or found)[-1]
print(best["udid"], best["name"])')
echo "Simulator: ${phone#* }"; phone=${phone%% *}
within 60 xcrun simctl boot "$phone" || true
say "waiting for the simulator"
within 420 xcrun simctl bootstatus "$phone" -b | tail -3 || say "the simulator did not report that it is ready"
check() {   # 0: the page is fine, 1: the app closed or reported an error, 2: no answer from the simulator in time, or the page is still empty
  page=$1; name=$(echo "${page%/index.html}" | tr '/' '-'); name=${name%.html}
  # the app starts on this page; only the copy for the simulator is changed
  python3 - "$app/capacitor.config.json" "$page" <<'P'
import json, sys
c = json.load(open(sys.argv[1])); c.setdefault("server", {})["appStartPath"] = sys.argv[2]; json.dump(c, open(sys.argv[1], "w"))
P
  say "$name: install"; within 20 xcrun simctl terminate "$phone" $id 2>/dev/null || true
  within 150 xcrun simctl install "$phone" "$app" || return 2
  say "$name: start"   # the app closes when the command below ends, so its limit is longer than all checks of one page
  within 200 xcrun simctl launch --console "$phone" $id > "shots/$name.log" 2>&1 < /dev/null &
  sleep 20
  within 60 xcrun simctl io "$phone" screenshot "shots/$name.png" || return 2
  within 60 xcrun simctl spawn "$phone" launchctl list > shots/running.txt || return 2
  # a picture of a loaded page has more than 300 kB, an empty page about 75 kB
  [ "$(wc -c < "shots/$name.png")" -gt 150000 ] || { echo "the page is empty"; return 2; }
  grep -q "$id" shots/running.txt || { echo "the app closed"; return 1; }
  if grep -iE '\[error\]|JS Eval error|startup error|WebView failed' "shots/$name.log"; then return 1; fi
}
bad=0
for page in index.html hub/index.html company-questions-8/index.html de/index.html pa/index.html cv/index.html; do
  result=0; check "$page" || result=$?
  if [ $result = 2 ]; then say "$page: second try"; result=0; check "$page" || result=$?; fi
  case $result in 0) echo "ok   $page";; 1) echo "FAIL $page"; bad=1;; *) echo "FAIL $page: no answer or an empty page, twice"; bad=1;; esac
done
kill $(jobs -p) 2>/dev/null || true
exit $bad
