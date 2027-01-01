# iOS App Build Rules — Hydrogen & Energy Modelling Hub
- Source hub: https://errajat060.github.io/energy-modelling-projects/
- Keep `index.html` and `public/index.html` synced.
- Preserve working-paper labels, no company logos, MIT (code/text), and CC BY 4.0 (SMARD.de / Bundesnetzagentur data).
- Never stage or commit `.env`, API keys, `*.pdf`, or verification/enrollment screenshots.
- For Apple App Store Guideline 4.2 (Minimum Functionality), bundle local assets (`plots/`, `audio/{en,it}/*.mp3`), add safe-area padding (`env(safe-area-inset-*)`), native Haptics/Share/Browser plugins, and an offline/retry state.
