# What does a long hydrogen pipeline through Italy cost, and where do the compressors stand?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/italy-hydrogen-pipeline-compressors/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/italy-hydrogen-pipeline-compressors/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](model.py)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](model.py)
[![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](model.py)
[![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](gams/model.gms)
[![CONOPT](https://img.shields.io/badge/solver-CONOPT-6A1B9A)](check.py)
[![IPOPT](https://img.shields.io/badge/solver-IPOPT-AD1457)](check.py)
[![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](matlab/check.m)
[![CoolProp](https://img.shields.io/badge/CoolProp-00695C)](check.py)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py)
[![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)](tests/test_model.py)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](.github/workflows/tests.yml)

About 1,900 km of hydrogen pipelines are planned in Italy, about 70 % of them former gas pipes. Hydrogen loses pressure on the way, so compressors must lift it again. Many stations cost money, few stations cost power. Where is the best point?

**Answer:** For 4 million t per year, moving the hydrogen costs **0.20 EUR/kg, with a compressor station every 52 km**. All stations together need 491 MW, about 3% of the energy in the hydrogen. At 2 million t it is 0.15 EUR/kg.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions/#c04) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions/de/#c04) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions/it/#c04) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions/pa/#c04)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Hydrogen per year | Cost | Distance between stations | Power of all compressors | Pressure before a station |
|---|---:|---:|---:|---:|
| 1 million t | 0.22 EUR/kg | 1,458 km | 9 MW | 70.5 bar |
| 2 million t | 0.15 EUR/kg | 280 km | 64 MW | 73.1 bar |
| 3 million t | 0.16 EUR/kg | 105 km | 211 MW | 74.3 bar |
| 4 million t | 0.20 EUR/kg | 52 km | 491 MW | 75.0 bar |

Little hydrogen makes the pipe expensive, much hydrogen makes the compressors expensive. If the pipe is full for only 5,000 hours per year, 4 million t of capacity cost 0.27 EUR/kg.

**Skills shown here:** real gas flow, cost optimisation, nonlinear programming in GAMS with CONOPT and IPOPT, differential equations.

## How the model works

1. Darcy-Weisbach with the friction of Colebrook and White gives the distance until the pressure has fallen. The density of the real gas comes from the virial equation.
2. The power of a compressor follows from adiabatic compression with the mean compressibility.
3. The model tries the pressure before the next station until the cost is lowest.
4. GAMS solves the same question as a nonlinear program, and ode45 follows the pressure along the pipe.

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
python model.py --mt 2.5 --power 80 --hours 6000
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 15 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CONOPT | 4 |
| GAMS IPOPT | 4 |
| GNU Octave | 5 |
| MATLAB | not run yet |
| CoolProp | 2 |

GAMS solves the whole question as one nonlinear program. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- One straight pipe of 48 inch at 80 bar, without branches, hills or old pipes of different sizes.
- Assumed: 6 % interest, 40 years, power at 100 EUR/MWh, 15 million EUR per station on top of the machines.
- The number of stations is not rounded, so it is an average.
- At 13 GW the model needs 162 MW of compressors per 1,000 km. The European Hydrogen Backbone published 190 to 330 MW, so my value is probably a little low.

## Sources

- [1,900 km in Italy: Hydrogen Fuel News](https://www.hydrogenfuelnews.com/snam-advances-1900-km-hydrogen-infrastructure/8575223)
- [Pipeline costs: European Hydrogen Backbone, in Argus](https://www.argusmedia.com/en/news/2204950-european-gas-operators-expand-hydrogen-plan)
- [Gas properties for the comparison: CoolProp](http://www.coolprop.org)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How much hydrogen fits through an old gas pipe?](https://github.com/errajat060/hydrogen-pipeline-repurposing)
- [Where should electrolyzers stand if a power line is full?](https://github.com/errajat060/electrolyzers-power-grid-congestion)
- [How long do trucks wait at a hydrogen station?](https://github.com/errajat060/hydrogen-truck-station-queue)
- [Hydrogen by pipeline or made on site?](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)
- [Hydrogen for trains and buses in an Italian valley](https://github.com/errajat060/italy-h2-valley-rail-refueling-opt)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/italy-hydrogen-pipeline-compressors/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). 
