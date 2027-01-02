# One large electrolyzer or many small blocks on wind power?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/electrolyzer-blocks-wind-following/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/electrolyzer-blocks-wind-following/actions/workflows/tests.yml)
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

An electrolyzer cannot run at very low power. If it follows the wind, one large block must stop often. Do many small blocks help, and by how much? The model follows the wind near Papenburg through all 8,760 hours of 2025.

**Answer:** Yes. A plant with 320 MW stands still in **4,221 hours per year as one block and in 1,251 hours as eight blocks**. It makes 19,770 t of hydrogen instead of 17,434 t.

![Chart of the results](figures/result.png)

*Every bar and line comes from `results/results.json`. `python figure.py` draws the chart.*

**Read it on the website:** [English](https://errajat060.github.io/energy-modelling-projects/company-questions-8/#c36) · [Deutsch](https://errajat060.github.io/energy-modelling-projects/company-questions-8/de/#c36) · [Italiano](https://errajat060.github.io/energy-modelling-projects/company-questions-8/it/#c36) · [ਪੰਜਾਬੀ](https://errajat060.github.io/energy-modelling-projects/company-questions-8/pa/#c36)

This is a working paper by one student and not peer reviewed. I have no affiliation with the companies or authorities that are named here, and they have not endorsed this work.

## Results

| Blocks | Hours without hydrogen | Hydrogen per year | Stops per year | Lost if one block is broken |
|---|---:|---:|---:|---:|
| 1 | 4,221 | 17,434 t | 368 | 100% |
| 2 | 2,661 | 19,119 t | 356 | 29% |
| 4 | 1,730 | 19,637 t | 275 | 11% |
| 8 | 1,251 | 19,770 t | 224 | 5% |
| 16 | 1,022 | 19,802 t | 193 | 2% |

From eight to sixteen blocks, the gain is small. A lower lowest load helps one large block most.

**Skills shown here:** mixed-integer programming in GAMS, a fast rule in Python that gives the same optimum, tests by trying all cases.

## How the model works

1. The wind speed is raised to the height of the hub and turned into power with a simple power curve.
2. In every hour, as many blocks run as the wind can keep above their lowest load.
3. GAMS solves the same question for two weeks as a mixed-integer program: the number of running blocks is a whole number.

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
python model.py --blocks 4 --lowest 0.2
```

## Checked with other programs

`check.py` calculates the main numbers again and compares them with Python. 12 comparisons passed, none failed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons passed |
|---|---:|
| GAMS CPLEX | 2 |
| GAMS HIGHS | 2 |
| GNU Octave | 8 |
| MATLAB | not run yet |

GAMS solves two weeks, because this fits into a small licence. GNU Octave also runs in the tests on GitHub. To add MATLAB, open [matlab/check.m](matlab/check.m), press Run, and start `python check.py` again. Agreement checks the calculation, not a real plant.

## What is left out

- The plant gets power only from wind farms with 500 MW near the coast.
- Every block needs at least 25 % of its full load. Results for 10 % and 40 % are in the chart.
- The wind comes from one place, so it is less steady than many wind farms together.
- The time to start, the wear from stops and the price of smaller blocks are left out.

## Data

- `wind_2025.csv`: wind speed in m/s at 100 m near Papenburg, every hour of 2025 in UTC, ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0

## Sources

- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [320 MW in Emden: Siemens Energy](https://www.siemens-energy.com/global/en/home/press-releases/siemens-energy-wins-contract-for-large-scale-hydrogen-project-fr.html)

AI tools helped me with code and text. The numbers come from the code in this repository.

## Related projects

- [What does a reserve for the grid cost an electrolyzer?](https://github.com/errajat060/electrolyzer-grid-reserve-cost)
- [How much wind does green hydrogen need, matched by the month or by the hour?](https://github.com/errajat060/green-hydrogen-hourly-matching)
- [Can an offshore wind plant make hydrogen and its own water?](https://github.com/errajat060/offshore-wind-hydrogen-water)
- [How does a PEM electrolyzer behave, from the cell to the plant?](https://github.com/errajat060/pem-electrolyzer-model)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)

## Questions

Did you find a mistake, or do you have a question? [Open an issue](https://github.com/errajat060/electrolyzer-blocks-wind-following/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write). If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

My code and text: [MIT licence](LICENSE). The data in `data/` belongs to its sources and is shared under CC BY 4.0.
