# P26 to P30: five hydrogen dispatch sites

Three sites in Germany (P26 Lausitz, P27 Ruhr area, P28 cavern corridor) and two in Italy (P29 Southern Italy with PV, P30 Northern Italy hub). Each is a 24-hour linear program: an electrolyzer and a hydrogen store meet a fixed daily demand at the lowest electricity cost.

**Synthetic illustrative inputs, not measured market data.** Working paper: [paper.md](paper.md), not peer reviewed.

## Run

Run everything from this folder, the scripts use relative paths.

```
python scripts/make_inputs.py      # writes data/p26_p30_inputs.json
python scripts/solve_python.py     # SciPy HiGHS, writes data/p26_p30_results_python.json and plots/
python scripts/regression.py       # 3,000 scenarios, ridge and gradient boosting
python scripts/pypsa_crosscheck.py # optional, P26 only, needs PyPSA
gams models/dispatch.gms --case=P26
```

## Results

| Site | EUR per kg H2 (power only) | Full-load hours |
|---|---|---|
| P26 Lausitz | 4.09 | 18.9 |
| P27 Ruhr area | 5.38 | 20.5 |
| P28 Cavern corridor | 5.12 | 20.9 |
| P29 Southern Italy, PV | 3.73 | 14.4 |
| P30 Northern Italy hub | 6.51 | 20.4 |

GAMS 55 and SciPy HiGHS agree within 0.05 EUR per day. MATLAB R2026b ran an ODE storage check only (no Optimization Toolbox).

## Licence

Code and text: MIT, see [LICENSE](../../LICENSE). No data of other parties is used. No ownership of the work of others is claimed.
