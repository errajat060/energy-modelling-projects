# Home page

`python site/build.py` writes `docs/index.html` and `docs/cv/index.html`. Do not edit these files by hand.

`python scripts/sync_repos.py` reads stars, language, last update, description and README summary of each project from GitHub into `src/data/projects.json`. The workflow `deploy.yml` runs both on every push to `main` and every Monday, tests the result and publishes it.

Cloudflare Pages is optional. It starts when the repository has the secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`.

- `prices_2025.csv`: German day-ahead prices for the 8760 hours of 2025 in order, first hour 1 January 2025, 00:00 CET. Source: Bundesnetzagentur, [SMARD.de](https://www.smard.de), licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- `papers.json`: abstract, key results, equations and chart data of each project. The abstracts, equations and charts of the ten papers come from the papers.
- The fonts Inter and JetBrains Mono are in `docs/fonts`, SIL Open Font License. The page loads them from this site, not from Google.
- The charts of the reading panel are in `docs/figures`.
- `cases.py`: the six case studies on the hub, with facts, sources, own calculation and drawing. The projects belong to other companies.
- `simscape.py`: the section with the Simulink and Simscape models in English and German. `python site/simscape.py <folder with the repositories>` copies the pictures again.
- `template.html`: layout, style and script of the page.
- The 33-entry list in `template.html` is a keyboard-accessible disclosure so visitors can open the complete list without taking over the phone screen.
- The interactive energy-system map in `template.html` links each of its five stages to an existing project card; it is a guide, not a live process simulation.
- The cover adds original solidarity and care SVGs beside the existing marks; the brand compacts on narrow phones to keep the navigation usable.
- The English home and all three localized home pages have touch-friendly quick-scroll buttons. The German, Italian and Punjabi price maps also support tap and arrow-key hour inspection.
- The city and carbon-capture illustration in `template.html` uses a 2D canvas; `air3d.js` is retained but is not included on the current page.
- Card narration uses device voices, prefers voices whose names identify them as feminine, and reads at a slower pace. Browser voice gender metadata is inconsistent, so the preference cannot be guaranteed. Punjabi falls back to approximate Devanagari transliteration with a Hindi voice; Doaba pronunciation and accent cannot be guaranteed.
- `cv.html`: the one-page CV, with print styles for A4.
- `icons/`: logos of LinkedIn, GitHub, ResearchGate and ORCID from [Simple Icons](https://simpleicons.org), CC0. The logos are trademarks of their owners. The handshake is from [Lucide](https://lucide.dev), ISC licence, see `icons/lucide-LICENSE.txt`. The other icons are drawn in `build.py`.

## Laptop and phone

Both versions are in the same page, so there is only one address.

- **Laptop (wider than 700 px):** the price map is a landscape drawn with WebGL 2. The height of each bar is the price. Without WebGL, or if the visitor prefers less motion, the flat map is shown.
- **Phone:** the year builds up while you scroll, project cards are swiped sideways, and the menu is at the bottom.
- **Opening:** the bars rise from the middle outwards, glow and cool down to their real colours. It plays once and is off for visitors who prefer less motion.

## Check the site

`python scripts/audit_site.py` looks for broken links inside the site, missing notes and pages that are too wide for a phone. With `--online` it also opens the outside links.
