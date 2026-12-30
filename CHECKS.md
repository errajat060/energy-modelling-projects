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

The same answer from two programs shows that the equations were solved correctly. It does not show that the assumptions are right. None of the models is validated with a real plant.
