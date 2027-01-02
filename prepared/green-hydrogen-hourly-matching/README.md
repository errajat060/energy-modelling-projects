# How much wind does green hydrogen need, matched by the month or by the hour?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/green-hydrogen-hourly-matching/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/green-hydrogen-hourly-matching/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](model.py)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](model.py)
[![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](gams/model.gms)
[![CPLEX](https://img.shields.io/badge/solver-CPLEX-052FAD)](check.py)
[![HiGHS](https://img.shields.io/badge/solver-HiGHS-2e7d32)](check.py)
[![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](matlab/check.m)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py)
[![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)](tests/test_model.py)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](.github/workflows/tests.yml)

In the EU, power for green hydrogen must match wind or sun in every month, and from 2030 in every hour. How much more wind does the hourly rule take? The model uses the wind over the North Sea in all 8,760 hours of 2025.

**Answer:** For 11,000 t per year from a plant with 100 MW, the contract grows from **165 MW to 293 MW of offshore wind**. With the smaller contract, only 9,003 t would count by the hour.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-8/#c38) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-8/de/#c38) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-8/it/#c38) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-8/pa/#c38)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Green hydrogen per year | Match per month | Match per hour |
|---|---:|---:|
| 5,000 t | 75 MW | 75 MW |
| 7,000 t | 105 MW | 105 MW |
| 9,000 t | 135 MW | 165 MW |
| 11,000 t | 165 MW | 293 MW |
| 13,000 t | 204 MW | 652 MW |

Up to about 7,000 t, both rules need the same wind. After that, the calm hours make every further tonne expensive.

**Skills shown here:** EU rules turned into a model, search for the smallest contract, linear programming in GAMS.

## How the model works

1. The wind speed is turned into power with a simple power curve.
2. For each rule, the model counts the power that can be used and finds the smallest contract by halving the interval.
3. GAMS compares both rules for two weeks: the cheapest way to use 15,000 MWh.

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
python model.py --tonnes 8000 --mw 100
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 9 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 2 |
| GAMS HIGHS | 2 |
| GNU Octave | 5 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Wind from one place in one year, through a simple model of a turbine.
- Solar power, a battery or wind farms in other places would lower the need.
- The other EU rules, for example for new wind farms, are left out, and the rule can still change.

## Data

- `wind_2025.csv`: wind speed in m/s at 100 m over the North Sea (54.0 N, 6.5 E), every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0
- `prices_2025.csv`: German day-ahead prices in EUR/MWh, Bundesnetzagentur, SMARD.de, CC BY 4.0. Only used in the two-week comparison

## Sources

- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Rules for green hydrogen: Regulation (EU) 2023/1184](https://eur-lex.europa.eu/eli/reg_del/2023/1184/oj/eng)
- [100 MW in Lingen: bp (German)](https://bp.com/de_de/germany/home/presse/pressemeldungen/pm-2024-12-18-bp-verkuendet-investitionsentscheidung-fuer-projekt-lingen-green-hydrogen.html)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [One large electrolyzer or many small blocks on wind power?](https://github.com/errajat060/electrolyzer-blocks-wind-following)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [Can an offshore wind plant make hydrogen and its own water?](https://github.com/errajat060/offshore-wind-hydrogen-water)
- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/green-hydrogen-hourly-matching/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
