# From which distance is liquid hydrogen cheaper on the road than compressed hydrogen?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-truck-liquid-or-gas/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-truck-liquid-or-gas/actions/workflows/tests.yml)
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

A truck carries much more hydrogen if it is liquid, but making it liquid takes a lot of power and an expensive plant. For a plant that makes 10,000 kg per day, from which distance is that worth it?

**Answer:** **From about 849 km against new trailers for 1,000 kg, and from 236 km against old trailers for 350 kg.** Making hydrogen liquid takes 11 kWh per kg, 33% of its energy. With a plant five times as large, 645 and 179 km are enough.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-8/#c39) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-8/de/#c39) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-8/it/#c39) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-8/pa/#c39)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Trailer for compressed hydrogen | Plant for 10,000 kg per day | Plant for 50,000 kg per day |
|---|---:|---:|
| 1,000 kg | 849 km | 645 km |
| 350 kg | 236 km | 179 km |

The price of the truck matters much: with 2 or 3 EUR per km instead of 2.50 EUR, the distance against new trailers is 1,061 or 707 km. For one day, 2.9 liquid trucks replace 10 new or 28.6 old ones.

**Skills shown here:** break-even analysis, real gas compression, cost scaling of plants, checks with CoolProp.

## How the model works

1. The model adds up power and plant before the first km: 11 kWh per kg for the liquefier, or three compressor stages from 30 to 500 bar with the density of the real gas.
2. The cost of the liquefier follows a power law between two values of the US Department of Energy.
3. Each km adds the cost of the truck, there and back, divided by its load. Where both lines meet, the cost is the same.
4. GAMS and GNU Octave solve the two equations again, and CoolProp checks the power of the compressor with enthalpies.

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
python model.py --day 30000 --truck 900 --road 2.2
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 14 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 4 |
| GAMS HiGHS | 4 |
| GNU Octave | 5 |
| MATLAB | not run yet |
| CoolProp | 1 |

GAMS solves the two equations of the distance. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Assumed: 2.50 EUR per km, 3,500 kg per liquid truck, 0.35 EUR/kg for the compressor, 1 USD as 1 EUR.
- Hydrogen that evaporates, the time for filling and the cost of the trailers themselves are left out.
- Old trailers need only 200 bar. The model uses 500 bar for both, which is slightly too much power for the old ones.
- Power at the mean market price of 2025, without grid fees.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Energy and cost of liquefaction: US Department of Energy](https://www.hydrogen.energy.gov/pdfs/19001_hydrogen_liquefaction_costs.pdf)
- [Electrolyzer in Leuna: Linde](https://www.linde.com/clean-energy/our-h2-technology/electrolysis-for-green-hydrogen-production)
- [Gas properties for the comparison: CoolProp](http://www.coolprop.org)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How long do trucks wait at a hydrogen station?](https://github.com/errajat060/hydrogen-truck-station-queue)
- [Wait for the hydrogen pipeline or build an own electrolyzer?](https://github.com/errajat060/hydrogen-pipeline-waiting-cost)
- [Hydrogen by pipeline or made on site?](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)
- [Why does a hydrogen vessel get hot when it is filled?](https://github.com/errajat060/compressed-hydrogen-bunkering)
- [Hydrogen for trains and buses in an Italian valley](https://github.com/errajat060/italy-h2-valley-rail-refueling-opt)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-truck-liquid-or-gas/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
