# P31 to P35: five studies on hydrogen in Germany

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CPLEX solver](https://img.shields.io/badge/CPLEX%20solver-052FAD)](check.py) [![HiGHS solver](https://img.shields.io/badge/HiGHS%20solver-2e7d32)](check.py) [![CBC solver](https://img.shields.io/badge/CBC%20solver-455A64)](check.py) [![SoPlex solver](https://img.shields.io/badge/SoPlex%20solver-5D4037)](check.py) [![CONOPT solver](https://img.shields.io/badge/CONOPT%20solver-6A1B9A)](check.py) [![IPOPT solver](https://img.shields.io/badge/IPOPT%20solver-AD1457)](check.py) [![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](models/checks.m) [![CoolProp](https://img.shields.io/badge/CoolProp-00695C)](check.py)

Working paper, not peer reviewed. What does the new hydrogen network cost per kilogram? When does power beat gas? Five small models answer such questions with the measured German power prices of 2025. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/p31-p35/).

![Results of the five studies](../../docs/figures/p31_p35_provenance_gate.png)

## Results

- **P31 What the core network costs per kg.** At 4,000 hours of use a year, entry and exit together cost about 0.51 EUR/kg. With steady use all year it is 0.23 EUR/kg. Booking less than full power would only pay from about 215 EUR, 8 times the tariff of 2027.
- **P32 Hydrogen from power or from gas.** With gas at 40 EUR/MWh and CO₂ at 80 EUR/t, power makes 20 % of the hydrogen. Over all 15 price cases it is 16 to 29 %.
- **P33 Old gas pipe or new hydrogen pipe.** Over 100 km, from 80 to 60 bar, a new pipe of 0.98 m carries 14.6 GW of hydrogen and a repurposed one 13.1 GW, 10 % less. The same repurposed pipe carries 17.0 GW of methane, so hydrogen brings 23 % less energy.
- **P34 Bidding with stack wear.** If hydrogen is worth 4 EUR/kg, the highest useful bid falls from 74.6 to 68.4 EUR/MWh once wear is counted. The plant runs 1,942 instead of 2,387 hours and earns 3.8 % more over the year.
- **P35 How much storage a factory needs.** A store for 6 hours lowers the electricity cost from 4.79 to 3.79 EUR/kg. With 24 hours it is 3.63 EUR/kg, so most of the saving comes from the first hours. In 8 of 10 random cases, 6 hours save between 16 and 42 %.

## What is assumed

- **P31 What the core network costs per kg.** Capacity is counted with the higher heating value. With the lower heating value it would be 0.44 instead of 0.51 EUR/kg. The electrolyzer has no store and pays only the power price and the entry tariff.
- **P32 Hydrogen from power or from gas.** Running costs only, no plant costs. Gas from 20 to 60 EUR/MWh and CO₂ from 60 to 120 EUR/t are assumptions, not forecasts.
- **P33 Old gas pipe or new hydrogen pipe.** One straight pipe at 10 °C without compressors. The roughness of 0.01, 0.05 and 0.1 mm is assumed. It is not a model of a real pipeline.
- **P34 Bidding with stack wear.** Stack at 500 EUR/kW for 80,000 hours, one start counts as five hours of wear. With 300 to 700 EUR/kW and 60,000 to 100,000 hours the bid is 63 to 72 EUR/MWh. The plan knows all prices in advance.
- **P35 How much storage a factory needs.** The electrolyzer is 1.5 times as large as the steady demand. The 200 random cases vary size, efficiency and season. The cost of the store is not included and the plan knows all prices in advance.

## Run it

```bash
./run_all.sh
```

It calculates the results, draws the figure and compares them with GAMS, MATLAB or Octave, and CoolProp if they are installed. A missing program is reported as SKIP, never as PASS. The script ends with an error if one comparison fails.

| File | Content |
|---|---|
| `models.py` | the five models |
| `check.py` | second calculation and comparison |
| `models/*.gms`, `models/checks.m` | the same models in GAMS and MATLAB language |
| `data/results.json`, `data/checks.json` | all results and all comparisons |
| `data/p31_p35_provenance.json` | source and status of each study |

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 4 | 4 |
| GAMS HIGHS | 4 | 4 |
| GAMS CBC | 4 | 4 |
| GAMS SOPLEX | 4 | 4 |
| GAMS CONOPT | 7 | 7 |
| GAMS IPOPT | 7 | 7 |
| GNU Octave | 6 | 6 |
| CoolProp | 4 | 4 |

## Sources and licence

- Power prices: Bundesnetzagentur, [SMARD.de](https://www.smard.de), CC BY 4.0, file `../prices_2025.csv`.
- Tariff: [Bundesnetzagentur, 14 July 2025](https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2025/20250714_Hochlauf.html), value for 2027 from the [notice of Thyssengas](https://thyssengas.com/fileadmin/user_upload/Thysssengas_Dateien/_downloads/wasserstoff/Hinweis_zu_Entgelt_gemaess_WANDA_und_KOSMO_Thyssengas_2027.pdf).
- Gas properties for the comparison: [CoolProp](http://www.coolprop.org).

My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. The tariff belongs to the Bundesnetzagentur and the network to its operators. I have no link to them.
