# Battery or hydrogen: which store is cheaper for how long?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ORCID](https://orcid.org/0009-0009-8115-8099)

This model lives in the [energy-modelling-projects portfolio](../../README.md), not a separate repository. Original code is covered by the portfolio's [MIT licence](../../LICENSE).

A small educational model of the cost of one kWh delivered from a battery or from hydrogen (electrolyzer, tank, fuel cell), depending on the discharge time. Python standard library only.

**Not validated against quotes or projects.** All costs and efficiencies are illustrative.

## Result

Battery: 100 EUR/kW, 250 EUR/kWh, 90 % efficiency. Hydrogen: 2500 EUR/kW, 10 EUR/kWh, 35 % efficiency. 6 % cost of capital, power at 40 EUR/MWh, 50 cycles a year.

| Discharge time | Battery | Hydrogen |
|---|---|---|
| 2 h | 0.78 EUR/kWh | 2.82 |
| 8 h | 0.69 | 0.81 |
| 24 h | 0.67 | 0.36 |
| 100 h | 0.75 | 0.20 |

- Hydrogen is cheaper above about 10 hours at 50 cycles a year. At 10 cycles the limit is 9 h, at 200 cycles 16 h.
- Cycles per year are capped so that discharging and recharging fit into 8760 hours.

## Run

```
python storage.py
python -m unittest discover -s studies/battery-vs-hydrogen-storage/tests -v
```

Licence: MIT. Own original code only.
