# Can wind and sun supply a plant that needs hydrogen in every hour?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/steady-hydrogen-from-wind-and-sun/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/steady-hydrogen-from-wind-and-sun/actions/workflows/tests.yml)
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

A refinery needs 12,500 t of hydrogen per year, the same amount in every hour. Wind and solar plants make as much power per year as this takes. How much of the need do they really cover, and how much does a store help? The model uses the weather of all 8,760 hours of 2025 near Foggia in Italy.

**Answer:** **Only 61% without a store, 80% with a store for 12 hours and 88% with one for a week.** Wind and sun together do better than one alone: without a store, sun covers 41% and wind 50%.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-5/#c24) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-5/de/#c24) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-5/it/#c24) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-5/pa/#c24)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Store | Need covered |
|---|---:|
| none | 61% |
| 6 hours | 76% |
| 12 hours | 80% |
| 24 hours | 83% |
| 48 hours | 85% |
| 168 hours | 88% |

Half of the energy from each source takes 230 MW of panels and 259 MW of wind power. The electrolyzers have twice the mean need, 154 MW. A store for one day holds 34 t. With electrolyzers of 1.5 or 3 times the mean need, a store for one day gives 77% or 84%.

**Skills shown here:** renewable supply of industry, storage simulation, mix of wind and sun, linear programming in GAMS.

## How the model works

1. Wind speed, sun and temperature are turned into power with simple models of the plants.
2. Both are scaled so that together they make as much per year as the need takes. Electrolyzers cut off the highest peaks.
3. The model follows the store hour by hour for two years in a row and counts the second one, so no hydrogen comes for free.
4. GAMS finds the most that can be covered in two weeks as a linear program and gets the same value.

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
python model.py --hours 36 --sun 0.4 --size 2.5
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 10 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 1 |
| GAMS HiGHS | 1 |
| GNU Octave | 8 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- One place and one year of weather. The data shows less wind there than turbines at good places find.
- Assumed: 54 kWh per kg, 14 % losses of the panels, 12 % of the wind power.
- Costs are left out, and there is no power from the grid.
- 12,500 t per year is my own estimate for a biorefinery with 500,000 t of feed. This is not a plan of the company.

## Data

- `weather_2025.csv`: wind speed in m/s at 100 m, temperature in degrees Celsius and sun in W/m² on a surface at 30 degrees to the south near Foggia, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [New biorefinery in Livorno: Eni](https://www.eni.com/en-IT/media/press-release/2024/01/eni-moves-ahead-with-conversion-of-the-livorno-refinery-into-a-bio-refinery.html)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How many solar panels does an electrolyzer need?](https://github.com/errajat060/solar-field-size-for-electrolyzers)
- [How big must a solar and hydrogen island grid be?](https://github.com/errajat060/solar-hydrogen-microgrid-sizing)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [How much wind does green hydrogen need, matched by the month or by the hour?](https://github.com/errajat060/green-hydrogen-hourly-matching)
- [How large must a backup plant be for calm, dark weeks?](https://github.com/errajat060/backup-plant-wind-solar-battery)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/steady-hydrogen-from-wind-and-sun/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
