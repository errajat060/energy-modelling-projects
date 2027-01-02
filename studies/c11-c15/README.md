# C11 to C15: questions behind projects of car makers and the power grid

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CPLEX solver](https://img.shields.io/badge/CPLEX%20solver-052FAD)](check.py) [![HiGHS solver](https://img.shields.io/badge/HiGHS%20solver-2e7d32)](check.py) [![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](models/checks.m)

No affiliation or endorsement. Working paper, not peer reviewed. This is the third set of questions from projects in Germany and Italy: heat or hydrogen for a car plant, fuel for forklifts, wind power for factories, a full power line and hydrogen from solar power. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/company-questions-3/) in English, German, Italian or Punjabi.

![Results of the five studies](../../docs/figures/company_batch3_gate.png)

## Results

- **C11 Heat or hydrogen from cheap power.** Heat, in most cases. With 20 EUR/MWh of fees, an electric boiler pays in 1,339 hours of 2025. Electrolyzers cost far more to build, so they only earn as much if hydrogen sells for 7.1 EUR/kg. With clean power, 1 MWh saves 217 kg of CO₂ as heat and 166 kg as hydrogen.
- **C12 A buffer for hydrogen forklifts.** The fleet needs about 338 kg per working day. Without a buffer the plant needs 2.4 MW, with a buffer for 100 kg only 0.9 MW. With power from the grid, 1 kg causes 17.5 kg of CO₂ if it is made when it is used, and 14.6 kg in the cleanest hours. Hydrogen from natural gas causes 9.0 kg.
- **C13 Wind power hour by hour.** A user that needs as much power in a year as the wind farm makes gets only 60 % of it in the same hour. A battery for 4 hours raises this to 65 %. It pays if each extra MWh is worth at least 128 EUR, even if the surplus would be thrown away otherwise.
- **C14 Electrolyzers in front of a full power line.** Only south of the full line. With twice the wind and solar power of 2023, 3.7 TWh per year get stuck in the model, and 500 MW of electrolyzers in the south run 1,435 full hours on it. North of the line they get none. For 2,000 hours, wind and solar power must grow to 2.45 times the level of 2023.
- **C15 Solar hydrogen needs more than the sun.** No. This amount needs about 7,900 full hours per year. With 1.7 MW of panels for each MW of electrolyzers, the sun gives about 2,500. Hydrogen then costs 8.2 EUR/kg. With extra renewable power from the grid at 80 EUR/MWh it costs 5.6 EUR/kg, because the plant stands still less often.

## What is assumed

- **C11 Heat or hydrogen from cheap power.** Assumed: gas at 35 EUR/MWh, CO₂ at 80 EUR/t, 150 EUR per kW for the boiler and 2,000 EUR per kW for electrolyzers, 7 % interest and 20 years. In this case 1 MWh of power is worth 55 EUR as heat. With gas at 25 or 50 EUR/MWh, hydrogen must bring 7.0 or 7.3 EUR/kg. The hydrogen replaces hydrogen from natural gas, the heat replaces a gas boiler. Waste heat of the electrolyzers is left out. This is not a plan of Volkswagen.
- **C12 A buffer for hydrogen forklifts.** Assumed: 1.5 kg per vehicle and day, from a report on another fleet, two shifts on working days and more fills when a shift starts or ends. The CO₂ of every hour comes from the measured German generation and the factors of the Umweltbundesamt. The mean is 310 g per kWh. Imports are left out. With the mean of the year, every plan gets the same 17.7 kg, so only hourly numbers show that the time matters. The cheapest hours give 16.0 kg. The plant in Leipzig buys its hydrogen and will get a pipeline.
- **C13 Wind power hour by hour.** The wind speeds are weather data for 2025. Assumed: a simple power curve, which gives 2,602 full hours, a steady demand of 42 MW, a battery that gives back 88 % and costs 110 EUR per kWh, 7 % interest and 20 years. If the surplus can be sold at the market price, each MWh must be worth 200 EUR. With a battery at half the price it is 64 EUR. Even 48 hours of storage only reach 77 %, because calm spells last for days. The real factories do not have a steady demand.
- **C14 Electrolyzers in front of a full power line.** The model covers Puglia, Basilicata and Molise with 9 GW of wind and solar power at the end of 2023 and a line for 4,000 MW. Today almost nothing gets stuck. A planned link with 600 MW saves 0.8 TWh, the electrolyzers use 0.7 TWh. The wind of one place stands for the whole region, scaled to the real output, so peaks are too high. With 20 % more or less demand and three times the plants, the electrolyzers run 2,425 or 3,058 hours instead of 2,705. Power from Calabria, batteries and other power plants are left out.
- **C15 Solar hydrogen needs more than the sun.** The public plan does include power bought from other renewable plants. The ratio of 1.7 comes from the first plan with 220 MW and 380 MW of panels. Assumed: 2,000 EUR per kW for electrolyzers and 700 EUR per kW for panels, 7 % interest, 20 years and fixed panels. Weather data for Brindisi in 2025. Best without the grid is a ratio of 2.25, with 7.9 EUR/kg. If electrolyzers cost only 1,000 EUR per kW, solar power alone gives 5.5 EUR/kg. The plan stands for 23,400 t of hydrogen per year.

