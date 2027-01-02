# How large must a backup plant be for calm, dark weeks?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/backup-plant-wind-solar-battery/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/backup-plant-wind-solar-battery/actions/workflows/tests.yml)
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

Wind and solar plants near Cottbus make as much energy per year as a steady user of 100 MW needs, and a battery holds 4 hours. But in some weeks there is no wind and no sun. How large must the backup plant be? The model uses all 8,760 hours of 2025.

**Answer:** **84 MW, almost as large as the need itself, although it supplies only 25% of the energy.** With twice as much wind and sun it still needs 80 MW, but runs only 1,186 full hours per year. Backup is about power, not about energy.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-6/#c26) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-6/de/#c26) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-6/it/#c26) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-6/pa/#c26)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Wind and sun compared with the need | Backup plant | Share of the energy | Full hours per year | Hydrogen, if it burns only hydrogen |
|---|---:|---:|---:|---:|
| 1 times | 84 MW | 25% | 2,582 | 11,153 t |
| 1.5 times | 81 MW | 15% | 1,631 | 6,871 t |
| 2 times | 80 MW | 11% | 1,186 | 4,878 t |

The size of the battery matters more: without one the backup plant needs 100 MW, with a battery for 24 hours 57 MW.

**Skills shown here:** security of supply, linear programming for a full year, sparse matrices, battery simulation.

## How the model works

1. Half of the energy comes from wind and half from the sun, each through a simple model of the plant.
2. A linear program for the full year finds the smallest backup plant that never leaves the need open.
3. A second calculation follows the battery hour by hour and gives the energy from the backup plant.
4. GAMS finds the smallest plant for the two weeks with the least wind and sun.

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
python model.py --times 1.2 --battery 8 --wind 0.7
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 7 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 1 |
| GAMS HiGHS | 1 |
| GNU Octave | 5 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- The weather is known in advance and nothing breaks, so this is the smallest possible size.
- The smallest size and the lowest energy come from two different ways to use the battery. Together they are a best case.
- One place, one year. Imports, the power grid and all costs are left out.
- Assumed: the battery gives back 90 %, and the plant turns 58 % of the fuel into power.

## Data

- `weather_2025.csv`: wind speed in m/s at 100 m, temperature in degrees Celsius and sun in W/m² in Cottbus, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How much heat of a town can come from cheap power?](https://github.com/errajat060/town-heat-from-cheap-power)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [What does it cost to avoid the worst case when demand is unknown?](https://github.com/errajat060/risk-averse-investment-planner-gams)
- [Which power plants are built when CO2 gets a price?](https://github.com/errajat060/co2-price-investment-gams)
- [How big must a solar and hydrogen island grid be?](https://github.com/errajat060/solar-hydrogen-microgrid-sizing)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/backup-plant-wind-solar-battery/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
