# What drives the cost of green hydrogen?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ORCID](https://orcid.org/0009-0009-8115-8099)

This model lives in the [energy-modelling-projects portfolio](../../README.md), not a separate repository. Original code is covered by the portfolio's [MIT licence](../../LICENSE).

A small educational model of the levelised cost of hydrogen (LCOH) of an electrolyzer. It splits 1 kg of hydrogen into capital, operation and electricity, and shows which input moves the cost most. It needs only the Python standard library.

**Not validated against plant data.** All inputs are illustrative, not quotes, forecasts or a real project.

## Result (base case)

1000 EUR/kW, 52 kWh/kg, 4000 full-load hours, 60 EUR/MWh, 6 % cost of capital, 20 years.

| Part | EUR/kg |
|---|---|
| Capital | 1.13 |
| Operation | 0.39 |
| Electricity | 3.12 |
| **Total** | **4.64** |

- If one input rises by 20 %, the cost changes by: efficiency (kWh/kg) +0.93, power price +0.62, capex +0.30, cost of capital +0.11, full-load hours -0.25 EUR/kg.
- Capital and electricity cost the same at about 1950 full-load hours. Above that, electricity dominates.
- 2000 h gives 6.17 EUR/kg, 8000 h gives 3.88 EUR/kg.

## Method

`annuity = wacc / (1 - (1 + wacc)^-life)`, `kg per kW and year = hours / sec`,
`LCOH = capex · (annuity + opex share) / (kg per kW and year) + price · sec`.

## Run

```
python lcoh.py
python -m unittest discover -s studies/green-hydrogen-cost-sensitivity/tests -v
```

Licence: MIT. Own original code only.
