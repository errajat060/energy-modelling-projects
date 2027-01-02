# Electrolysis, pyrolysis or reforming: which has the lowest energy cost?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-from-power-or-gas/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-from-power-or-gas/actions/workflows/tests.yml)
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

Hydrogen can be made from water with power, or from natural gas. Reforming gives CO₂, pyrolysis gives solid carbon. Which way has the lowest cost for energy and CO₂, and when does this change?

**Answer:** **With power at 80 EUR/MWh, energy and CO₂ cost 4.32 EUR/kg for electrolysis, 3.01 EUR/kg for pyrolysis and 2.28 EUR/kg for reforming.** Electrolysis is cheaper than pyrolysis only when power costs less than 50 EUR/MWh. In 2025 that was the case in 1,515 hours.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-2/#c07) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-2/de/#c07) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-2/it/#c07) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-2/pa/#c07)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Way | Energy and CO₂ cost | CO₂ with German power of 2025 |
|---|---:|---:|
| Electrolysis | 4.32 EUR/kg | 18.6 kg per kg |
| Pyrolysis, gives solid carbon | 3.01 EUR/kg | 3.7 kg per kg |
| Reforming of natural gas | 2.28 EUR/kg | 9.0 kg per kg |

Where the power comes from matters: electrolysis and reforming cause the same CO₂ at 166 g per kWh, and the German mix of 2025 had 344 g. If pyrolysis needs 39 kWh per kg, as some processes with plasma do, the equal price rises to 143 EUR/MWh. If the solid carbon sells for 200 EUR/t, it falls to 36 EUR/MWh.

**Skills shown here:** comparison of hydrogen routes, mass balance, CO₂ footprint, linear programming in Python and GAMS.

## How the model works

1. Each way takes a fixed amount of power and gas per kg. Electrolysis takes 54 kWh of power.
2. One molecule of methane gives two molecules of hydrogen and one atom of carbon. So pyrolysis needs 61 kWh of gas per kg of hydrogen and leaves 3.0 kg of carbon.
3. The model finds the power price at which two ways cost the same, and counts the hours of 2025 below it.
4. A linear program finds the cheapest mix if the CO₂ per kg is limited. GAMS solves it again for every limit.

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
python model.py --power 50 --gas 30 --co2 120
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 22 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 6 |
| GAMS HiGHS | 6 |
| GNU Octave | 10 |
| MATLAB | not run yet |

GAMS solves the mix for every CO₂ limit. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- The cost of the plants is left out, so this is not the full price of hydrogen.
- Assumed: gas at 35 EUR/MWh, CO₂ at 80 EUR/t, a yield of 90 % for pyrolysis and an efficiency of 75 % for reforming.
- Methane that leaks on the way from the gas field is not counted. It makes both ways with gas worse.
- The low power need of pyrolysis is a public statement of a developer and not my measurement.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Electrolyzer with 54 MW: BASF](https://www.basf.com/global/en/media/news-releases/2025/03/p-25-046)
- [Methane pyrolysis: BASF](https://www.basf.com/global/en/media/news-releases/2025/12/p-25-241)
- [Pyrolysis with plasma: Argonne National Laboratory](https://www.anl.gov/argonne-scientific-publications/pub/200535)
- [CO₂ of German power: Umweltbundesamt (German)](https://www.umweltbundesamt.de/themen/co2-emissionen-pro-kilowattstunde-strom-2025-nur)
- [CO₂ of natural gas: IPCC](https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol2.html)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How much cheap power can an electrolyzer use next to a slow gas reformer?](https://github.com/errajat060/electrolyzer-beside-gas-reformer)
- [Hydrogen by pipeline or made on site?](https://github.com/errajat060/hydrogen-pipeline-vs-onsite-germany)
- [Mass and energy balance of steel made with hydrogen](https://github.com/errajat060/hydrogen-dri-steel-balance)
- [How much wind does green hydrogen need, matched by the month or by the hour?](https://github.com/errajat060/green-hydrogen-hourly-matching)
- [Which power plants are built when CO2 gets a price?](https://github.com/errajat060/co2-price-investment-gams)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-from-power-or-gas/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
