# How many hours ahead must a hydrogen plant look?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

[![Tests](https://github.com/errajat060/hydrogen-plant-foresight/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/hydrogen-plant-foresight/actions/workflows/tests.yml)
[![Paper: PDF](https://img.shields.io/badge/paper-PDF-b31b1b)](paper/paper.pdf)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](model.py)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](model.py)
[![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](model.py)
[![Solver: HiGHS](https://img.shields.io/badge/solver-HiGHS-2e7d32)](https://highs.dev)
[![GAMS](https://img.shields.io/badge/GAMS-1f4e79)](gams/one_week.gms)
[![MATLAB code](https://img.shields.io/badge/MATLAB%20code-e16737)](matlab/one_week.m)
[![Excel](https://img.shields.io/badge/Excel-217346)](results/calculator.xlsx)
[![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)](notebook.ipynb)

A hydrogen plant with solar panels, a battery and a tank decides every hour whether to buy power now or wait. It plans the next hours, does the first one and plans again. This is called a rolling horizon. I calculated all 8760 hours of 2025 to see how far such a plan has to reach.

**Result:** a plant that sees 24 hours pays 3.2 % more than one that knows the whole year. A plant that sees one hour pays 63 % more.

![Animated chart: power price, electrolyzer and hydrogen tank in one summer week, with 3 and with 24 hours of foresight](figures/animation.gif)

*Grey: the plant sees 3 hours. Blue: it sees 24 hours, makes hydrogen around noon and uses the tank in the evening.*

The question grew out of the Master's thesis of **Leonardo Belvedere** (Politecnico di Torino, 2026, supervisor Davide Papurello). Thank you. See [where the question comes from](#where-the-question-comes-from).

## New to the topic? Start here

An electrolyzer turns water and electricity into hydrogen. Electricity has a different price every hour. A tank lets the plant make hydrogen while power is cheap and deliver it later. But is power cheap now? That depends on the hours that follow, so the plant has to look ahead.

**Guess first:** Can a tank that is sixteen times larger replace foresight?

<details>
<summary>Show the answer</summary>

No. With one hour of foresight a tank of 480 kg saves only 0.5 % compared with a tank of 30 kg. The plan never sees the expensive evening, so it has no reason to fill the tank. With 48 hours the same tank saves 9 %.

</details>

Then follow the [lesson](LESSON.md) (20 minutes), try the [Excel calculator](results/calculator.xlsx) or read the [paper](paper/paper.pdf).

## Results

Power bill of 2025 with a tank of 120 kg, which is one day of demand:

| The plant sees | Bill, EUR | More than with the whole year known | Bill if leftover hydrogen counts 6 EUR/kg, EUR |
|---|---:|---:|---:|
| 1 hour | 238,544 | 63.4 % | 183,877 |
| 3 hours | 201,067 | 37.7 % | 165,766 |
| 6 hours | 174,533 | 19.5 % | 157,231 |
| 12 hours | 159,579 | 9.3 % | 152,668 |
| 24 hours | 150,742 | 3.2 % | 149,132 |
| 48 hours | 147,355 | 0.9 % | 147,069 |
| whole year | 146,010 | | |

- **Look one day ahead.** Prices follow the sun, so one day contains almost every useful price difference.
- **If you cannot, give leftover hydrogen a value.** A short plan empties the tank because hydrogen left at the end counts nothing. One line in the objective fixes much of that. With one hour of foresight it saves 23 %.
- **A large tank needs long foresight.** Above 24 hours the bill still falls for the tanks of 240 and 480 kg.

![Bill against hours of foresight](figures/fig1_horizon.png)

## One question, several programs

The same summer week (168 hours, 1344 variables), planned in one go. Every program finds the same bill, 77.276191 EUR.

| Program | Solving, s | Start to end, s | Whole year in one plan |
|---|---:|---:|---|
| Python, SciPy with HiGHS | 0.011 | 0.49 | about 1 s |
| GAMS with CPLEX | 0.008 | 0.06 | refused, demo licence |
| GAMS with HiGHS | 0.016 | 0.07 | refused, demo licence |
| GAMS with CBC | 0.010 | 0.06 | not tried |
| GAMS with SoPlex | 0.010 | 0.06 | not tried |
| Octave 8.4 with GLPK | 0.014 | 0.19 | 20 s, same bill as Python |

| Program | Strong | Weak |
|---|---|---|
| Python | Solves the full year and all 65 cases, free, plots and tests in one place | Half a second only to start and load SciPy; matrix has to be built by hand |
| GAMS | Fastest from start to end; the code reads like the equations; changing the solver takes one word | The demo licence stops at 2000 rows or columns for linear models |
| Octave and MATLAB code | Short matrix notation, one file for both programs | GLPK is about 20 times slower than HiGHS for the full year |
| Excel | Everyone can open it and change a number | Only one day and a simple rule, no optimization |

**How it was measured:** median of five runs on one processor core of a cloud computer (2.1 GHz, Linux), with Python 3.13, SciPy 1.18.1 and GAMS 55.2. For one week the solver times are so short that their order means little. The solver time covers slightly different steps in each program, so the last two columns say more. MATLAB itself was not installed on that computer. The file has a `linprog` branch for MATLAB, but only the Octave branch was run. `python compare_tools.py` repeats the measurement with the programs on your computer.

The names of these programs belong to their owners. None of them supports or endorses this project.

## Run it

```sh
python -m pip install -r requirements.txt
python -m pytest -q          # checks, a few seconds
python run_all.py            # all 65 cases, needs a while: 8760 plans per case
python figures.py            # figures and animation
python reading_page.py       # the interactive page docs/index.html
python make_excel.py         # results/calculator.xlsx
```

GAMS: open `gams/one_week.gms` and run it in the folder `gams`. The demo licence is enough. MATLAB or Octave: run `matlab/one_week.m`. In VS Code use **Terminal > Run Task**.

## The model

Every hour, with energies in kWh and hydrogen in kg:

```text
bought + solar + from battery = electrolyzer + into battery + sold
battery(t) = battery(t-1) + 0.95 * charge - discharge / 0.95
tank(t)    = tank(t-1) + electrolyzer / 52 - 5
bill       = bought * (price + 60 EUR/MWh) - sold * price
```

It is a linear program. The plan for the next H hours is solved, the first hour is carried out, and everything moves on by one hour.

| Input | Value | Origin |
|---|---|---|
| Power price and solar profile | 8760 hours of 2025, Germany | [SMARD.de](https://www.smard.de), Bundesnetzagentur, CC BY 4.0 |
| Solar plant, electrolyzer | 800 kW, 500 kW | own assumption |
| Electricity for hydrogen | 52 kWh/kg | own assumption |
| Demand | 5 kg every hour | own assumption |
| Tank, battery | 120 kg, 500 kWh with 250 kW, both half full at the start | own assumption |
| Battery efficiency | 95 % each way | own assumption |
| Fees and taxes on bought power | 60 EUR/MWh | own assumption |

## Knowledge used

- **Rolling-horizon planning** and the value of what is left at the end of a plan
- **Linear programming** with sparse matrices, 8760 connected plans per case
- **Finding a modelling mistake:** in the first version the plant could buy endless power at very negative prices and throw it away. The solver reported "unbounded". Now only solar power may stay unused, and a test guards it.
- **Checking** one model in several programs, by hand calculation and with automatic tests

## Where the question comes from

- L. Belvedere, [*Ottimizzazione di un impianto di produzione di idrogeno verde per la flessibilità energetica tramite modellazione MILP*](https://webthesis.biblio.polito.it/40025/) (Optimization of a Green Hydrogen Production Plant for Energy Flexibility Using MILP Modeling), Master's thesis, Politecnico di Torino, 2026, supervisor D. Papurello. It plans a plant with a 24-hour rolling horizon. That made me ask what other horizons would do. Licence of the thesis: CC BY-NC-ND.
- F. Nani, [*The impact of the performance degradation on the optimal design of the hydrogen systems*](https://webthesis.biblio.polito.it/34955/), Master's thesis, Politecnico di Torino, 2025, supervisors P. Marocco, M. Gandiglio, M. Santarelli and G. Humbert. I could only read the abstract. Ageing is missing in my model, and this thesis shows why it matters.

I took only the topic. The model, code, text and figures are my own, the data come from SMARD.de, and nothing was copied from the theses. The authors were not involved and do not endorse this work. All rights to the theses stay with their owners.

Journal papers on the same method are listed in the [paper](paper/paper.pdf).

## Limits

- Inside its horizon the plant knows prices and sun exactly. Real forecasts are sometimes wrong, so a real plant pays more.
- German prices, because their open licence allows it. The numbers are not valid for Italy.
- Only the power bill is counted, not the cost of the plant.
- No start-up, minimum load, ageing, compression or grid limit.
- The results are not validated with a real plant.

## Licence and tools

Code and text: [MIT](LICENSE), copyright 2026 Rajat Kumar. Data: Bundesnetzagentur, SMARD.de, CC BY 4.0, columns selected and renamed. AI tools helped with code and text. The numbers come from running the code in this repository.
