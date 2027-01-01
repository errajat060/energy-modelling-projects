# Optimal Electrolyzer Dispatch for Five Hydrogen Sites in Germany and Italy: LP Solutions and a Surrogate Regression

**Author:** Rajat Kumar (errajat060) · **Status:** Working paper, not peer reviewed · **Code licence:** MIT

## Abstract
We formulate a 24-hour linear program (LP) that schedules a grid- and PV-supplied electrolyzer with hydrogen storage to meet a fixed daily offtake at minimum electricity cost. Five stylised sites are solved: three in Germany (P26 Lausitz, P27 Ruhr, P28 cavern corridor) and two in Italy (P29 southern PV, P30 northern hub). All five cases solve to optimality in GAMS 55 and in SciPy/HiGHS, with objectives agreeing to within 0.05 EUR per day. Electricity cost ranges from 3.73 to 6.51 EUR/kg H2. A cubic ridge-regression surrogate trained on 3,000 solved scenarios reproduces the LP cost with held-out R² = 0.996 (MAE 0.07 EUR/kg). **All inputs are synthetic and illustrative; results are not forecasts of real market outcomes.**

## 1. Model
Decision variables: electrolyzer power x_t (MW, 0 ≤ x_t ≤ C) and storage level s_t (kg, 0 ≤ s_t ≤ S_max), t = 1…24.

- Objective: minimise Σ_t p_t · x_t, where p_t is the grid price scaled by (1 − PV share_t).
- Balance: s_t = s_{t−1} + (1000 / e) · x_t − d_t, with e the specific consumption (kWh/kg, stack plus compression) and d_t the hourly offtake.
- Cyclic condition: s_24 ≥ s_0, so storage is not drained over the day.

Scope limits: no part-load efficiency curve, ramping, degradation, capex, water or grid fees. Cost is electricity only.

## 2. Cases (synthetic inputs)
| ID | Site | Cap (MW) | kWh/kg | Storage (kg) | Offtake (kg/day) | PV share peak |
|---|---|---|---|---|---|---|
| P26 | Lausitz (DE) | 40 | 54 | 6,000 | 14,000 | 0.35 |
| P27 | Ruhr (DE) | 60 | 56 | 4,000 | 22,000 | 0.15 |
| P28 | Cavern corridor (DE) | 50 | 58 | 20,000 | 18,000 | 0.20 |
| P29 | Southern Italy PV (IT) | 45 | 54 | 5,000 | 12,000 | 0.70 |
| P30 | Northern Italy hub (IT) | 35 | 55 | 3,500 | 13,000 | 0.25 |

Price profiles are sinusoidal daily shapes with noise around site-specific means (95–135 EUR/MWh). They are **not** SMARD, Bundesnetzagentur or Terna data.

## 3. Results
| ID | Electricity cost (EUR/kg) | Full-load hours/day |
|---|---|---|
| P26 | 4.09 | 18.9 |
| P27 | 5.38 | 20.5 |
| P28 | 5.12 | 20.9 |
| P29 | 3.73 | 14.4 |
| P30 | 6.51 | 20.4 |

GAMS 55 returned *Optimal* for all five; objectives match HiGHS within rounding of the input files (e.g. P26: 57,236.17 vs 57,236.13 EUR). The southern-Italy case is cheapest because its assumed 70% PV share cuts the effective price at midday. The northern-Italy hub is costliest because of its higher mean price and low PV share.

## 4. Surrogate regression
3,000 random scenarios (mean price 70–150, daily price amplitude 10–60, PV peak 0–0.8, capacity 25–80 MW, 50–60 kWh/kg, storage 2–20 t, offtake 8–24 t/day) were solved and split 75/25.

| Model | 5-fold CV R² | Held-out R² | Held-out MAE (EUR/kg) |
|---|---|---|---|
| Ridge, degree 2 | 0.989 | 0.989 | 0.109 |
| Ridge, degree 3 | 0.996 | 0.996 | 0.070 |
| Gradient boosting | 0.976 | 0.976 | 0.165 |

Gradient-boosting importance ranks mean price (0.50), PV peak (0.19) and offtake (0.13) highest. The high R² is expected: the LP cost is a smooth, near-deterministic function of these inputs. It shows the surrogate is an accurate emulator of this model, not that the model matches reality. Scores are reported as measured; no tuning on the test set.

## 5. Software and environment
GAMS 55 (LP), Python 3.14 with SciPy 1.18 (HiGHS), scikit-learn 1.9 and Matplotlib (regression, figures), Playwright 1.66 Chromium (site preview). Apple M2 MacBook, macOS 27.3.1, on AC power. MATLAB R2026b ran an ODE storage check only (end storage 795.2 MWh, ramp penalty 428.9); the Optimization Toolbox is not installed, so no LP results come from MATLAB.

## 6. Limitations and next steps
Synthetic prices, one day, electricity-only cost and a single LP structure. Next: replace profiles with openly licensed data (with attribution), add part-load efficiency, degradation and capex for an LCOH, and run multi-day storage cycling.

## Notes on data and licences
Original code and text: MIT. No third-party data is used in this draft. If SMARD.de / Bundesnetzagentur data is added later, it will be attributed under CC BY 4.0. No ownership is claimed over others' work.

Files: `models/gams/dispatch.gms`, `scripts/make_inputs.py`, `scripts/solve_python.py`, `scripts/regression.py`, `plots/p26_p30_benchmarks.png`, `plots/p26_p30_regression.png`.
