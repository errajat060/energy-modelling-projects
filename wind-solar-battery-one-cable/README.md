# How much power is lost if wind, sun and a battery share one cable?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/wind-solar-battery-one-cable/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/wind-solar-battery-one-cable/actions/workflows/tests.yml)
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

Connections to the grid are scarce. Wind and solar plants rarely run at full power at the same time, so they can share one. How much power does not fit through a cable of 1,000 MW, and how much of it does a battery with 400 MW and 1,600 MWh save? The model uses the weather of all 8,760 hours of 2025 near Cottbus.

**Answer:** **With 1,000 MW of wind and 1,500 MW of solar plants, only 0.9% has no way out. With twice as many plants it is 19%, and the battery lowers this to 13%.** Electrolyzers with 100 MW that use only the rest then run 1,427 full hours and make 2,643 t of hydrogen per year.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-6/#c29) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-6/de/#c29) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-6/it/#c29) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-6/pa/#c29)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Wind and solar plants | Power made | Lost without a battery | Lost with a battery | Lost with battery and electrolyzers |
|---|---:|---:|---:|---:|
| 1,000 MW and 1,500 MW | 2,959 GWh | 0.9% | 0.1% | 0.1% |
| 1,500 MW and 2,250 MW | 4,438 GWh | 8.7% | 3.8% | 2.7% |
| 2,000 MW and 3,000 MW | 5,917 GWh | 18.7% | 12.5% | 10.1% |

Without a battery, 2,000 MW of wind alone would lose 9% and 3,000 MW of solar plants alone 15%. Both together lose 19%, but they also send much more power through the same cable.

**Skills shown here:** grid connections of renewable plants, curtailment, battery simulation, linear programming in GAMS.

## How the model works

1. Wind speed, sun and temperature are turned into power with simple models of the plants.
2. What is above 1,000 MW goes into the battery first, then to the electrolyzers. The rest is lost.
3. The battery gives its power back as early as the cable has room. It returns 90 % of what it took.
4. GAMS finds the most power that can leave in two weeks as a linear program and gets the same value as this simple rule.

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
python model.py --size 1.5 --battery 800 --cells 50
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 13 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 2 |
| GAMS HiGHS | 2 |
| GNU Octave | 9 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Assumed: the size of the cable and of the plants. Only the size of the battery is public.
- The battery does not trade on the market. A real one would mostly do that.
- One place and one year of weather. Costs are left out.
- This is not a model of a real site.

## Data

- `weather_2025.csv`: wind speed in m/s at 100 m, temperature in degrees Celsius and sun in W/m² on a surface at 30 degrees to the south near Cottbus, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [400 MW and 1,600 MWh in Boxberg: LEAG](https://www.leag.de/en/gigawattfactory/batteriespeicher/gigabatteries/)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [Where should electrolyzers stand if a power line is full?](https://github.com/errajat060/electrolyzers-power-grid-congestion)
- [How much wind power reaches a steady user in the same hour, and does a battery pay off?](https://github.com/errajat060/battery-for-steady-wind-power)
- [Can wind and sun supply a plant that needs hydrogen in every hour?](https://github.com/errajat060/steady-hydrogen-from-wind-and-sun)
- [How big must a solar and hydrogen island grid be?](https://github.com/errajat060/solar-hydrogen-microgrid-sizing)
- [How large must a backup plant be for calm, dark weeks?](https://github.com/errajat060/backup-plant-wind-solar-battery)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/wind-solar-battery-one-cable/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
