# How much hydrogen fits through an old gas pipe?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-pipeline-repurposing/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-pipeline-repurposing/actions/workflows/tests.yml)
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

Germany wants to use old gas pipes for hydrogen. Their walls are rougher than those of a new pipe, and hydrogen is much lighter than natural gas. How much energy still gets through? The model follows the pressure over 100 km, from 80 to 60 bar.

**Answer:** A repurposed pipe of 0.98 m carries **13.1 GW of hydrogen, 10% less than a new one** with 14.6 GW. The same repurposed pipe carries 17.0 GW of methane, so hydrogen brings 23% less energy.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/p31-p35/#p33) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/p31-p35/de/#p33) · [Italiano](https://errajat060.github.io/energy-modelling-projects/p31-p35/it/#p33) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/p31-p35/pa/#p33)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Wall of the pipe | Hydrogen | Methane | Speed of the hydrogen at the end |
|---|---:|---:|---:|
| new (0.01 mm) | 14.6 GW | 19.2 GW | 33 m/s |
| repurposed (0.05 mm) | 13.1 GW | 17.0 GW | 29 m/s |
| rough (0.1 mm) | 12.3 GW | 16.0 GW | 27 m/s |

At a lower pressure, from 60 to 40 bar, the repurposed pipe carries only 11.1 GW of hydrogen.

**Skills shown here:** real gas flow, differential equations, nonlinear programming in GAMS with CONOPT and IPOPT.

## How the model works

1. Darcy-Weisbach with the friction of Colebrook and White, and real gas density from the virial equation.
2. The density is integrated over the pressure, so the largest flow comes from one equation.
3. GAMS solves the same pipe as a nonlinear program with 100 segments, and ode45 follows the pressure as a differential equation.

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
python model.py --diameter 0.7 --roughness 0.05
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 13 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CONOPT | 3 |
| GAMS IPOPT | 3 |
| GNU Octave | 3 |
| MATLAB | not run yet |
| CoolProp | 4 |

GAMS solves the whole pipe. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- One straight pipe at 10 degrees Celsius, without compressors, valves or hills.
- The roughness of the walls is assumed.
- Methane stands for natural gas.
- Whether the steel of an old pipe is safe for hydrogen is a different question and not part of this model.

## Sources

- [Gas properties for the comparison: CoolProp](http://www.coolprop.org)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [Hydrogen by pipeline or made on site?](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [Why does a hydrogen vessel get hot when it is filled?](https://github.com/errajat060/compressed-hydrogen-bunkering)
- [Hydrogen for trains and buses in an Italian valley](https://github.com/errajat060/italy-h2-valley-rail-refueling-opt)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-pipeline-repurposing/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). 
