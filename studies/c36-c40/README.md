# C36 to C40: questions behind green hydrogen for industry

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CPLEX solver](https://img.shields.io/badge/CPLEX%20solver-052FAD)](check.py) [![HiGHS solver](https://img.shields.io/badge/HiGHS%20solver-2e7d32)](check.py) [![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](models/checks.m) [![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](models/checks.m) [![CoolProp](https://img.shields.io/badge/CoolProp-00695C)](check.py)

No affiliation or endorsement. Working paper, not peer reviewed. This is the eighth set of questions. They come from public plans for electrolyzers at refineries and chemical sites in Germany. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/company-questions-8/) in English, German, Italian or Punjabi.

![Results of the five studies](../../docs/figures/company_batch8_dispatch.png)

## Results

- **C36 One large block or many small ones.** It stands still less often. Eight blocks make 19,770 t per year, one block 17,434 t. One large block must stop in 4,221 hours, because the wind gives less than its lowest load. Eight blocks stop in 1,251 hours. If one of the eight is broken all year, only 5 % of the hydrogen is lost, because the plant is rarely full. A cold start makes the difference larger: if it takes 50 minutes, one block loses 3.0 % of its hydrogen and eight blocks only 0.4 %.
- **C37 What a reserve for the grid costs.** Very little, if the plant may choose. It then loses 0.83 EUR per MW and hour on average, and nothing at all in 71 % of the four-hour blocks. When power is cheap, it runs and can promise to use less. When power is dear, it stands still and can promise to use more. If it always had to promise the same, it would lose 16 EUR for less or 19 EUR for more. But a cold plant starts too slowly for any reserve. If it stays warm at its lowest load, free choice costs 1.66 EUR for a PEM plant and 3.61 EUR for an alkaline plant.
- **C38 Green by the month or by the hour.** 293 MW of offshore wind instead of 165 MW for 11,000 t per year. The wind gives enough energy, but not in every hour. A plant that keeps its contract for 165 MW could make only 9,003 t of green hydrogen under the rule for every hour. A battery with 400 MWh lowers the need to 240 MW. An electrolyzer with 150 MW needs only 165 MW of wind, because it can use strong wind better.
- **C39 Liquid or compressed hydrogen on the road.** From about 564 km, if it competes with new trailers for 1,000 kg. Against old trailers for 350 kg, it is 157 km. Making hydrogen liquid takes 11 kWh per kg, which is 33 % of its energy, and the plant is expensive. With a plant five times as large, 444 km are enough. The number is not sharp: if the assumptions vary, most results for new trailers lie between 467 and 830 km.
- **C40 Sell the oxygen or build a larger plant.** The larger plant saves more, but it almost eats up its own gain: 0.98 EUR/kg less for power and 0.86 EUR/kg more for the plant. The oxygen saves only 0.16 EUR/kg, because oxygen from air needs little power. It would have to bring 54 EUR per t to lower the power cost by 10 %. If the customer needs the same amount in every hour, a larger plant helps only with a store: 25 MW cost 6.97 EUR/kg without a store and 5.93 EUR/kg with a store for 24 hours, against 6.54 EUR/kg for 20 MW.

## What is assumed

