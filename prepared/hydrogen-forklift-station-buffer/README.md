# How much does a store help a hydrogen station for forklifts?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-forklift-station-buffer/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-forklift-station-buffer/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](model.py)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](model.py)
[![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](model.py)
[![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](gams/model.gms)
[![CPLEX](https://img.shields.io/badge/solver-CPLEX-052FAD)](check.py)
[![HiGHS](https://img.shields.io/badge/solver-HiGHS-2e7d32)](check.py)
[![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](matlab/check.m)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py)
[![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)](tests/test_model.py)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](.github/workflows/tests.yml)

A car plant runs 230 forklifts and tugger trains on hydrogen. If the hydrogen were made on site, all vehicles would like to fill up when a shift starts or ends. How much does a store lower the peak load, and how much CO₂ does power from the grid cause? The model uses all 8,760 hours of 2025.

**Answer:** **A store for 100 kg cuts the plant from 2.4 to 0.85 MW.** But with power from the German grid of 2025, 1 kg of hydrogen causes 17.5 kg of CO₂, and still 14.6 kg in the cleanest hours. Hydrogen from natural gas causes 9.0 kg.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-3/#c12) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-3/de/#c12) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-3/it/#c12) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-3/pa/#c12)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| When the hydrogen is made | CO₂ per kg of hydrogen | Power cost per kg |
|---|---:|---:|
| When it is used | 17.5 kg | 5.47 EUR |
| In the cheapest hours | 16.0 kg | 3.72 EUR |
| In the cleanest hours | 14.6 kg | 4.26 EUR |

The smallest plant for each store: 1.03 MW with 50 kg, 0.85 MW with 100 kg, 0.76 MW with 200 kg, 0.66 MW with 400 kg. The mean need of the week is 0.57 MW. So a store changes the peak a lot and the CO₂ only a little. Clean hydrogen needs clean power.

**Skills shown here:** station design, CO₂ of power by the hour, linear programming for a full year, sparse matrices.

## How the model works

1. The fleet fills up in two shifts on working days, with three times as many fills when a shift starts or ends.
2. For each store, the model finds the smallest plant that never lets it run empty.
3. The CO₂ of every hour comes from the measured German power generation and the factors of the Umweltbundesamt.
4. A linear program for the full year puts the work into the cheapest or the cleanest hours. GAMS solves the smallest plant and two weeks again.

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
python model.py --store 150 --vehicles 100
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 18 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 5 |
| GAMS HiGHS | 5 |
| GNU Octave | 8 |
| MATLAB | not run yet |

GAMS solves two weeks and the smallest plant for four stores. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Assumed: 1.5 kg per vehicle and working day, taken from a report on another fleet, and the same need in every week.
- For the cheap and the clean hours, the plant is twice as large as the mean need and the store holds 300 kg.
- Imports of power are left out, and no holidays are included.
- The CO₂ is the average of all power plants in each hour, not of the plant that reacts to more demand.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0
- `generation_2025.csv`: German power generation in MWh per hour by fuel, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0. `other_mwh` is all the rest, added up

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [More than 230 vehicles: BMW Group](https://www.press.bmwgroup.com/global/article/detail/T0461219EN/hydrogen-pipeline-construction-begins-bmw-group-to-integrate-plant-leipzig-into-core-hydrogen-grid)
- [Hydrogen per vehicle: Modern Materials Handling](https://www.mmh.com/article/elevating_the_fuel_cell_lift_truck_market)
- [Power for the compressor: US Department of Energy](https://www.hydrogen.energy.gov/pdfs/9013_energy_requirements_for_hydrogen_gas_compression.pdf)
- [CO₂ per kWh: Umweltbundesamt (German)](https://www.umweltbundesamt.de/system/files/medien/11850/publikationen/2026-03/16_2026_CC.pdf)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How long do trucks wait at a hydrogen station?](https://github.com/errajat060/hydrogen-truck-station-queue)
- [How much wind does green hydrogen need, matched by the month or by the hour?](https://github.com/errajat060/green-hydrogen-hourly-matching)
- [Does a larger electrolyzer pay off, and what is its oxygen worth?](https://github.com/errajat060/electrolyzer-size-and-oxygen)
- [What does a flexible electrolyzer save on the power market?](https://github.com/errajat060/electrolyzer-day-ahead-market-2025)
- [Why does a hydrogen vessel get hot when it is filled?](https://github.com/errajat060/compressed-hydrogen-bunkering)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-forklift-station-buffer/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
