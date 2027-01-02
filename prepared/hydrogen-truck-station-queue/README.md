# How long do trucks wait at a hydrogen station?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-truck-station-queue/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-truck-station-queue/actions/workflows/tests.yml)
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

New hydrogen stations are planned on the motorway over the Brenner. For one of them, about 2,000 kg per day and four dispensers are named. How long would trucks wait in the rush hour, and how much hydrogen must the station store?

**Answer:** **About 2 minutes on average with four dispensers, but 9 minutes with three.** Two separate stations with two dispensers each make the trucks wait 7 minutes, although the number of dispensers is the same. For one day the store must hold at least 637 kg.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-7/#c35) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-7/de/#c35) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-7/it/#c35) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-7/pa/#c35)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Trucks per hour | 3 dispensers | 4 dispensers | 5 dispensers |
|---|---:|---:|---:|
| 4 | 2.2 min | 0.4 min | 0.1 min |
| 5 | 4.5 min | 0.9 min | 0.2 min |
| 6 | 8.9 min | 1.7 min | 0.4 min |
| 7 | 18.3 min | 3.2 min | 0.8 min |
| 8 | 47.9 min | 5.7 min | 1.4 min |

Mean minutes in the queue. The rush hour in the answer has 6 trucks. With three dispensers, 8 instead of 6 trucks per hour make the wait five times as long.

**Skills shown here:** queueing theory, simulation with random numbers, linear programming in GAMS.

## How the model works

1. Trucks come at random and the filling times vary at random. The Erlang C formula gives the mean time in the queue.
2. A simulation follows 400,000 trucks one by one with random numbers and gives nearly the same.
3. The store follows from the hydrogen that arrives evenly and the trucks that come in two rush times.
4. GAMS and GNU Octave find the queue from the balance of all states of the station.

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
python model.py --dispensers 4 --minutes 15 --trucks 80
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 15 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 4 |
| GAMS HiGHS | 4 |
| GNU Octave | 5 |
| MATLAB | not run yet |
| Python, simulation | 2 |

GAMS solves the store for one day and the queue with 81 states. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Assumed: 40 kg and 20 minutes per truck, 50 trucks per day, 6 of them in every rush hour.
- All dispensers fit all trucks. If some are only for cars, trucks wait longer.
- If all trucks came between 6 and 18 h, the store would need 1,000 kg.
- A real station needs a larger store, because tanks cannot be emptied and a compressor can fail.

## Sources

- [Hydrogen stations on the A22: Autostrada del Brennero](https://www.autobrennero.it/en/sustainability/hydrogen/projects-from-the-national-recovery-and-resilience-plan-pnrr/)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [Hydrogen for trains and buses in an Italian valley](https://github.com/errajat060/italy-h2-valley-rail-refueling-opt)
- [Why does a hydrogen vessel get hot when it is filled?](https://github.com/errajat060/compressed-hydrogen-bunkering)
- [What does a long hydrogen pipeline through Italy cost, and where do the compressors stand?](https://github.com/errajat060/italy-hydrogen-pipeline-compressors)
- [Does a metal hydride tank need a heater?](https://github.com/errajat060/metal-hydride-tank-heat-transfer)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-truck-station-queue/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). 
