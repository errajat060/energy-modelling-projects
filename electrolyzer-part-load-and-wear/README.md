# Is it worth running an electrolyzer slowly?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/electrolyzer-part-load-and-wear/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/electrolyzer-part-load-and-wear/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](model.py)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](model.py)
[![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](gams/model.gms)
[![CONOPT](https://img.shields.io/badge/solver-CONOPT-6A1B9A)](check.py)
[![IPOPT](https://img.shields.io/badge/solver-IPOPT-AD1457)](check.py)
[![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](matlab/check.m)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py)
[![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)](tests/test_model.py)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](.github/workflows/tests.yml)

A PEM electrolyzer needs less power per kg of hydrogen when it runs below full load. But its stack gets older with every running hour, also when it makes little hydrogen. Which load is the cheapest for a plant with 280 MW? The model uses public values of the US Department of Energy and all 8,760 power prices of 2025.

**Answer:** **Usually it is not worth it. Half load saves 6% of the power, but power and stack together cost 4.45 EUR/kg instead of 3.96 EUR/kg at full load.** This changes if stacks become cheap: at 100 EUR/kW the best steady load is 64%.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions/#c02) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions/de/#c02) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions/it/#c02) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions/pa/#c02)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Load | Power per kg | Cost of power | Cost of the stack | Together |
|---|---:|---:|---:|---:|
| 30% | 51.7 kWh | 3.10 EUR/kg | 2.30 EUR/kg | 5.40 EUR/kg |
| 50% | 51.2 kWh | 3.07 EUR/kg | 1.38 EUR/kg | 4.45 EUR/kg |
| 75% | 52.5 kWh | 3.15 EUR/kg | 0.92 EUR/kg | 4.07 EUR/kg |
| 100% | 54.5 kWh | 3.27 EUR/kg | 0.69 EUR/kg | 3.96 EUR/kg |

The table uses a power price of 60 EUR/MWh. The least power per kg is needed at a load of 43%. With the prices of 2025 and hydrogen at 6 EUR/kg, part load was the best choice in only 302 of 4,961 running hours.

**Skills shown here:** efficiency and ageing of PEM electrolyzers, nonlinear programming in GAMS with CONOPT and IPOPT, dispatch against market prices.

## How the model works

1. The voltage of a cell grows in a line with the load, up to 1.9 V at full load. Lower voltage means less power per kg.
2. Pumps and other machines take 4 kWh per kg at full load. One half of this stays on at any load.
3. The voltage rises by 4.8 mV in 1,000 hours. After 10 %, which is 39,583 hours, the stack is replaced.
4. The best load has a closed formula. GAMS finds it again as a nonlinear program, and GNU Octave by narrowing an interval for every hour of the year.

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
python model.py --load 0.6 --price 50 --stack 300
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 21 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CONOPT | 6 |
| GAMS IPOPT | 6 |
| GNU Octave | 9 |
| MATLAB | not run yet |

GAMS solves the best steady load for three stack prices. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Wear counts per running hour and does not depend on the load or on starts. Real stacks can age faster at full load.
- Assumed: 500 EUR per kW for a new stack and 1.5 V at the start of the line.
- The cost of the rest of the plant is left out. It makes low loads even less attractive.
- The values are public targets for PEM in general, not data of a manufacturer.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [PEM values: US Department of Energy](https://www.energy.gov/eere/fuelcells/technical-targets-proton-exchange-membrane-electrolysis)
- [280 MW for a German project: gasworld](https://www.gasworld.com/story/siemens-energy-to-supply-280mw-electrolyser-to-german-hydrogen-project/2112847.article/)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How does a PEM electrolyzer behave, from the cell to the plant?](https://github.com/errajat060/pem-electrolyzer-model)
- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [One large electrolyzer or many small blocks on wind power?](https://github.com/errajat060/electrolyzer-blocks-wind-following)
- [What does a reserve for the grid cost an electrolyzer?](https://github.com/errajat060/electrolyzer-grid-reserve-cost)
- [Does a larger electrolyzer pay off, and what is its oxygen worth?](https://github.com/errajat060/electrolyzer-size-and-oxygen)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/electrolyzer-part-load-and-wear/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
