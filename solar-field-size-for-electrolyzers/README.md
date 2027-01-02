# How many solar panels does an electrolyzer need?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/solar-field-size-for-electrolyzers/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/solar-field-size-for-electrolyzers/actions/workflows/tests.yml)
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

In the south of Italy, a public plan had electrolyzers with 160 MW for about 260 million m³ of hydrogen per year. Is solar power enough for that, and how large should the solar field be? The model uses the weather of all 8,760 hours of 2025 in Brindisi.

**Answer:** **The sun alone is not enough. The best field has 2.25 MW of panels per MW of electrolyzers, but it gives only 2,875 full hours per year, and the plan needs about 7,887.** Hydrogen from sun only costs 7.91 EUR/kg at best. With extra renewable power from the grid at 80 EUR/MWh it costs 5.55 EUR/kg.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-3/#c15) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-3/de/#c15) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-3/it/#c15) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-3/pa/#c15)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Panels per MW of electrolyzers | Full hours from the sun | Cost of hydrogen |
|---|---:|---:|
| 1.00 MW | 1,532 | 11.47 EUR/kg |
| 1.73 MW | 2,515 | 8.18 EUR/kg |
| 2.25 MW | 2,875 | 7.91 EUR/kg |
| 3.00 MW | 3,173 | 8.14 EUR/kg |
| 4.00 MW | 3,409 | 8.79 EUR/kg |

The ratio of 1.73 comes from the first public plan with 380 MW of panels for 220 MW of electrolyzers. The plan also included power from other renewable plants, and the model shows why: with the grid, the dear electrolyzers stand still less. If electrolyzers cost 1,000 instead of 2,000 EUR per kW, the best ratio falls to 1.88.

**Skills shown here:** sizing of solar and hydrogen plants, cost optimisation, linear programming in GAMS.

## How the model works

1. Sun and temperature give the output of 1 MW of panels in every hour.
2. With more panels than electrolyzers, the electrolyzers run longer, but at noon some power is lost.
3. The model finds the ratio with the lowest cost per kg. Grid power fills the plant up to the hours that the plan needs.
4. GAMS solves every 26th hour of the year as a linear program that chooses both sizes at once.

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
python model.py --ratio 2 --invest 1200 --grid 70
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 8 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 1 |
| GAMS HiGHS | 1 |
| GNU Octave | 6 |
| MATLAB | not run yet |

GAMS solves every 26th hour of the year. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Assumed: 2,000 EUR per kW for electrolyzers, 700 EUR per kW for panels, 7 % interest, 20 years.
- The panels are fixed at 30 degrees to the south. Panels that follow the sun make more hours.
- The price of 80 EUR/MWh for grid power with all fees is a guess.
- Power that the electrolyzers cannot use is lost. In reality it could be sold.

## Data

- `weather_2025.csv`: temperature in degrees Celsius and sun in W/m² on a surface at 30 degrees to the south in Brindisi, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [The plan in Apulia: European Hydrogen Observatory](https://observatory.clean-hydrogen.europa.eu/hy2infra/ws1-large-scale-electrolysis/pghyv-srl-apulia-green-hydrogen-valley-project-it49)
- [The first plan with 220 and 380 MW: Saipem](https://www.saipem.com/en/media/press-releases/2021-09-14/edison-and-snam-alongside-saipem-and-alboran-green-hydrogen-valley)
- [Cost of electrolyzers: International Energy Agency](https://www.iea.org/commentaries/what-explains-the-cost-advantage-of-chinese-electrolysers)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How big must a solar and hydrogen island grid be?](https://github.com/errajat060/solar-hydrogen-microgrid-sizing)
- [Can wind and sun supply a plant that needs hydrogen in every hour?](https://github.com/errajat060/steady-hydrogen-from-wind-and-sun)
- [Does a larger electrolyzer pay off, and what is its oxygen worth?](https://github.com/errajat060/electrolyzer-size-and-oxygen)
- [Where should electrolyzers stand if a power line is full?](https://github.com/errajat060/electrolyzers-power-grid-congestion)
- [How many homes does a gas network need to take solar hydrogen?](https://github.com/errajat060/hydrogen-gas-network-blending)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/solar-field-size-for-electrolyzers/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
