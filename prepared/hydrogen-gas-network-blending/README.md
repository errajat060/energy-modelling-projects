# How many homes does a gas network need to take solar hydrogen?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-gas-network-blending/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-gas-network-blending/actions/workflows/tests.yml)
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

In Sestu in Sardinia, hydrogen from solar power is mixed into a town gas network, with a goal of 20 % by volume. The sun is strong in summer, but homes need most of their gas in winter. How many homes must be connected so that no hydrogen is left over? The model uses the weather of every hour of 2025.

**Answer:** **About 5,780 homes at 20 % by volume.** The mean of the year would suggest only 1,753. With a limit of 5 %, it takes about 25,936 homes.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-4/#c19) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-4/de/#c19) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-4/it/#c19) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-4/pa/#c19)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Highest share by volume | Share of the energy | Homes needed |
|---|---:|---:|
| 5% | 1.6% | 25,936 |
| 10% | 3.2% | 12,498 |
| 20% | 7.0% | 5,780 |

Without the tank for 550 kg, 10,982 homes are needed at 20 %, and with 2,000 kg still 5,025. With half of the homes, 27% of the hydrogen finds no place. At 20 % by volume, each cubic metre holds 14% less energy, so the gas bill must take the mix into account.

**Skills shown here:** hourly simulation with a store, gas properties, solar power model, linear programming in GAMS.

## How the model works

1. Sun and temperature in Sestu give the power of 1 MW of panels. Electrolyzers with 0.5 MW follow it.
2. The gas need of a home follows the cold of the day for heating, and a fixed daily pattern for hot water and cooking.
3. The network takes as much hydrogen as the limit allows, and the rest waits in the tank. The model follows the tank for two years in a row and counts the second one.
4. It halves an interval until it finds the smallest number of homes. GAMS solves two weeks in July as a linear program.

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
python model.py --limit 0.1 --tank 1000 --size 2
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 8 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 1 |
| GAMS HiGHS | 1 |
| GNU Octave | 6 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- Assumed: 250 m³ of gas per home and year for hot water and cooking, 450 m³ for heating. Shops and factories are left out.
- The model makes 26 t per year. Italgas names about 21 t, so my value is probably too high.
- The mix is the same in the whole network and changes at once.
- The limits for appliances and pipes are not part of this model.

## Data

- `weather_2025.csv`: temperature in degrees Celsius and sun in W/m² in Sestu, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [Plant, tank and goal in Sestu: Italgas](https://www.italgas.it/en/innovation/hyround/hydrogen-in-sestus-digitally-native-network)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [How big must a solar and hydrogen island grid be?](https://github.com/errajat060/solar-hydrogen-microgrid-sizing)
- [How much hydrogen fits through an old gas pipe?](https://github.com/errajat060/hydrogen-pipeline-repurposing)
- [What does a long hydrogen pipeline through Italy cost, and where do the compressors stand?](https://github.com/errajat060/italy-hydrogen-pipeline-compressors)
- [What does a hydrogen cavern save, and when is a large one needed?](https://github.com/errajat060/hydrogen-cavern-storage-value)
- [Hydrogen for trains and buses in an Italian valley](https://github.com/errajat060/italy-h2-valley-rail-refueling-opt)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/hydrogen-gas-network-blending/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
