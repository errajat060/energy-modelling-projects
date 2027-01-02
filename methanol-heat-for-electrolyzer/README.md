# Can the heat of a methanol reactor make all the steam for a hot electrolyzer?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/methanol-heat-for-electrolyzer/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/methanol-heat-for-electrolyzer/actions/workflows/tests.yml)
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

Methanol can be made from CO₂ and hydrogen, and the reactor gives off heat. A high-temperature electrolyzer needs steam, but then much less power. Does the heat of the reactor make enough steam, and what does this save?

**Answer:** **No, only 34% of it. The steam takes 1.25 MWh per t of methanol, and the reactor gives 0.43 MWh.** The hot electrolyzer still lowers the energy cost from 910 to 744 EUR per t of methanol, and to 720 EUR with the heat of the reactor.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-7/#c32) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-7/de/#c32) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-7/it/#c32) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-7/pa/#c32)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Plant | Power per t of methanol | Energy cost at the mean price of 2025 | Added by 20 EUR/MWh of fees |
|---|---:|---:|---:|
| Normal electrolyzer | 10.2 MWh | 910 EUR | 204 EUR |
| Hot, all steam from gas | 7.6 MWh | 744 EUR | 151 EUR |
| Hot, with heat of the reactor | 7.6 MWh | 720 EUR | 151 EUR |

Steam from a gas boiler pays off only if power costs more than 26 EUR/MWh. In 1,230 hours of 2025 it was cheaper. Then a mix is best: the hot electrolyzer makes 34% of the hydrogen with the free heat, and a normal one makes the rest.

**Skills shown here:** heat integration, energy balance of a chemical reaction, high-temperature electrolysis, linear programming in GAMS.

## How the model works

1. CO₂ and three molecules of hydrogen give one of methanol and one of water. This sets the hydrogen, the steam and the heat per t.
2. Steam of 150 °C is made from water of 20 °C. What the reactor cannot give comes from a gas boiler.
3. The normal electrolyzer takes 54 kWh of power per kg, the hot one 40 kWh and steam.
4. GAMS finds the cheapest mix of both as a linear program. CoolProp checks the heat of the steam, and heats of formation check the heat of the reaction.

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
python model.py --power 60 --gas 45 --hot 38
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 12 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 2 |
| GAMS HiGHS | 2 |
| GNU Octave | 7 |
| MATLAB | not run yet |
| CoolProp | 1 |

GAMS solves the mix for two power prices. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Assumed: 40 kWh per kg for the hot electrolyzer, gas at 35 EUR/MWh, CO₂ at 80 EUR/t, power at the market price without fees.
- Cleaning the methanol also needs heat, so less may be left for the steam.
- The cost of the CO₂ and of both plants is left out. Hot electrolyzers are still dear and their cells age faster.
- This is not a model of the real project.

## Data

- `prices_2025.csv`: German day-ahead prices in EUR/MWh, every hour of 2025 in UTC, Bundesnetzagentur, SMARD.de, CC BY 4.0

## Sources

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Methanol project in Leuna: Fraunhofer IMWS](https://www.imws.fraunhofer.de/en/presse/pressemitteilungen/gruen-methanol-co2-wasserstoff-leuna.html)
- [CO₂ of natural gas: IPCC](https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol2.html)
- [Steam properties for the comparison: CoolProp](http://www.coolprop.org)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [Can the waste heat of an electrolyzer warm homes?](https://github.com/errajat060/electrolyzer-waste-heat-district-energy)
- [How much hydrogen is left when ammonia is split?](https://github.com/errajat060/ammonia-cracking-hydrogen-yield)
- [What can a factory do with surplus wind power?](https://github.com/errajat060/offshore-wind-surplus-steam)
- [Does a larger electrolyzer pay off, and what is its oxygen worth?](https://github.com/errajat060/electrolyzer-size-and-oxygen)
- [How much power does an alkaline plant need at part load?](https://github.com/errajat060/alkaline-electrolysis-plant-balance)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/methanol-heat-for-electrolyzer/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
