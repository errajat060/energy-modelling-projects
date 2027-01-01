# How much electricity does it take to compress hydrogen?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ORCID](https://orcid.org/0009-0009-8115-8099)

This model lives in the [energy-modelling-projects portfolio](../../README.md), not a separate repository. Original code is covered by the portfolio's [MIT licence](../../LICENSE).

A small educational model of multistage hydrogen compression with cooling between the stages. Python standard library only.

**Not validated against compressor data.** The gas is treated as ideal. Real hydrogen is not ideal above about 200 bar, so the work at high pressure is underestimated. Inputs are illustrative.

## Result (300 K inlet, 75 % efficiency)

| Compression | 1 stage | 3 stages | 6 stages | Limit (isothermal) |
|---|---|---|---|---|
| 30 → 350 bar | 1.64 kWh/kg | 1.27 | 1.20 | 1.13 |
| 30 → 700 bar | 2.36 kWh/kg | 1.69 | 1.56 | 1.44 |
| 1 → 350 bar | 7.08 kWh/kg | 3.61 | 3.10 | 2.68 |

- 30 → 350 bar costs about 4 to 5 % of the energy in the hydrogen (33.3 kWh/kg), starting from 1 bar about 9 to 21 %.
- Two stages already save 18 % against one; more stages give less and less.
- A single stage from 1 to 350 bar would heat the gas to about 1650 K, so real compressors need stages.

## Method

Per stage, with pressure ratio `r = (p2/p1)^(1/N)` and `k = (γ-1)/γ`:
`w = R · T1 / k · (r^k - 1) / η`, gas cooled back to T1 after each stage. The limit is `R · T1 · ln(p2/p1) / η`.

## Run

```
python compression.py
python -m unittest discover -s studies/hydrogen-compression-staging/tests -v
```

Licence: MIT. Own original code only.
