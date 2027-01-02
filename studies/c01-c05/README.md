# C01 to C05: five questions behind public hydrogen projects

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CPLEX solver](https://img.shields.io/badge/CPLEX%20solver-052FAD)](check.py) [![HiGHS solver](https://img.shields.io/badge/HiGHS%20solver-2e7d32)](check.py) [![CBC solver](https://img.shields.io/badge/CBC%20solver-455A64)](check.py) [![CONOPT solver](https://img.shields.io/badge/CONOPT%20solver-6A1B9A)](check.py) [![IPOPT solver](https://img.shields.io/badge/IPOPT%20solver-AD1457)](check.py) [![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](models/checks.m) [![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](models/checks.m) [![CoolProp](https://img.shields.io/badge/CoolProp-00695C)](check.py)

No affiliation or endorsement. Working paper, not peer reviewed. Companies in Germany and Italy are planning electrolyzers, steel plants and pipelines. I took one question from each project and answered it with a small model of my own. I have no affiliation with these companies, and they have not endorsed this work. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/company-questions/) in English, German, Italian or Punjabi.

![Results of the five studies](../../docs/figures/company_batch1_gate.png)

## Results

- **C01 Wind power for a steady customer.** With a 600 MW wind farm, 81 % of the demand is met directly. For the rest the model needs a store of about 282 t, enough for 6 days. With a 300 MW wind farm it is 444 t.
- **C02 Full load or part load.** Usually not. Half load saves 6 % of the electricity, but the stack wears out while making less hydrogen. Power and stack together cost 4.45 EUR/kg at half load and 3.96 EUR/kg at full load.
- **C03 From natural gas to hydrogen in a steel plant.** With gas at 35 EUR/MWh and CO₂ at 120 EUR/t, hydrogen may cost 2.9 EUR/kg. If it costs 4 EUR/kg, CO₂ has to cost 234 EUR/t, and at 5 EUR/kg 336 EUR/t.
- **C04 A long hydrogen pipeline through Italy.** For 4 million t per year the model gives 0.20 EUR/kg and 491 MW of compressors, one station every 52 km. They use about 3 % of the energy in the hydrogen. At 2 million t it is 0.15 EUR/kg.
- **C05 Hydrogen from surplus power in Italy.** About 9.4 EUR/kg, although the power is free. The plant runs for only 1,426 full hours per year. With 3,000 extra hours of grid power at 80 EUR/MWh it drops to 5.9 EUR/kg.

## What is assumed

- **C01 Wind power for a steady customer.** The spread of the wind speed was measured at FINO1 in the North Sea. The order of the hours is made up: 20 random years gave 179 to 545 t. How long calm spells last is assumed, and it matters: the store changes from 175 to 378 t. The demand of 2 t per hour is also assumed. The real plant can buy power from the grid.
- **C02 Full load or part load.** Cell voltage and wear are values of the US Department of Energy for PEM, not of a manufacturer. Wear is counted per running hour. The stack is assumed to cost 500 EUR/kW. At 100 EUR/kW the best load would be 64 %. With the German prices of 2025 and hydrogen at 6 EUR/kg, part load was the best choice in 302 of 4,961 running hours.
- **C03 From natural gas to hydrogen in a steel plant.** Assumed: 60 kg of hydrogen per t of iron. With gas at 25 or 50 EUR/MWh, hydrogen may cost 2.4 or 3.6 EUR/kg. In a second model I chose the years for ten-year contracts while hydrogen falls from 6 to 3.5 EUR/kg by 2043 and CO₂ rises to 350 EUR/t: the first contract is signed in 2039. These price paths are examples and not forecasts. Funding and free CO₂ allowances are left out.
- **C04 A long hydrogen pipeline through Italy.** One straight pipe of 48 inch, 80 bar, full all year. If it is full for only 5,000 hours, the cost is 0.27 EUR/kg. Assumed: 6 % interest, 40 years, power at 100 EUR/MWh and 15 million EUR per station on top of the machines. At 13 GW the model needs 162 MW of compressors per 1,000 km. The European Hydrogen Backbone published 190 to 330 MW, so my value is probably a little low.
- **C05 Hydrogen from surplus power in Italy.** Assumed: 2,000 EUR per kW, 7 % interest, 20 years and surplus in 1,500 hours per year. When I vary these, most results are between 4.4 and 11.9 EUR/kg. Grid power only helps if it costs less than 174 EUR/MWh with all fees. In 2022 Enel and Eni announced electrolyzers in Gela and Taranto, and De Nora is building a factory for electrolyzers near Milan. They are two separate examples of the Italian market, and the model describes neither.

Every assumed value is marked with BOUND in [models.py](models.py).

## Run it

```bash
python scripts/build_company_batch1.py
```

Start it in the main folder of the repository. It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed. A missing program is reported as SKIP, never as PASS.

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

I also ran the models in MATLAB. The MATLAB file [checks.m](models/checks.m) also runs in GNU Octave. To run it in MATLAB, open [scripts/matlab_checks.m](../../scripts/matlab_checks.m) and press Run.

## Sources and licence

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Wind at FINO1: BSH](https://digitale-bibliothek.bsh.bund.de/viewer/fulltext/189920/9/)
- [Lingen: RWE](https://www.rwe.com/en/press/rwe-generation/2026-08-04-get-h2-nukleus-gains-momentum/)
- [280 MW for Emden: gasworld](https://www.gasworld.com/story/siemens-energy-to-supply-280mw-electrolyser-to-german-hydrogen-project/2112847.article/)
- [PEM values: US Department of Energy](https://www.energy.gov/eere/fuelcells/technical-targets-proton-exchange-membrane-electrolysis)
- [Duisburg plant: Eurometal](https://eurometal.net/thyssenkrupp-postpones-commissioning-of-duisburg-dri-plant-to-2029/)
- [Gas per t of iron: Midrex](https://www.midrex.com/direct-from-midrex/commentary/when-the-denominator-changes/)
- [CO₂ of natural gas: IPCC](https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol2.html)
- [1,900 km in Italy: Hydrogen Fuel News](https://www.hydrogenfuelnews.com/snam-advances-1900-km-hydrogen-infrastructure/8575223)
- [Pipeline costs: European Hydrogen Backbone, in Argus](https://www.argusmedia.com/en/news/2204950-european-gas-operators-expand-hydrogen-plan)
- [Surplus power in Italy: Terna, in ESS News](https://www.ess-news.com/2026/11/19/terna-sees-batteries-meeting-italys-flexibility-needs-despite-10-twh-curtailment/)
- [Plant costs: IEA](https://www.iea.org/commentaries/what-explains-the-cost-advantage-of-chinese-electrolysers)
- [Gela and Taranto: Eni](https://www.eni.com/en-IT/media/press-release/2022/10/green-hydrogen-projects-gela-taranto.html)
- [De Nora factory: European Hydrogen Observatory](https://observatory.clean-hydrogen.europa.eu/de-nora-italy-hydrogen-technologies-gigafactory-it17-0)

My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.
