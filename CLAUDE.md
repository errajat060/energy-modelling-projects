# iOS App Build Rules — Hydrogen & Energy Modelling Hub
- Source hub: https://errajat060.github.io/energy-modelling-projects/
- Edit pages in `site/` and build them with `python3 site/build.py`. Never edit `docs/` by hand: GitHub publishes it.
- The app uses `public/`, a copy of `docs/`. `npm run ios` builds the copy and runs `cap sync ios`. Never edit or commit `public/`.
- Code that only the app needs is in `app/` and `scripts/build_app.mjs`. It must not change the website.
- Preserve working-paper labels, no company logos, MIT (code/text), and CC BY 4.0 (SMARD.de / Bundesnetzagentur data).
- Never stage or commit `.env`, API keys, `*.pdf`, or verification/enrollment screenshots. The only exception is the public CV in `docs/cv/`.
- For Apple App Store Guideline 4.2 (Minimum Functionality), keep: bundled local pages and figures (`docs/figures/`, `docs/scenes/`), safe-area padding (`env(safe-area-inset-*)`), native Haptics/Share/Browser plugins, and an offline/retry state.
- If folders `plots/` or `audio/{en,it}/*.mp3` are added, `npm run web` copies them into the app. Use only real recordings.
- Checks: `python3 -m unittest tests/test_*.py` and `python3 scripts/audit_site.py`. Never invent numbers.
