# Wait for the hydrogen pipeline or build an own electrolyzer?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-pipeline-waiting-cost/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-pipeline-waiting-cost/actions/workflows/tests.yml)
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

In parts of Lusatia, a hydrogen pipeline will not come before 2034. A factory that needs 1,000 t per year could bring hydrogen by road until then, or build its own electrolyzer. From how many years of waiting is the own plant cheaper?

**Answer:** **From 3.7 years, if hydrogen by road costs 9 EUR/kg, and from 9.2 years at 7 EUR/kg.** With 9 EUR/kg and a pipeline in 2034, 20 years of hydrogen cost 68 million EUR with an own plant and 80 million EUR by road, in the money of today.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-6/#c28) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-6/de/#c28) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-6/it/#c28) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-6/pa/#c28)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Hydrogen by road | Own plant is cheaper after |
|---|---:|
| 7 EUR/kg | 9.2 years |
| 8 EUR/kg | 5.2 years |
| 9 EUR/kg | 3.7 years |
| 11 EUR/kg | 2.3 years |

The own plant would have 6.2 MW, cost 12.3 million EUR and make hydrogen for 5.19 EUR/kg in running costs. If the pipeline sells for 4 instead of 5 EUR/kg, the result at 9 EUR/kg by road is still 3.7 years.

**Skills shown here:** investment decision, present value, break-even analysis, linear programming in GAMS.

## How the model works

1. All costs over 20 years are turned into the money of today with 7 % interest.
2. By road, the factory pays the road price until the pipeline comes, and the pipeline price after that.
3. With an own plant, it pays for the building at the start, runs it until the pipeline comes, and then takes whatever is cheaper.
4. GAMS could also choose a mix of both. In all three tested cases, the best plan costs the same as the cheaper of the two.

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
python model.py --road 8.5 --pipe 4.5 --years 6
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 12 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 3 |
| GAMS HiGHS | 3 |
| GNU Octave | 6 |
| MATLAB | not run yet |

GAMS solves the whole pipe. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- The prices by road and by pipeline are my assumptions, not offers.
- The plant runs all year at the mean power price of 2025 without grid fees. Power from the market is not automatically green power.
- Assumed: 54 kWh per kg, 2,000 EUR per kW, 3 % upkeep per year.
- The year of the pipeline is known in this model. In reality, this is the risk.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Pipeline not before 2034: IHK Cottbus (German)](https://www.ihk.de/cottbus/presse/pressemitteilungen/lausitz-droht-bei-wasserstoff-abgehaengt-zu-werden-7096058)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How much hydrogen fits through an old gas pipe?](https://github.com/errajat060/hydrogen-pipeline-repurposing)
- [Hydrogen by pipeline or made on site?](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [What does it cost to avoid the worst case when demand is unknown?](https://github.com/errajat060/risk-averse-investment-planner-gams)
- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-pipeline-waiting-cost/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
