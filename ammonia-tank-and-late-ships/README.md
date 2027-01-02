# How large must an ammonia tank be if ships are late?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/ammonia-tank-and-late-ships/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/ammonia-tank-and-late-ships/actions/workflows/tests.yml)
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

A terminal in the port of Hamburg has a permit for about 600,000 t of ammonia per year. Ships bring a lot at once, but the customers take the same amount every day. How large must the tank be so that it never runs empty?

**Answer:** **41,507 t, if every ship brings 30,000 t and can be up to 7 days late. With 14 days it is 53,014 t.** Smaller ships help more than punctual ones: with half the load per ship, 26,507 t are enough for 7 days.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-7/#c33) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-7/de/#c33) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-7/it/#c33) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-7/pa/#c33)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| A ship can be late by | Tank, ships with 30,000 t | Energy in this tank | Tank, ships with 15,000 t |
|---|---:|---:|---:|
| 0 days | 30,000 t | 155 GWh | 15,000 t |
| 3 days | 34,932 t | 180 GWh | 19,932 t |
| 7 days | 41,507 t | 214 GWh | 26,507 t |
| 14 days | 53,014 t | 274 GWh | 38,014 t |

The customers take 1,644 t per day, so a ship with 30,000 t comes every 18.2 days. Each day of delay adds the use of one day to the tank. If a ship does not come at all, 60,000 t are needed.

**Skills shown here:** storage sizing, worst-case planning, supply chains for hydrogen carriers, linear programming in GAMS.

## How the model works

1. The tank needs a reserve for the longest delay and room for one full ship.
2. The worst case has two parts: a late ship after the reserve is used, and a ship on time when the reserve is still full.
3. GAMS finds the smallest tank for 84 days as a linear program if every second ship is late.
4. GNU Octave tries all 256 ways in which eight ships can be on time or late. A test also draws random delays.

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
python model.py --late 10 --ship 20000 --year 900000
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 16 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 4 |
| GAMS HiGHS | 4 |
| GNU Octave | 8 |
| MATLAB | not run yet |

GAMS solves 84 days in steps of 6 hours. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Assumed: the load of the ships and the days of delay. Only the amount per year is public.
- Ships never come early. An early ship would need more room or would have to wait.
- A rest that must stay in the tank, time to unload and gas that boils off are left out.
- This is a worst case. The model does not say how often it happens.

## Sources

- [Permit for the terminal: MB Energy](https://www.mbenergy.com/en/press-releases/permit-granted-mb-energy-can-build-ammonia-import-terminal-in-hamburg)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How much hydrogen is left when ammonia is split?](https://github.com/errajat060/ammonia-cracking-hydrogen-yield)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [How long do trucks wait at a hydrogen station?](https://github.com/errajat060/hydrogen-truck-station-queue)
- [Why does a hydrogen vessel get hot when it is filled?](https://github.com/errajat060/compressed-hydrogen-bunkering)
- [How much does a store help a hydrogen station for forklifts?](https://github.com/errajat060/hydrogen-forklift-station-buffer)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/ammonia-tank-and-late-ships/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). 