- **C36 One large block or many small ones.** The plant gets power only from wind farms with 500 MW near the coast. Every block needs at least 25 % of its full load. The wind comes from one place near Papenburg in 2025, so it is less steady than many wind farms together. The first numbers leave out the time to start. The wear from stops is missing in all of them. I do not know how many blocks the real plant has or how it gets its power.
- **C37 What a reserve for the grid costs.** The refinery pays 5 EUR/kg for hydrogen, and power costs the market price of 2025 without fees. With 4 or 6 EUR/kg, the loss is 0.74 or 1.09 EUR. In Germany, reserve is sold in blocks of four hours. The model knows all prices in advance. The first numbers leave out the start and the lowest load. Wear and the energy that is really called are missing in all of them. This is the lowest price for the plant, not what the market pays.
- **C38 Green by the month or by the hour.** The wind comes from one place in the North Sea in 2025, through a simple model of a turbine. In 447 hours there is no output at all, because the wind is too weak or too strong. Solar power or wind farms in other places would lower the need. The cost of the battery and of the larger plant is not compared. The other EU rules, for example for new wind farms, are left out. The rule can still change. This is not the contract of the company.
- **C39 Liquid or compressed hydrogen on the road.** Assumed: 3,500 kg per liquid truck and 2.50 EUR per km, paid there and back. For one day, that is 3 liquid trucks, or 10 with new and 29 with old trailers. Compression to 500 bar takes 1.7 kWh/kg and costs 0.35 EUR/kg for the machine. The cost of the liquefier follows figures of the US Department of Energy, with 1 USD as 1 EUR. The time for filling is left out. Hydrogen that evaporates counts only in the range from 467 to 830 km, which holds 80 % of 20,000 random draws. Corrected on 2 January 2027: the first version used the cost of a whole site with hydrogen production and gave 849 km.
- **C40 Sell the oxygen or build a larger plant.** The plant also makes 23,014 t of oxygen per year. Oxygen from air takes 0.25 kWh per kg, so the oxygen for each kg of hydrogen saves 2.0 kWh. The electrolyzer costs 2,000 EUR per kW. Below 2,294 EUR per kW, the larger plant pays off with the prices of 2025. All prices are known in advance. In the first numbers, the customers can take the hydrogen and the oxygen at any time. Grid fees and the cost of the store are left out.

Every assumed value is marked with BOUND in [models.py](models.py). Some later numbers come from the repositories of [C36](https://github.com/errajat060/electrolyzer-blocks-wind-following), [C37](https://github.com/errajat060/electrolyzer-grid-reserve-cost), [C38](https://github.com/errajat060/green-hydrogen-hourly-matching), [C39](https://github.com/errajat060/hydrogen-truck-liquid-or-gas) and [C40](https://github.com/errajat060/electrolyzer-size-and-oxygen): cold start, warm plant, battery, range of distances and store. They are copied into [data/follow_up.json](data/follow_up.json).

## Run it

```bash
python scripts/build_company_batch8.py
```

Start it in the main folder of the repository. It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 7 | 7 |
| GAMS HIGHS | 7 | 7 |
| GNU Octave | 15 | 15 |
| MATLAB | 15 | 15 |
| CoolProp | 1 | 1 |

I also ran the models in MATLAB. The MATLAB file is [checks.m](models/checks.m), it also runs in GNU Octave. To run it in MATLAB, open [scripts/matlab_checks.m](../../scripts/matlab_checks.m) and press Run.

## Sources and licence

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [320 MW in Emden: Siemens Energy](https://www.siemens-energy.com/global/en/home/press-releases/siemens-energy-wins-contract-for-large-scale-hydrogen-project-fr.html)
- [100 MW in the Rheinland: European Commission, CORDIS](https://cordis.europa.eu/article/id/463255-two-power-deals-for-renewable-hydrogen-electrolyser)
- [Reserve for the grid: Amprion](https://www.amprion.net/Energy-Market/Market-Platform/Control-Energy/)
- [100 MW in Lingen: bp (German)](https://bp.com/de_de/germany/home/presse/pressemeldungen/pm-2024-12-18-bp-verkuendet-investitionsentscheidung-fuer-projekt-lingen-green-hydrogen.html)
- [Rules for green hydrogen: Regulation (EU) 2023/1184](https://eur-lex.europa.eu/eli/reg_del/2023/1184/oj/eng)
- [Electrolyzer in Leuna: Linde](https://www.linde.com/clean-energy/our-h2-technology/electrolysis-for-green-hydrogen-production)
- [Cost and power of liquefaction: US Department of Energy](https://www.hydrogen.energy.gov/pdfs/19001_hydrogen_liquefaction_costs.pdf)
- [20 MW in Oberhausen: Air Liquide](https://www.airliquide.com/trailblazer-electrolyzer)
- [Power for oxygen from air: OSTI](https://www.osti.gov/servlets/purl/1977085)

My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.
