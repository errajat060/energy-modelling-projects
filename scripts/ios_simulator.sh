#!/usr/bin/env bash
# Starts the built app in an iPhone simulator, opens some pages, takes a picture of each one and stops if the app closes or a page reports an error.
# Run on a Mac: bash scripts/ios_simulator.sh path/to/App.app
set -eu
app=$1; id=io.github.errajat060.h2hub; mkdir -p shots
phone=$(xcrun simctl list devices available -j | python3 -c '
import json, sys
found = [d for runtime, ds in sorted(json.load(sys.stdin)["devices"].items()) if "iOS" in runtime for d in ds if d["name"].startswith("iPhone")]
best = ([d for d in found if d["name"].endswith("Pro")] or found)[-1]
print(best["udid"], best["name"])')
echo "Simulator: ${phone#* }"; phone=${phone%% *}
xcrun simctl boot "$phone" 2>/dev/null || true
xcrun simctl bootstatus "$phone" -b >/dev/null
bad=0
for page in index.html hub/index.html company-questions-7/index.html de/index.html pa/index.html cv/index.html; do
  name=$(echo "${page%/index.html}" | tr '/' '-'); name=${name%.html}
  # the app starts on this page; only the copy for the simulator is changed
  python3 - "$app/capacitor.config.json" "$page" <<'P'
import json, sys
c = json.load(open(sys.argv[1])); c.setdefault("server", {})["appStartPath"] = sys.argv[2]; json.dump(c, open(sys.argv[1], "w"))
P
  xcrun simctl terminate "$phone" $id 2>/dev/null || true
  xcrun simctl install "$phone" "$app"
  xcrun simctl launch --console-pty "$phone" $id > "shots/$name.log" 2>&1 &
  sleep 14
  xcrun simctl io "$phone" screenshot "shots/$name.png" >/dev/null 2>&1
  if ! xcrun simctl spawn "$phone" launchctl list | grep -q "$id"; then echo "FAIL $name: the app closed"; bad=1
  elif grep -qiE '\[error\]|JS Eval error|startup error|WebView failed' "shots/$name.log"; then echo "FAIL $name:"; grep -iE '\[error\]|JS Eval error|startup error|WebView failed' "shots/$name.log" | head -5; bad=1
  else echo "ok   $name"; fi
done
exit $bad
