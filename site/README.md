# Home page

`python site/build.py` writes `docs/index.html`. Do not edit that file by hand.

- `prices_2025.csv`: German day-ahead prices for the 8760 hours of 2025 in order, first hour 1 January 2025, 00:00 CET. Source: Bundesnetzagentur, [SMARD.de](https://www.smard.de), licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- `papers.json`: abstract, key results, equations and chart data of each project. The abstracts, equations and charts of the ten papers come from the papers.
- The fonts Space Grotesk, Inter and JetBrains Mono are in `docs/fonts`, SIL Open Font License. The page loads them from this site, not from Google.
- The charts of the reading panel are in `docs/figures`.
- `template.html`: layout, style and script of the page.
- `icons/`: logos of LinkedIn, GitHub, ResearchGate and ORCID from [Simple Icons](https://simpleicons.org), CC0. The logos are trademarks of their owners. The other icons are drawn in `build.py`.
