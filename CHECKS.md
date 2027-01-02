# Which results were run again

On 30 December 2026 I ran the calculations again on fresh copies of the repositories and compared them with the published numbers.
MATLAB was not available for this rerun. Where a project has MATLAB results, they come from an earlier run.

| Project | Run again with | Result |
|---|---|---|
| `electrolyzer-day-ahead-market-2025` | Python, GAMS | Same as published |
| `alkaline-electrolysis-plant-balance` | Python, GAMS | Same as published |
| `high-pressure-aem-stack-design` | Python, GAMS | Same as published; largest relative change 0.0000002. GAMS finds no solution at 100 bar, as stated in the project |
| `metal-hydride-compressor-screening` | Python, GAMS | Same as published |
| `hydrogen-pipeline-vs-onsite-germany` | Python (ten cases), GAMS | Same costs and plant sizes. The on-site case found another hourly schedule with the same cost |
| `co2-price-investment-gams` | GAMS, Python | Both agree for the zero, medium and high CO2 price |
| `risk-averse-investment-planner-gams` | Python only | Matches the README. The GAMS file reads Excel and could not run on this computer |
| `solar-hydrogen-microgrid-sizing` | Python, GAMS | Both agree |
| `electrolyzer-waste-heat-district-energy` | Python, GAMS | Both agree |
| `compressed-hydrogen-bunkering` | Python, Octave | Checks pass |
| `hydrogen-dri-steel-balance` | Python, Octave | Checks pass |
| `offshore-wind-hydrogen-water` | Python | Checks pass |
| `italy-h2-valley-rail-refueling-opt` | Python, GAMS | Checks pass |
| `pem-electrolyzer-model` | Python examples, GAMS dispatch | All run without errors |

Not run again: the time step comparison of the pipeline study.

## The same model with different solvers

On 31 December 2026 I solved these GAMS models again, each time with another solver. The lowest cost was the same with every solver listed, to at least six digits.

| Project | Solvers | Lowest cost, in the unit of the GAMS file |
|---|---|---|
| `electrolyzer-day-ahead-market-2025`, `model.gms` | CPLEX, HiGHS, CBC, SoPlex, CONOPT, IPOPT | 6,203,974 |
| `hydrogen-pipeline-vs-onsite-germany`, `model.gms` | CPLEX, HiGHS, CBC, SoPlex, CONOPT, IPOPT | 121,964,633 and 223,191,460 |
| `co2-price-investment-gams`, three CO2 prices | CPLEX, HiGHS, CBC, SoPlex, CONOPT, IPOPT | 2,067,624, 2,625,981 and 2,700,090 |
| `italy-h2-valley-rail-refueling-opt`, published day | CPLEX, HiGHS, CBC, SoPlex, CONOPT, IPOPT | 770.70 EUR |
| `electrolyzer-waste-heat-district-energy` | CPLEX, HiGHS, CBC, SoPlex, CONOPT, IPOPT | 1,003.22 |
| `solar-hydrogen-microgrid-sizing` | CPLEX, HiGHS, CBC, SoPlex, CONOPT, IPOPT | 19.1586 |
| `pem-electrolyzer-model`, planned day | CPLEX, HiGHS, CBC, SCIP | 1,940.41 EUR |
| `metal-hydride-compressor-screening` | CPLEX, HiGHS, CBC | same in all four cases |

The two nonlinear models, `high-pressure-aem-stack-design` and `alkaline-electrolysis-plant-balance`, were solved with CONOPT only. MATLAB was not available. Gurobi, Xpress and MOSEK had no licence here.

The sums in the six case studies on the hub give the same numbers in Python, GAMS and Octave: [checks/case_studies.gms](checks/case_studies.gms), [checks/case_studies.m](checks/case_studies.m).

The five new models in [studies](studies) were solved twice on 31 December 2026: two of them in Python and in GAMS with CPLEX, HiGHS, CBC, SoPlex, CONOPT and IPOPT, three of them in Python and Octave. The numbers agree, see [studies/README.md](studies/README.md).

## C01 to C05: five questions behind public hydrogen projects

1 January 2027, see [studies/c01-c05](studies/c01-c05). 28 comparisons, 28 passed, 0 failed. The models were calculated a second time with GAMS and GNU Octave, and hydrogen was compared with CoolProp. I also ran the models in MATLAB.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 3 | 3 |
| GAMS HIGHS | 3 | 3 |
| GAMS CBC | 1 | 1 |
| GAMS CONOPT | 2 | 2 |
| GAMS IPOPT | 1 | 1 |
| GNU Octave | 7 | 7 |
| MATLAB | 7 | 7 |
| Python, HiGHS | 1 | 1 |
| Python, by hand | 1 | 1 |
| CoolProp | 2 | 2 |

## C06 to C10: five more questions behind public projects

1 January 2027, see [studies/c06-c10](studies/c06-c10). 26 comparisons, 26 passed, 0 failed. The models were calculated a second time with GAMS and GNU Octave, and hydrogen was compared with CoolProp. I also ran the models in MATLAB.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 4 | 4 |
| GAMS HIGHS | 5 | 5 |
| GNU Octave | 7 | 7 |
| MATLAB | 7 | 7 |
| Python, exact mean | 1 | 1 |
| Python, by hand | 1 | 1 |
| CoolProp | 1 | 1 |

## C11 to C15: questions behind projects of car makers and the power grid

