# Does a larger electrolyzer pay off, and what is its oxygen worth?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/electrolyzer-size-and-oxygen/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/electrolyzer-size-and-oxygen/actions/workflows/tests.yml)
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

A plant must make 2,900 t of hydrogen per year. With 20 MW it runs almost all the time. A larger plant could make the same hydrogen in cheaper hours, and every plant could sell its oxygen. What helps more? The model uses all hourly prices of 2025.

**Answer:** **The larger plant saves more on power, 0.98 EUR/kg with 30 MW, but it costs 0.86 EUR/kg more to build.** So only 0.13 EUR/kg are left. The oxygen saves 0.16 EUR/kg. Of the sizes in the table, 25 MW is the cheapest.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-8/#c40) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-8/de/#c40) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-8/it/#c40) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-8/pa/#c40)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Electrolyzer | Full hours per year | Mean power price | Power | Plant | Together |
|---|---:|---:|---:|---:|---:|
| 20 MW | 7,830 | 78.8 EUR/MWh | 4.26 EUR/kg | 1.72 EUR/kg | 5.97 EUR/kg |
| 22 MW | 7,118 | 73.7 EUR/MWh | 3.98 EUR/kg | 1.89 EUR/kg | 5.87 EUR/kg |
| 25 MW | 6,264 | 67.9 EUR/MWh | 3.67 EUR/kg | 2.14 EUR/kg | 5.81 EUR/kg |
| 30 MW | 5,220 | 60.6 EUR/MWh | 3.27 EUR/kg | 2.57 EUR/kg | 5.84 EUR/kg |
| 35 MW | 4,474 | 54.6 EUR/MWh | 2.95 EUR/kg | 3.00 EUR/kg | 5.95 EUR/kg |
| 40 MW | 3,915 | 49.4 EUR/MWh | 2.67 EUR/kg | 3.43 EUR/kg | 6.10 EUR/kg |

30 MW beat 20 MW as long as the electrolyzer costs less than 2,294 EUR per kW. The 20 MW plant also makes 23,014 t of oxygen per year. It would have to bring 54 EUR per t to lower the power cost by 10 %.

**Skills shown here:** plant sizing, price duration curve, break-even analysis, linear programming in GAMS.

## How the model works

1. The 8,760 prices are sorted. The plant takes the cheapest hours until it has made the hydrogen of the year.
2. The cost of the plant is spread over 20 years with 7 % interest and 3 % upkeep.
3. The oxygen is worth the power that it saves elsewhere: 7.94 kg of oxygen per kg of hydrogen, at 0.25 kWh per kg of oxygen from air.
4. GAMS solves two weeks as a linear program, and GNU Octave finds the price limit by halving an interval.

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
python model.py --mw 25 --tonnes 2500 --invest 1500
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 8 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 1 |
| GAMS HiGHS | 1 |
| GNU Octave | 6 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- All prices are known in advance, and the customers take the hydrogen at any time. A real plant would need a store.
- Assumed: 2,000 EUR per kW and 54 kWh per kg, without wear from many starts.
- Grid fees, water and the cost to clean and press the oxygen are left out.
- One year of prices. In other years the gap between cheap and dear hours is different.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [20 MW, a possible step to 30 MW and up to 2,900 t per year: Air Liquide](https://www.airliquide.com/trailblazer-electrolyzer)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [One large electrolyzer or many small blocks on wind power?](https://github.com/errajat060/electrolyzer-blocks-wind-following)
- [What does a reserve for the grid cost an electrolyzer?](https://github.com/errajat060/electrolyzer-grid-reserve-cost)
- [How does a PEM electrolyzer behave, from the cell to the plant?](https://github.com/errajat060/pem-electrolyzer-model)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/electrolyzer-size-and-oxygen/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
