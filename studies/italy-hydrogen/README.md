# Five Italy-inspired hydrogen screening models

These are illustrative calculations, not project designs, measured results, forecasts or claims about the operators. Only the capacities and fleet counts explicitly linked below come from the cited sources. All operating profiles, distances, efficiencies, water factors and energy requirements are assumptions for these examples. The website sliders vary these assumptions to compare flexible scenarios; they do not simulate hourly dispatch or demonstrate operational feasibility.

| Model | Question | Example assumptions and result |
|---|---|---|
| Mantova solar | How much hydrogen could solar electricity support? | 13 MW PV, 1,500 kWh/kW/year, 10 MW electrolyzer, 4,000 h and 52 kWh/kg give an **upper bound** of 375 t/year. This assumes perfect alignment and excludes losses and other electricity. |
| Valcamonica rail | How much hydrogen might 14 trains need? | 300 km/train/day, 0.22 kg/km and 330 days give 304.9 t/year. Mileage and consumption are invented, not the actual fleet's values. |
| Mantova buses | What is the daily fuel demand for six buses? | 250 km/bus/day and 8 kg/100 km give 120 kg/day. Actual routes and consumption differ. |
| Mantova vessel | How much hydrogen might a river vessel use? | 600 kWh/day net electric propulsion, 50% fuel-cell efficiency and 33.33 kWh/kg lower heating value give 36.0 kg/day. Loads and efficiency are assumptions. |
| Puglia water | How much process water might 160 MW of electrolysis need? | 4,000 full-load hours, 52 kWh/kg and 12 L/kg gross process water give about 147,692 m³/year. Water treatment, cooling, water source and local availability require separate study. |

Sources for context, not for the illustrative assumptions:

- [European Commission: HyMantoValley](https://managenergy.ec.europa.eu/managenergy-discover/managenergy-news/hymantovalley-building-green-hydrogen-ecosystem-po-valley-2024-11-12_en) describes a 10 MW electrolyzer, 13 MW solar plant and six buses, with transport applications.
- [Italian Ministry of Infrastructure and Transport](https://mit.gov.it/comunicazione/news/trasporti-presentato-il-primo-treno-italiano-idrogeno-che-viaggera-valcamonica) describes the planned 14-train H2iseO fleet.
- [European Hydrogen Observatory](https://observatory.clean-hydrogen.europa.eu/hy2infra/ws1-large-scale-electrolysis/pghyv-srl-apulia-green-hydrogen-valley-project-it49) describes planned 60 MW and 100 MW plants in Apulia.

Run `python studies/italy-hydrogen/italy_hydrogen.py` and `python -m unittest discover -s tests -p 'test_italy_hydrogen.py'`.

The models use Python's standard library and were run with Miniconda Python. MATLAB, GAMS and other solvers were not used for these models and the results have not been independently verified in those programs. Code: MIT.