1 January 2027, see [studies/c11-c15](studies/c11-c15). 22 comparisons, 22 passed, 0 failed. The models were calculated a second time with GAMS and with another method in Python. I also ran the models in MATLAB. GNU Octave is not installed on this computer, so it is not counted as passed.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 6 | 6 |
| GAMS HIGHS | 6 | 6 |
| GNU Octave | – | – |
| MATLAB | 8 | 8 |
| Python, HiGHS | 1 | 1 |
| Python, by hand | 1 | 1 |

## C16 to C20: questions about hydrogen storage, pipelines and turbines

1 January 2027, MATLAB and GAMS again on 2 January 2027, see [studies/c16-c20](studies/c16-c20). 29 comparisons, 29 passed, 0 failed. The models were calculated a second time with GAMS, GNU Octave and with another method in Python. I also ran the models in MATLAB.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 6 | 6 |
| GAMS HIGHS | 5 | 5 |
| GNU Octave | 8 | 8 |
| MATLAB | 8 | 8 |
| Python, by stretches | 1 | 1 |
| Python, by hand | 1 | 1 |

## C21 to C25: questions about slow plants, ammonia and long pipes

2 January 2027, see [studies/c21-c25](studies/c21-c25). 19 comparisons, 19 passed, 0 failed. The models were calculated a second time with GAMS, MATLAB and with another method in Python.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 3 | 3 |
| GAMS HIGHS | 3 | 3 |
| MATLAB | 12 | 12 |
| Python, by hand | 1 | 1 |

## C36 to C40: questions behind green hydrogen for industry

2 January 2027, see [studies/c36-c40](studies/c36-c40). 30 comparisons, 30 passed, 0 failed. The models were calculated a second time with GAMS and GNU Octave, and the power for compression was compared with CoolProp. The hourly models run in GAMS for two weeks, so that they fit into the free licence. GNU Octave calculates the full year. MATLAB has not been run yet and is not counted.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 7 | 7 |
| GAMS HIGHS | 7 | 7 |
| GNU Octave | 15 | 15 |
| CoolProp | 1 | 1 |

## C31 to C35: questions about ports, borders and mountain roads

2 January 2027, see [studies/c31-c35](studies/c31-c35). 26 comparisons, 26 passed, 0 failed. The models were calculated a second time with GAMS and GNU Octave, and the heat of the steam was compared with CoolProp. The hourly models of C31 and C34 run in GAMS for two weeks, so that they fit into the free licence. MATLAB has not been run yet and is not counted.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 6 | 6 |
| GAMS HIGHS | 6 | 6 |
| GNU Octave | 13 | 13 |
| CoolProp | 1 | 1 |

## C26 to C30: questions about the energy change in Lusatia

2 January 2027, see [studies/c26-c30](studies/c26-c30). 27 comparisons, 27 passed, 0 failed. The models were calculated a second time with GAMS and MATLAB. The hourly models of C26, C27 and C29 run in GAMS for two weeks, so that they fit into the free licence. The store in C27 was compared only there, because MATLAB checks C27 without a store.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 7 | 7 |
| GAMS HIGHS | 7 | 7 |
| MATLAB | 13 | 13 |

## TC-01 to TC-04: four studies on metal hydrides

1 January 2027, see [studies/tc01-tc04](studies/tc01-tc04). 18 comparisons, 18 passed, 0 failed. The models were written a second time for GNU Octave and GAMS, the gas values were compared with CoolProp, and the energy balance was checked. COMSOL has not been run: the input values and steps for it are in the repository, and it is not counted as passed. There are no own lab measurements.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CONOPT | 3 | 3 |
| GAMS IPOPT | 3 | 3 |
| GNU Octave | 7 | 7 |
| Python, finer grid | 1 | 1 |
| Python, energy balance | 2 | 2 |
| CoolProp | 2 | 2 |
| COMSOL | – | – |

## P31 to P35: five studies on Germany

40 comparisons on 1 January 2027, none failed. Python (SciPy with HiGHS) is the reference, see [studies/p31-p35](studies/p31-p35).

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

GAMS solved two weeks of prices or price groups, because the free licence is small. Octave calculated P31 and P34 for the whole year without a solver. The MATLAB file `models/checks.m` was run in GNU Octave, not in MATLAB. P32 and P35 over the whole year were solved in Python only.

## P26 to P30: five hydrogen dispatch sites

Synthetic illustrative inputs, not measured market data. Each site is a 24-hour linear program, see [studies/p26-p30](studies/p26-p30).

| Tool | What was run | Result |
|---|---|---|
| GAMS 55 (CPLEX) | `models/dispatch.gms` for P26 to P30 | all five optimal |
| Python 3.14, SciPy 1.18 (HiGHS) | `scripts/solve_python.py` | same lowest cost as GAMS within 0.05 EUR per day |
| PyPSA 1.4.0 with HiGHS | `scripts/pypsa_crosscheck.py`, P26 only | 57,236.13 EUR (GAMS 57,236.17 EUR) |
| scikit-learn 1.9 | `scripts/regression.py`, 3,000 scenarios, 5-fold cross-validation | held-out R² 0.989 (ridge degree 2), 0.996 (degree 3), 0.976 (gradient boosting) |
| MATLAB R2026b | ODE storage check only | end storage 795.2 MWh; the Optimization Toolbox is not installed, so no LP result |

## What this does not show

The same answer from two programs shows that the equations were solved correctly. It does not show that the assumptions are right. None of the models is validated with a real plant.
