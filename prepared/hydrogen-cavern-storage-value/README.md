# What does a hydrogen cavern save, and when is a large one needed?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-cavern-storage-value/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-cavern-storage-value/actions/workflows/tests.yml)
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

A hydrogen store lets electrolyzers run when power is cheap. Is a huge salt cavern worth more than a store for a few days? The model plans 500 MW of electrolyzers for a steady customer with the German power prices of all 8,760 hours of 2025.

**Answer:** For a steady customer, hardly. **A store for 3 days saves 70 million EUR of power costs per year, a cavern for 230 GWh saves 75 million EUR.** A large cavern is needed for something else: if the same hydrogen is used only in the 1,000 dearest hours of the year, the store must hold 217 GWh.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-4/#c16) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-4/de/#c16) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-4/it/#c16) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-4/pa/#c16)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Store | Size | Saved per year, all prices known | Saved per year, only the prices of the day | Times filled per year |
|---|---:|---:|---:|---:|
| 1 day | 111 t | 65 million EUR | 58 million EUR | 171 |
| 3 days | 333 t | 70 million EUR | 63 million EUR | 58 |
| 7 days | 778 t | 72 million EUR | 65 million EUR | 24 |
| 30 days | 3,333 t | 74 million EUR | 65 million EUR | 6 |
| 230 GWh | 6,901 t | 75 million EUR | 65 million EUR | 3 |

The extra 250 MW of electrolyzers cost 62 million EUR per year. This is not yet taken off in the table. If the plant knows only the prices of the day, a store for more than 7 days brings nothing more in this model.

**Skills shown here:** linear programming for a full year, planning with limited knowledge of prices, sparse matrices.

## How the model works

1. A linear program with 35,040 variables plans every hour of the year: make, store, take out.
2. A second version knows the prices only until the end of the day and plans again every day, 365 times.
3. A third one finds the smallest store for a customer who needs hydrogen only in the dearest hours.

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
python model.py --days 3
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

- Assumed: 54 kWh per kg, 1.5 kWh per kg to fill the store, 1 % loss, 2,000 EUR per kW, 7 % interest and 20 years.
- The cost of a cavern comes from a US study, with 1 USD taken as 1 EUR.
- Grid fees and the gas that must always stay in the cavern are left out.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Plan for a cavern in Krummhörn: Uniper](https://www.uniper.energy/energy-storage-uniper/hydrogen-storage/hpc-krummhorn)
- [Cost of a cavern: Pacific Northwest National Laboratory](https://www.pnnl.gov/sites/default/files/media/file/Hydrogen_Methodology.pdf)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How much wind does green hydrogen need, matched by the month or by the hour?](https://github.com/errajat060/green-hydrogen-hourly-matching)
- [How much hydrogen fits through an old gas pipe?](https://github.com/errajat060/hydrogen-pipeline-repurposing)
- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [How big must a solar and hydrogen island grid be?](https://github.com/errajat060/solar-hydrogen-microgrid-sizing)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-cavern-storage-value/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
