# What can a factory do with surplus wind power?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/offshore-wind-surplus-steam/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/offshore-wind-surplus-steam/actions/workflows/tests.yml)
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

A factory needs 100 MW in every hour and buys wind power from the sea with a long contract. How much of the need does the wind cover in the same hour, and can an electric boiler turn the surplus into useful steam? The model uses all 8,760 hours of 2025.

**Answer:** **100 MW of wind power cover 42% of the need, 200 MW cover 62%.** The surplus of 200 MW brings 69 EUR/MWh at the market, below the mean price of 89 EUR/MWh, because it comes when there is much wind everywhere. With an electric boiler of 76 MW it brings 81 EUR/MWh.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-4/#c18) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-4/de/#c18) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-4/it/#c18) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-4/pa/#c18)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Contract | Need covered | Surplus per year | Market only | Best boiler | Market and steam | CO₂ saved per year |
|---|---:|---:|---:|---:|---:|---:|
| 100 MW | 42% | 0 GWh | no surplus | 0 MW | no surplus | 0 t |
| 150 MW | 55% | 73 GWh | 67 EUR/MWh | 32 MW | 79 EUR/MWh | 4,750 t |
| 200 MW | 62% | 197 GWh | 69 EUR/MWh | 76 MW | 81 EUR/MWh | 12,128 t |
| 300 MW | 71% | 487 GWh | 72 EUR/MWh | 164 MW | 83 EUR/MWh | 28,048 t |
| 400 MW | 76% | 811 GWh | 74 EUR/MWh | 252 MW | 84 EUR/MWh | 44,719 t |

Fees decide: with 20 EUR/MWh on the power of the boiler, the best boiler has only 7 MW and earns almost nothing. 10% of the surplus comes in hours with a price of zero or less.

**Skills shown here:** power contracts, value of wind power, power to heat, linear programming in GAMS.

## How the model works

1. Wind speed is turned into power with a simple curve of a turbine.
2. I had no wind data for the sea. The wind in Papenburg is made 1.39 times as strong, so that the turbines reach 3,700 full hours per year.
3. In every hour, the surplus goes where it brings more: to the market, or into steam that replaces gas and is worth 55 EUR per MWh of power.
4. The size of the boiler is tried in steps of 1 MW. GAMS solves two weeks as a linear program.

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
python model.py --contract 250 --boiler 100 --fee 5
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

- The pattern of the wind comes from land, not from the sea. This is the largest weakness of the model.
- Assumed: gas at 35 EUR/MWh, CO₂ at 80 EUR/t, 150 EUR per kW for the boiler, and a factory that always needs steam.
- The price of the wind contract is not public, so the model does not say if the contract itself pays off.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0
- `wind_2025.csv`: wind speed in m/s at 100 m in Papenburg, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [Contract for 100 MW from a wind farm in the North Sea: Covestro](https://www.covestro.com/press/covestro-goes-for-green-electricity)
- [The same contract: Ørsted](https://orsted.com/en/media/news/2019/12/799146415974816)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How much heat of a town can come from cheap power?](https://github.com/errajat060/town-heat-from-cheap-power)
- [How much wind does green hydrogen need, matched by the month or by the hour?](https://github.com/errajat060/green-hydrogen-hourly-matching)
- [Can an offshore wind plant make hydrogen and its own water?](https://github.com/errajat060/offshore-wind-hydrogen-water)
- [How large must a backup plant be for calm, dark weeks?](https://github.com/errajat060/backup-plant-wind-solar-battery)
- [Can the waste heat of an electrolyzer warm homes?](https://github.com/errajat060/electrolyzer-waste-heat-district-energy)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/offshore-wind-surplus-steam/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
