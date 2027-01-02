# How much heat of a town can come from cheap power?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/town-heat-from-cheap-power/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/town-heat-from-cheap-power/actions/workflows/tests.yml)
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

When wind and sun make power cheap, an electric boiler can heat a town instead of gas. How much heat is that, and how much does a hot water store help? The model uses the German power prices and the temperature in Cottbus for all 8,760 hours of 2025. The town itself is made up.

**Answer:** An electric boiler with 120 MW supplies **12% of the heat, and 22% with a hot water store for 600 MWh**. The cost of energy falls from 50 to 45 EUR per MWh of heat. Gas alone costs 56 EUR.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-6/#c27) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-6/de/#c27) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-6/it/#c27) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-6/pa/#c27)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Store | Heat from power | Cost of energy | Heat from power with 30 EUR/MWh of fees | Cost with fees |
|---|---:|---:|---:|---:|
| none | 12% | 50.2 EUR/MWh | 9% | 53.3 EUR/MWh |
| 300 MWh | 21% | 45.7 EUR/MWh | 16% | 51.2 EUR/MWh |
| 600 MWh | 22% | 45.0 EUR/MWh | 17% | 50.9 EUR/MWh |
| 1,200 MWh | 23% | 44.6 EUR/MWh | 18% | 50.8 EUR/MWh |

A store twice as large brings only 0.4 EUR more.

**Skills shown here:** linear programming for a full year, sector coupling of power and heat, sparse matrices.

## How the model works

1. The need for heat follows the mean temperature of each day.
2. A linear program with 43,800 variables plans the boiler, gas, and the store for every hour of the year.
3. The last hour is followed by the first one, so that no heat comes for free.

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
python model.py --store 400 --boiler 80 --fee 20
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 6 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 1 |
| GAMS HIGHS | 1 |
| GNU Octave | 4 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- The town is made up: 190 MW on the coldest day and 561 GWh per year. It is not the plan of a real town.
- Assumed: gas 35 EUR/MWh, CO2 80 EUR/t, power at the market price.
- All prices are known in advance. The cost of the boiler and the store is left out.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0
- `temperature_2025.csv`: air temperature in Cottbus in degrees Celsius, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [Can the waste heat of an electrolyzer warm homes?](https://github.com/errajat060/electrolyzer-waste-heat-district-energy)
- [What does a reserve for the grid cost an electrolyzer?](https://github.com/errajat060/electrolyzer-grid-reserve-cost)
- [Which power plants are built when CO2 gets a price?](https://github.com/errajat060/co2-price-investment-gams)
- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/town-heat-from-cheap-power/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
