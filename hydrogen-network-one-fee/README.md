# How much must be booked to pay back a hydrogen network with one fee?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-network-one-fee/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-network-one-fee/actions/workflows/tests.yml)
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

All users of the German hydrogen core network pay the same fee: 25 EUR per kWh/h and year, once at the entry and once at the exit. The network costs about 19 billion EUR, but the first users are few. How much must be booked so that everything is paid back by 2055?

**Answer:** **About 78 GW by 2040, entries and exits together. If these bookings come five years later, the fee would have to be 28.8 instead of 25 EUR.** For 1 kg of hydrogen, entry and exit cost 0.33 EUR with 6,000 full hours per year, and 0.98 EUR with 2,000 hours.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-4/#c17) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-4/de/#c17) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-4/it/#c17) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-4/pa/#c17)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| All bookings are reached by | Bookings needed, entries and exits together |
|---|---:|
| 2035 | 68 GW |
| 2040 | 78 GW |
| 2045 | 90 GW |

In the plan for 2040, the account is lowest in 2038: 8.2 billion EUR are missing then. With the same bookings five years later, 8.4 billion EUR are still missing in 2055. With 30 % fewer bookings the fee would have to be 35.7 EUR.

**Skills shown here:** economics of networks, interest and payback, regulated fees, linear programming in GAMS.

## How the model works

1. The network is built in equal parts from 2025 to 2032 and paid off in equal parts until 2055. Interest and upkeep come on top.
2. Bookings grow in equal steps. In the first years the fee brings less than the network costs, and an account pays the gap with interest.
3. The needed bookings follow from one condition: the account is empty at the end of 2055.
4. GAMS solves all years as a linear program. GNU Octave brings all payments to their value in 2025 and gets the same numbers.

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
python model.py --full 2042 --invest 25 --fee 30
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 16 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 4 |
| GAMS HiGHS | 4 |
| GNU Octave | 8 |
| MATLAB | not run yet |

GAMS solves all 31 years. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Assumed: 5 % interest on the network, 3 % on the account, 1.5 % upkeep per year, and no inflation. In reality the fee rises with inflation: a network operator names 25.55 EUR for 2026.
- Discounts, the share that the state pays, and the real bookings are left out.
- The regulator reviews the fee at least every three years. The model keeps it fixed.
- Capacity counts with the upper heating value of 39.4 kWh per kg.

## Sources

- [Fee for the core network: Bundesnetzagentur (German)](https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2025/20250714_Hochlauf.html)
- [Fee in 2026: OGE (German)](https://oge.net/_Resources/Persistent/5/b/c/e/5bce91847ba36805d3d39c2b3652a51909eb4400/20260120_OGE_Hochlaufentgelt_Wasserstoff-Kernnetz_DE_final.pdf)
- [Cost of the core network: Bloomberg](https://www.bloomberg.com/news/articles/2024-10-22/germany-approves-plans-for-19-billion-hydrogen-network)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How much hydrogen fits through an old gas pipe?](https://github.com/errajat060/hydrogen-pipeline-repurposing)
- [Wait for the hydrogen pipeline or build an own electrolyzer?](https://github.com/errajat060/hydrogen-pipeline-waiting-cost)
- [What does a long hydrogen pipeline through Italy cost, and where do the compressors stand?](https://github.com/errajat060/italy-hydrogen-pipeline-compressors)
- [Hydrogen by pipeline or made on site?](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)
- [Which power plants are built when CO2 gets a price?](https://github.com/errajat060/co2-price-investment-gams)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-network-one-fee/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). 
