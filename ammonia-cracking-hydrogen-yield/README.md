# How much hydrogen is left when ammonia is split?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/ammonia-cracking-hydrogen-yield/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/ammonia-cracking-hydrogen-yield/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](model.py)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](model.py)
[![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](gams/model.gms)
[![CPLEX](https://img.shields.io/badge/solver-CPLEX-052FAD)](check.py)
[![HiGHS](https://img.shields.io/badge/solver-HiGHS-2e7d32)](check.py)
[![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](matlab/check.m)
[![CoolProp](https://img.shields.io/badge/CoolProp-00695C)](check.py)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py)
[![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)](tests/test_model.py)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](.github/workflows/tests.yml)

Hydrogen can travel by ship as ammonia, but at the port the ammonia must be split again, and this takes heat. A test plant in Gelsenkirchen is planned for up to 28 t of ammonia per day and up to 4 t of hydrogen. The ammonia holds about 5 t. Where is the rest?

**Answer:** **If the heat comes from the hydrogen itself, at least 20% of it is burned, and 3.99 of 4.97 t are left.** With losses that I assume as usual, 3.77 t are left.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-5/#c23) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-5/de/#c23) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-5/it/#c23) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-5/pa/#c23)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Plant | Gases leave at | Heat that is lost | Hydrogen burned | Hydrogen left per day |
|---|---:|---:|---:|---:|
| No losses | 25 °C | 0% | 19.7% | 3.99 t |
| Good | 100 °C | 5% | 22.0% | 3.88 t |
| Usual | 150 °C | 10% | 24.1% | 3.77 t |
| Poor | 250 °C | 20% | 29.1% | 3.52 t |

With electric heat instead, 1 kg of hydrogen needs about 7.2 kWh before losses. If demand is 40 % higher in winter and 40 % lower in summer, a plant that always runs at the same speed needs a store for 46 days of use.

**Skills shown here:** energy balance of a chemical reaction, thermochemical data, seasonal storage, checks with CoolProp.

## How the model works

1. The heat has three parts: boil the ammonia and warm it up, split it, and warm up the nitrogen and hydrogen that leave.
2. Heat of the reaction and heat capacities come from the NIST Chemistry WebBook.
3. The model divides the heat by the energy in the hydrogen. Losses go up with the temperature of the gases and the heat through the walls.
4. GAMS solves the store between a steady plant and a demand with seasons as a linear program. CoolProp checks the heat to boil ammonia and to warm the gases.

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
python model.py --out 200 --loss 0.15 --tonnes 100
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 14 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 3 |
| GAMS HiGHS | 3 |
| GNU Octave | 5 |
| MATLAB | not run yet |
| CoolProp | 3 |

GAMS solves the store for three seasons. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- All ammonia is split. Real plants leave a small rest that must be removed.
- The losses are my assumptions. I do not know how the real plant is heated.
- The power for pumps, compressors and cleaning is left out.
- The demand follows a simple cosine over the year.

## Sources

- [Test plant in Gelsenkirchen: Uniper](https://www.uniper.energy/about-uniper/projects/energy-transformation-hub-rhein-ruhr)
- [Heat values: NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7664417&Type=JANAFG&Table=on)
- [Gas properties for the comparison: CoolProp](http://www.coolprop.org)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [Does a metal hydride tank need a heater?](https://github.com/errajat060/metal-hydride-tank-heat-transfer)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [From which distance is liquid hydrogen cheaper on the road than compressed hydrogen?](https://github.com/errajat060/hydrogen-truck-liquid-or-gas)
- [How much power does an alkaline plant need at part load?](https://github.com/errajat060/alkaline-electrolysis-plant-balance)
- [Can the waste heat of an electrolyzer warm homes?](https://github.com/errajat060/electrolyzer-waste-heat-district-energy)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/ammonia-cracking-hydrogen-yield/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). 
