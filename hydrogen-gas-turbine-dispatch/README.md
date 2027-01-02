# How often does a gas power plant run if it burns hydrogen?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-gas-turbine-dispatch/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-gas-turbine-dispatch/actions/workflows/tests.yml)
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

New gas turbines can burn mixes of natural gas and hydrogen. But each start costs money, and the plant cannot run at a very small load. How often would a plant with 800 MW run at the German power prices of 2025, and what changes with hydrogen?

**Answer:** **With natural gas it runs 5,852 hours, with half hydrogen by volume at 4 EUR/kg only 2,165.** Half of the volume is just 23% of the energy, but already 8.9 t of hydrogen per hour. Hydrogen costs as much as gas with its CO₂ price at 1.71 EUR/kg.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-4/#c20) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-4/de/#c20) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-4/it/#c20) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-4/pa/#c20)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Fuel | Hours | Starts | Earned before fixed costs | Hydrogen | CO₂ |
|---|---:|---:|---:|---:|---:|
| Natural gas | 5,852 | 212 | 131 million EUR | 0 t | 1,492 thousand t |
| Half hydrogen at 2 EUR/kg | 5,486 | 214 | 116 million EUR | 47,972 t | 1,073 thousand t |
| Half hydrogen at 3 EUR/kg | 3,618 | 234 | 76 million EUR | 31,591 t | 707 thousand t |
| Half hydrogen at 4 EUR/kg | 2,165 | 180 | 51 million EUR | 19,065 t | 427 thousand t |
| Half hydrogen at 5.5 EUR/kg | 1,222 | 145 | 29 million EUR | 10,753 t | 241 thousand t |

At 4 EUR/kg, pure hydrogen would run only 140 hours. Each t of CO₂ that the same power saves with this hydrogen costs about 421 EUR. Full load with the mix needs about 479 MW of electrolyzers. Most of the lower CO₂ in the table comes from fewer hours, not from the cleaner fuel.

**Skills shown here:** power plant dispatch, unit commitment, dynamic programming, mixed-integer programming in GAMS with CPLEX and HiGHS.

## How the model works

1. The plant earns the market price and pays fuel, CO₂, upkeep and 60 EUR per MW for each start.
2. At half load the efficiency is 10 % lower. Costs grow in a line, so the best load is always the smallest or the full one.
3. Dynamic programming finds the exact best plan for the year: two states per hour, off and on.
4. GAMS solves two weeks as a mixed-integer program with CPLEX and HiGHS and gets the same result.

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
python model.py --volume 0.3 --hydrogen 3 --co2 120
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 13 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 2 |
| GAMS HiGHS | 2 |
| GNU Octave | 9 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- All prices are known in advance, and the plant does not change the price.
- Assumed: 800 MW, a smallest load of 30 %, gas at 35 EUR/MWh, CO₂ at 80 EUR/t. The efficiency of 62.6 % is public.
- The efficiency stays the same with hydrogen. Heat and reserve power are left out.
- The money in the table must still pay for the plant itself.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Efficiency of a modern gas turbine: POWER magazine](https://www.powermag.com/press-releases/new-ansaldo-energia-gt36-validation-accomplished)
- [The turbine: Turbomachinery magazine](https://www.turbomachinerymag.com/view/presentation-of-the-first-gt36-gas-turbine-produced-in-genoa)
- [Efficiency at half load: UK Energy Research Centre](https://ukerc.rl.ac.uk/publications/technical_report/AdHoc_CCS_CC1011_12.pdf)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How large must a backup plant be for calm, dark weeks?](https://github.com/errajat060/backup-plant-wind-solar-battery)
- [Which power plants are built when CO2 gets a price?](https://github.com/errajat060/co2-price-investment-gams)
- [What does it cost to avoid the worst case when demand is unknown?](https://github.com/errajat060/risk-averse-investment-planner-gams)
- [How many homes does a gas network need to take solar hydrogen?](https://github.com/errajat060/hydrogen-gas-network-blending)
- [How much heat of a town can come from cheap power?](https://github.com/errajat060/town-heat-from-cheap-power)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-gas-turbine-dispatch/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