Every assumed value is marked with BOUND in [models.py](models.py).

## Run it

```bash
python scripts/build_company_batch3.py
```

Start it in the main folder of the repository. It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 6 | 6 |
| GAMS HIGHS | 6 | 6 |
| GNU Octave | – | – |
| MATLAB | 8 | 8 |
| Python, HiGHS | 1 | 1 |
| Python, by hand | 1 | 1 |

I also ran the models in MATLAB. The MATLAB file [checks.m](models/checks.m) also runs in GNU Octave. To run it in MATLAB, open [scripts/matlab_checks.m](../../scripts/matlab_checks.m) and press Run.

## Sources and licence

- [Power prices and generation: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [Wolfsburg: Volkswagen](https://www.volkswagen-group.com/en/press-releases/volkswagen-group-realigns-energy-supplies-company-power-stations-to-change-over-from-coal-to-gas-16552)
- [Leipzig: BMW Group](https://www.press.bmwgroup.com/global/article/detail/T0461219EN/hydrogen-pipeline-construction-begins-bmw-group-to-integrate-plant-leipzig-into-core-hydrogen-grid)
- [Hydrogen per forklift: Modern Materials Handling](https://www.mmh.com/article/elevating_the_fuel_cell_lift_truck_market)
- [Power for compression: US Department of Energy](https://www.hydrogen.energy.gov/pdfs/9013_energy_requirements_for_hydrogen_gas_compression.pdf)
- [CO₂ per fuel in 2025: Umweltbundesamt (German)](https://www.umweltbundesamt.de/system/files/medien/11850/publikationen/2026-03/16_2026_CC.pdf)
- [Papenburg: Mercedes-Benz](https://group.mercedes-benz.com/sustainability/environment-climate/decarbonisation/wind-farm-papenburg.html)
- [Battery costs: Ember](https://ember-energy.org/latest-insights/how-cheap-is-battery-storage/)
- [Limits between the zones for 2028: Terna, in a decree of the ministry (Italian)](https://www.mase.gov.it/portale/documents/d/guest/dm_327_16-10-2026-pdf)
- [Full lines and planned links: Terna (Italian)](https://arera.it/fileadmin/allegati/operatori/pds/25/Esigenze_di_sviluppo_i_nuovi_progetti.pdf)
- [Wind and solar plants by region: Terna, in a yearbook (Italian)](https://www.regione.vda.it/statistica/pubblicazioni/annuari/annuario2025/SITE/12/12.PDF)
- [Output by region: Terna, in a yearbook (Italian)](https://www.regione.vda.it/statistica/pubblicazioni/annuari/annuario2025/SITE/12/13.PDF)
- [Demand by region: Terna, in a yearbook (Italian)](https://www.regione.vda.it/statistica/pubblicazioni/annuari/annuario2025/SITE/12/18.PDF)
- [Brindisi and Taranto: European Hydrogen Observatory](https://observatory.clean-hydrogen.europa.eu/hy2infra/ws1-large-scale-electrolysis/pghyv-srl-apulia-green-hydrogen-valley-project-it49)
- [220 MW and 380 MW of panels: Saipem](https://www.saipem.com/en/media/press-releases/2021-09-14/edison-and-snam-alongside-saipem-and-alboran-green-hydrogen-valley)
- [Plant costs: IEA](https://www.iea.org/commentaries/what-explains-the-cost-advantage-of-chinese-electrolysers)

My code and text: MIT licence. Power prices and generation: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.
