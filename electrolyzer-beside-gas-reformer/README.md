# How much cheap power can an electrolyzer use next to a slow gas reformer?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/electrolyzer-beside-gas-reformer/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/electrolyzer-beside-gas-reformer/actions/workflows/tests.yml)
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

At a chemical site, an electrolyzer with 54 MW works next to a reformer that makes hydrogen from natural gas. Together they must make 3 t in every hour. The electrolyzer could run when power is cheap, but the reformer changes its output only slowly. How much of the gain is lost? The model uses all 8,760 hours of 2025.

**Answer:** **If the reformer can change at once, the electrolyzer saves 2.9 million EUR per year. At 5 % per hour it saves 2.0 million, and at 1 % per hour only 0.7 million.** Electrolysis is cheaper than the gas route below 42 EUR/MWh, in 1,421 hours of 2025.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-5/#c21) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-5/de/#c21) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-5/it/#c21) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-5/pa/#c21)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Change of the reformer per hour | Saved per year | Hydrogen from the electrolyzer | CO₂ of the gas saved |
|---|---:|---:|---:|
| at once | 2.94 million EUR | 1,421 t | 12,771 t |
| 10% of its size | 2.58 million EUR | 1,382 t | 12,424 t |
| 5% of its size | 2.02 million EUR | 1,222 t | 10,979 t |
| 2% of its size | 1.15 million EUR | 839 t | 7,539 t |
| 1% of its size | 0.70 million EUR | 569 t | 5,111 t |

With a slow reformer, the electrolyzer must start before the cheap hours and stop after them. It then also uses some dear hours, and it skips short cheap periods. The CO₂ of the power itself is not counted in the table.

**Skills shown here:** ramp limits, linear programming for a full year, sparse matrices, comparison of gas and power routes.

## How the model works

1. The gas route costs 44.5 kWh of gas and its CO₂ per kg of hydrogen. The electrolyzer takes 54 kWh of power per kg.
2. In every hour both together make 3 t. The output of the reformer may change only by a fixed share of its size from one hour to the next.
3. A linear program for the full year finds the plan with the lowest cost.
4. GAMS solves two weeks in May for each speed again.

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
python model.py --ramp 0.03 --gas 45 --co2 100
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 16 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 5 |
| GAMS HiGHS | 5 |
| GNU Octave | 6 |
| MATLAB | not run yet |

GAMS solves two weeks for every speed of the reformer. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- All prices are known in advance. In reality a plan is made one day ahead.
- Assumed: gas at 35 EUR/MWh, CO₂ at 80 EUR/t, power at the market price without fees.
- The cost of the electrolyzer is left out, so this is not a question of whether to build it.
- Steam, a store for hydrogen and the real data of any site are not part of the model.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Electrolyzer with 54 MW: BASF](https://www.basf.com/global/en/media/news-releases/2025/03/p-25-046)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [Does a larger electrolyzer pay off, and what is its oxygen worth?](https://github.com/errajat060/electrolyzer-size-and-oxygen)
- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [Which power plants are built when CO2 gets a price?](https://github.com/errajat060/co2-price-investment-gams)
- [Mass and energy balance of steel made with hydrogen](https://github.com/errajat060/hydrogen-dri-steel-balance)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/electrolyzer-beside-gas-reformer/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
