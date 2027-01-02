# Does a metal hydride tank need a heater?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/metal-hydride-tank-heat-transfer/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/metal-hydride-tank-heat-transfer/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](model.py)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](model.py)
[![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](model.py)
[![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](matlab/check.m)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py)
[![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)](tests/test_model.py)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](.github/workflows/tests.yml)

A metal like LaNi5 stores hydrogen and gets hot when it is filled. When it is emptied, it gets cold and needs heat. Can water or air at 20 °C do both jobs, if the tank is filled at 10 bar and emptied at 1 bar?

**Answer:** **No heater is needed, but emptying is slow: with water, a layer of 10 mm is filled in 7 minutes and emptied in 47.** Pressed with graphite, it is emptied in 28 minutes. With plain air it takes about 12 hours.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/metal-hydrides/#tc-03) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/metal-hydrides/de/#tc-03) · [Italiano](https://errajat060.github.io/energy-modelling-projects/metal-hydrides/it/#tc-03) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/metal-hydrides/pa/#tc-03)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Layer | Thickness | Filled in | Emptied in |
|---|---:|---:|---:|
| plain bed, water | 5 mm | 3 min | 23 min |
| plain bed, water | 10 mm | 7 min | 47 min |
| plain bed, water | 20 mm | 21 min | 134 min |
| with graphite, water | 5 mm | 3 min | 19 min |
| with graphite, water | 10 mm | 4 min | 28 min |
| with graphite, water | 20 mm | 7 min | 49 min |
| plain bed, air | 5 mm | 53 min | 353 min |
| plain bed, air | 10 mm | 108 min | 705 min |
| plain bed, air | 20 mm | 223 min | 1,450 min |

The reason is the temperature. During filling, the metal can reach 67 °C, far above the water. During emptying, it cannot get colder than 12 °C, so only 8 degrees drive the heat into the layer.

**Skills shown here:** heat transfer with a chemical reaction, partial differential equations, numerical methods in Python and MATLAB/GNU Octave.

## How the model works

1. The layer is cut into 40 slices. Heat conduction and the speed of the reaction are solved together over time.
2. The pressure at which the metal takes up or releases hydrogen follows from its temperature.
3. The result is checked with 80 slices and with the energy balance of the whole layer.
4. GNU Octave solves the same equations with different nodes and an own method for the time steps.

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
python model.py --mm 8 --k 10 --wall 500 --water 30
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them. 10 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GNU Octave | 6 |
| MATLAB | not run yet |
| Python, finer grid | 2 |
| Python, energy balance | 2 |

GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- A flat layer without fins, tubes or a wall with its own mass.
- The gas pressure is the same everywhere in the layer, and hydrogen is an ideal gas.
- Assumed: 1,000 W/m²K for water and 20 W/m²K for air.
- The reaction data come from published experiments with LaNi5. I did no experiment of my own.

## Sources

- [Alloy data: Modi and Aguey-Zinsou (2021)](https://doi.org/10.3389/fenrg.2021.616115)
- [Reaction speed: Ranjith and Satheesh (2026)](https://doi.org/10.3389/fmech.2026.1961950)
- [Density and heat capacity: Wu et al. (2026)](https://doi.org/10.3390/ma19071308)
- [Heat conduction and pores: Wang et al. (2026)](https://doi.org/10.1016/j.icheatmasstransfer.2025.109972)
- [Graphite: Rodriguez Sanchez et al. (2003)](https://doi.org/10.1016/S0360-3199(02)00057-5)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [Can waste heat compress hydrogen without moving parts?](https://github.com/errajat060/metal-hydride-compressor-screening)
- [Why does a hydrogen vessel get hot when it is filled?](https://github.com/errajat060/compressed-hydrogen-bunkering)
- [How long do trucks wait at a hydrogen station?](https://github.com/errajat060/hydrogen-truck-station-queue)
- [Can the waste heat of an electrolyzer warm homes?](https://github.com/errajat060/electrolyzer-waste-heat-district-energy)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/metal-hydride-tank-heat-transfer/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). 
