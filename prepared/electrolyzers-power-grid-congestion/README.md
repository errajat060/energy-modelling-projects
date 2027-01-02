# Where should electrolyzers stand if a power line is full?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/electrolyzers-power-grid-congestion/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/electrolyzers-power-grid-congestion/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](model.py)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](model.py)
[![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](model.py)
[![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](gams/model.gms)
[![CPLEX](https://img.shields.io/badge/solver-CPLEX-052FAD)](check.py)
[![HiGHS](https://img.shields.io/badge/solver-HiGHS-2e7d32)](check.py)
[![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](matlab/check.m)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py)
[![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)](tests/test_model.py)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](.github/workflows/tests.yml)

The south of Italy makes more and more wind and solar power, but the lines to the north are limited. Electrolyzers could use the power that gets stuck. Does it matter on which side of the full line they stand? The model follows all 8,760 hours of 2025.

**Answer:** Yes, only the south helps. With twice the wind and solar plants of 2023, 3.7 TWh per year get stuck, and **500 MW of electrolyzers in the south run 1,435 full hours on this power. North of the line they get none.**

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-3/#c14) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-3/de/#c14) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-3/it/#c14) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-3/pa/#c14)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Plants compared with 2023 | Wind and solar plants | Power that gets stuck | Full hours of 500 MW in the south |
|---|---:|---:|---:|
| 1 times | 9 GW | 0.0 TWh | 1 |
| 2 times | 18 GW | 3.7 TWh | 1,435 |
| 2.5 times | 23 GW | 7.6 TWh | 2,068 |
| 3 times | 27 GW | 12.5 TWh | 2,705 |
| 4 times | 36 GW | 24.2 TWh | 3,824 |

For 2,000 full hours, the plants must grow to 2.45 times the level of 2023. A planned link with 600 MW lowers the stuck power from 3.7 to 2.8 TWh.

**Skills shown here:** power grid with two zones, calibration with real data, linear programming in GAMS.

## How the model works

1. Wind and sun of 2025 are turned into power. Two factors make sure that the plants reach their real full hours of 2023.
2. In every hour, the south uses its own power first. The line takes the next 4,000 MW, and the rest gets stuck.
3. GAMS solves two weeks as a linear program with both regions and lets the electrolyzers stand in the south or in the north.

Every assumed value is marked with BOUND in [model.py](model.py).

## Run it

```sh
python -m pip install -r requirements.txt
python model.py
python check.py
python -m pytest -q
```

Try your own values:

```sh
python model.py --growth 2.2 --mw 800 --line 4600
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 10 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 2 |
| GAMS HiGHS | 2 |
| GNU Octave | 6 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Only Puglia, Basilicata and Molise are included. Power from Calabria, batteries and other power plants are left out.
- The wind of one place stands for the whole region, so the peaks are too high.
- The demand follows a simple pattern of day and night.
- With 20 % more or less demand and three times the plants, the electrolyzers run 2,425 or 3,058 hours instead of 2,705.

## Data

- `weather_2025.csv`: wind speed in m/s at 100 m, temperature in degrees Celsius and sun in W/m² near Foggia, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [Limits between the zones for 2028: Terna, in a decree of the ministry (Italian)](https://www.mase.gov.it/portale/documents/d/guest/dm_327_16-10-2026-pdf)
- [Full lines and planned links: Terna (Italian)](https://arera.it/fileadmin/allegati/operatori/pds/25/Esigenze_di_sviluppo_i_nuovi_progetti.pdf)
- [Plants by region: Terna, in a yearbook (Italian)](https://www.regione.vda.it/statistica/pubblicazioni/annuari/annuario2025/SITE/12/12.PDF)
- [Output by region: Terna, in a yearbook (Italian)](https://www.regione.vda.it/statistica/pubblicazioni/annuari/annuario2025/SITE/12/13.PDF)
- [Demand by region: Terna, in a yearbook (Italian)](https://www.regione.vda.it/statistica/pubblicazioni/annuari/annuario2025/SITE/12/18.PDF)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [What does a long hydrogen pipeline through Italy cost, and where do the compressors stand?](https://github.com/errajat060/italy-hydrogen-pipeline-compressors)
- [What does a reserve for the grid cost an electrolyzer?](https://github.com/errajat060/electrolyzer-grid-reserve-cost)
- [One large electrolyzer or many small blocks on wind power?](https://github.com/errajat060/electrolyzer-blocks-wind-following)
- [How much wind does green hydrogen need, matched by the month or by the hour?](https://github.com/errajat060/green-hydrogen-hourly-matching)
- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/electrolyzers-power-grid-congestion/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
