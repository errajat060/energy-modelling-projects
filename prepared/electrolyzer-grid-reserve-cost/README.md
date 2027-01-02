# What does a reserve for the grid cost an electrolyzer?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/electrolyzer-grid-reserve-cost/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/electrolyzer-grid-reserve-cost/actions/workflows/tests.yml)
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

The grid needs plants that can quickly use less or more power. An electrolyzer can do both, but it must wait for the call: it has to run, or it has to stand still. How much money does it lose by waiting? The model uses the German power prices of all 8,760 hours of 2025.

**Answer:** Very little, if the plant may choose the promise in every block of four hours: **0.83 EUR per MW and hour**, and nothing at all in 71% of the blocks. If it always had to promise the same, it would lose 16 EUR for less or 19 EUR for more.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-8/#c37) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-8/de/#c37) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-8/it/#c37) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-8/pa/#c37)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Price of hydrogen | Free choice | Always less | Always more | Blocks without a loss |
|---|---:|---:|---:|---:|
| 3 EUR/kg | 0.86 | 42.29 | 8.53 | 86% |
| 4 EUR/kg | 0.74 | 27.82 | 12.57 | 81% |
| 5 EUR/kg | 0.83 | 16.15 | 19.42 | 71% |
| 6 EUR/kg | 1.09 | 9.08 | 30.87 | 70% |
| 7 EUR/kg | 1.01 | 5.29 | 45.59 | 79% |
| 8 EUR/kg | 0.77 | 3.30 | 62.12 | 86% |

The three middle columns are in EUR per MW and hour.

**Skills shown here:** opportunity cost on the power market, linear programming in GAMS, a second calculation hour by hour.

## How the model works

1. Hydrogen is worth a fixed price. Below a certain power price, running pays.
2. To promise "I can use less", the plant must run. To promise "I can use more", it must stand still. The model adds up what each promise costs.
3. GAMS solves two weeks as a linear program, in which the plant chooses the promise itself.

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
python model.py --hydrogen 4.5
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 14 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 1 |
| GAMS HIGHS | 1 |
| GNU Octave | 12 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- This is the lowest price for the plant, not what the market pays.
- All prices are known in advance, and power costs the market price without fees.
- Starts, wear, the lowest load and the energy that is really called are left out.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Reserve for the grid: Amprion](https://www.amprion.net/Energy-Market/Market-Platform/Control-Energy/)
- [100 MW in the Rheinland: European Commission, CORDIS](https://cordis.europa.eu/article/id/463255-two-power-deals-for-renewable-hydrogen-electrolyser)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [One large electrolyzer or many small blocks on wind power?](https://github.com/errajat060/electrolyzer-blocks-wind-following)
- [How much heat of a town can come from cheap power?](https://github.com/errajat060/town-heat-from-cheap-power)
- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [How does a PEM electrolyzer behave, from the cell to the plant?](https://github.com/errajat060/pem-electrolyzer-model)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/electrolyzer-grid-reserve-cost/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
