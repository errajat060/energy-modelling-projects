# C31 to C35: questions about ports, borders and mountain roads

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CPLEX solver](https://img.shields.io/badge/CPLEX%20solver-052FAD)](check.py) [![HiGHS solver](https://img.shields.io/badge/HiGHS%20solver-2e7d32)](check.py) [![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](models/checks.m) [![CoolProp](https://img.shields.io/badge/CoolProp-00695C)](check.py)

No affiliation or endorsement. Working paper, not peer reviewed. This is the seventh set of questions. They come from places where energy is handed over: the windy grid in the east of Germany, a chemical site, a port, a border and the road over the Alps. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/company-questions-7/) in English, German, Italian or Punjabi.

![Results of the five studies](../../docs/figures/company_batch7_dispatch.png)

## Results

- **C31 Does a cheaper connection bring electrolyzers to the wind?.** Not alone. The cheaper connection saves 0.10 EUR/kg, but the way through the hydrogen network costs 0.49 EUR/kg. If the plant gets power for free in the 500 windiest hours, it saves another 0.34 EUR/kg. About 570 such hours per year pay for the way.
- **C32 Steam for the electrolyzer from the methanol reactor.** No, only 34 % of it. The steam needs 1.25 MWh per t of methanol, and the reaction gives 0.43 MWh. The hot electrolyzer still lowers the energy cost from 910 to 744 EUR per t of methanol, and to 720 EUR with the heat of the reactor. Every 20 EUR/MWh of grid fees add 204 EUR with a normal electrolyzer and 151 EUR with the hot one.
- **C33 One ammonia tank and late ships.** 41,507 t, if every ship brings 30,000 t and can be up to 7 days late. With 14 days it is 53,014 t. Ships with half the load save more than punctual ships: 26,507 t are enough with 7 days of delay. The tank for 7 days holds 214 GWh of energy, almost as much as the hydrogen cavern of 230 GWh in C16.
- **C34 2 % hydrogen at the border.** 2 % of the volume is only 0.6 % of the energy. At a border point with 5,000 MW of gas, this is 31 MW of hydrogen from 49 MW of electrolyzers. There the hydrogen only replaces gas and is worth 1.71 EUR/kg. The plant would need 5.81 EUR/kg. If the meters did not notice the hydrogen, customers would pay 21 million EUR per year too much.
- **C35 Trucks at a hydrogen station in the Alps.** About 2 minutes on average with four dispensers, but 9 minutes with three. Two separate stations with two dispensers each make the trucks wait 7 minutes, although they have the same number of dispensers. For one day the store must hold at least 637 kg.

## What is assumed

- **C31 Does a cheaper connection bring electrolyzers to the wind?.** The plant runs in the 4,000 cheapest hours of 2025. Free power is an assumption: it stands for wind power that the grid cannot take, in the windiest hours near Cottbus. These hours are already cheap, 55 EUR/MWh on average instead of 89, so free power saves less than one might think. The saving of 80 EUR/kW is spread over 20 years with 7 % interest. Other grid fees and taxes are left out. This is not advice for a real site.
- **C32 Steam for the electrolyzer from the methanol reactor.** Assumed: 54 kWh of power per kg of hydrogen for the normal electrolyzer and 40 kWh for the hot one, which also needs steam of 150 °C. The missing steam comes from a gas boiler at 56 EUR/MWh. Power costs the mean market price of 2025 without fees. The heat to clean the methanol, the CO₂ and the cost of the plants are left out. Cleaning needs heat too, so less may be left for the steam. This is not a model of the real project.
- **C33 One ammonia tank and late ships.** The size of the ships and the delays are my assumptions. All customers together take 1,644 t every day, and a ship comes every 18 days. The tank never runs empty in the worst case. If one ship does not come at all, it takes 60,000 t. Space that cannot be used, gas that evaporates and the loss when ammonia is split are left out. I do not know the tank that the company plans.
- **C34 2 % hydrogen at the border.** The gas flow of 5,000 MW is assumed and the same in every hour. Gas costs 35 EUR/MWh and CO₂ 80 EUR/t. The electrolyzer costs 2,000 EUR per kW and runs in the 1,300 hours of 2025 in which power was cheap enough. The mix has 1.4 % less energy per cubic metre. The Wobbe index, which matters for burners, falls by only 0.5 %. Real gas companies measure the quality of the gas to avoid wrong bills.
- **C35 Trucks at a hydrogen station in the Alps.** Assumed: 40 kg and 20 minutes per truck, 50 trucks per day and 6 of them in every rush hour, from 6 to 9 h and from 16 to 19 h. Trucks come at random and all dispensers fit all trucks. The hydrogen arrives evenly all day. If all trucks came between 6 and 18 h, the store would need 1,000 kg. A real station needs more, because tanks cannot be emptied and a compressor can fail. This is not the plan of the company.

Every assumed value is marked with BOUND in [models.py](models.py).

## Run it

```bash
python scripts/build_company_batch7.py
```

Start it in the main folder of the repository. It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 6 | 6 |
| GAMS HIGHS | 6 | 6 |
| GNU Octave | 13 | 13 |
| MATLAB | – | – |
| CoolProp | 1 | 1 |

MATLAB has not been run yet, so it is not counted as passed. The MATLAB file is [checks.m](models/checks.m), it also runs in GNU Octave. To run it in MATLAB, open [scripts/matlab_checks.m](../../scripts/matlab_checks.m) and press Run.

## Sources and licence

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [Cheaper connections: Bundesnetzagentur (German)](https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2024/20241120_BKZ.html)
- [Fee for the hydrogen network: Bundesnetzagentur (German)](https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2025/20250714_Hochlauf.html)
- [Methanol in Leuna: Fraunhofer IMWS](https://www.imws.fraunhofer.de/en/presse/pressemitteilungen/gruen-methanol-co2-wasserstoff-leuna.html)
- [Ammonia terminal in Hamburg: MB Energy](https://www.mbenergy.com/en/press-releases/permit-granted-mb-energy-can-build-ammonia-import-terminal-in-hamburg)
- [2 % hydrogen at borders: Regulation (EU) 2024/1789](https://eur-lex.europa.eu/eli/reg/2024/1789/oj/eng)
- [Hydrogen stations on the A22: Autostrada del Brennero](https://www.autobrennero.it/en/sustainability/hydrogen/projects-from-the-national-recovery-and-resilience-plan-pnrr/)

My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.
