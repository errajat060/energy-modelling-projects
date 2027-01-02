# How much wind power reaches a steady user in the same hour, and does a battery pay off?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/battery-for-steady-wind-power/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/battery-for-steady-wind-power/actions/workflows/tests.yml)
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

A wind farm with 140 MW makes as much power per year as a user with a steady need takes. But the wind does not follow the need. How much of the need does it cover in the same hour, and is a battery worth it? The model uses all 8,760 hours of 2025.

**Answer:** **The wind farm covers 60% of the need in the same hour. A battery for 4 hours raises this to 65%.** Each MWh that the battery adds costs 128 EUR, even if the surplus would be lost otherwise. The mean market price of 2025 was 89 EUR/MWh.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-3/#c13) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-3/de/#c13) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-3/it/#c13) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-3/pa/#c13)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Battery | Need covered | Full cycles per year | Cost per MWh, surplus is lost otherwise | Cost per MWh, surplus could be sold |
|---|---:|---:|---:|---:|
| none | 60% | 0 | no battery | no battery |
| 2 hours, 83 MWh | 63% | 117 | 102 EUR | 175 EUR |
| 4 hours, 166 MWh | 65% | 94 | 128 EUR | 200 EUR |
| 8 hours, 333 MWh | 67% | 73 | 166 EUR | 238 EUR |
| 12 hours, 499 MWh | 69% | 61 | 197 EUR | 269 EUR |
| 24 hours, 998 MWh | 72% | 44 | 275 EUR | 347 EUR |
| 48 hours, 1,996 MWh | 77% | 30 | 396 EUR | 468 EUR |

At half the price, the battery for 4 hours costs 64 EUR per MWh. Even 48 hours reach only 77%, because calm spells last for days. The larger the battery, the fewer full cycles it makes, so each MWh costs more.

**Skills shown here:** wind power and demand by the hour, battery simulation and cost, linear programming in GAMS.

## How the model works

1. Wind speed is turned into power with a simple curve of a turbine.
2. The user takes the mean of the wind power, 41.6 MW, in every hour.
3. The battery takes only surplus wind power, gives back 88 % of it and needs 4 hours to fill or empty.
4. GAMS finds the most that the battery can move in two weeks as a linear program and gets the same value.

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
python model.py --hours 6 --cell 80 --farm 200
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 8 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 1 |
| GAMS HiGHS | 1 |
| GNU Octave | 6 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- One place and one year of weather. Real factories do not have a steady need.
- Assumed: 110 EUR per kWh, 7 % interest, 20 years without ageing of the cells.
- The battery does only this one job. In reality it could also trade power or offer reserve, which earns more.
- Grid fees are left out.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0
- `wind_2025.csv`: wind speed in m/s at 100 m in Papenburg, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [Wind farm with 140 MW in Papenburg: Mercedes-Benz Group](https://group.mercedes-benz.com/sustainability/environment-climate/decarbonisation/wind-farm-papenburg.html)
- [Cost of batteries: Ember](https://ember-energy.org/latest-insights/how-cheap-is-battery-storage/)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [What can a factory do with surplus wind power?](https://github.com/errajat060/offshore-wind-surplus-steam)
- [How large must a backup plant be for calm, dark weeks?](https://github.com/errajat060/backup-plant-wind-solar-battery)
- [How much wind does green hydrogen need, matched by the month or by the hour?](https://github.com/errajat060/green-hydrogen-hourly-matching)
- [One large electrolyzer or many small blocks on wind power?](https://github.com/errajat060/electrolyzer-blocks-wind-following)
- [How much heat of a town can come from cheap power?](https://github.com/errajat060/town-heat-from-cheap-power)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/battery-for-steady-wind-power/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
