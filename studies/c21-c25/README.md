# C21 to C25: questions about slow plants, ammonia and long pipes

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CPLEX solver](https://img.shields.io/badge/CPLEX%20solver-052FAD)](check.py) [![HiGHS solver](https://img.shields.io/badge/HiGHS%20solver-2e7d32)](check.py) [![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](models/checks.m)

No affiliation or endorsement. Working paper, not peer reviewed. This is the fifth set of questions from projects in Germany and Italy: electrolyzers next to a slow gas reformer, a factory plant on hydrogen, hydrogen from ammonia, a refinery on wind and sun, and compressors for a long pipe. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/company-questions-5/) in English, German, Italian or Punjabi.

![Results of the five studies](../../docs/figures/company_batch5_gate.png)

## Results

- **C21 An electrolyzer next to a slow reformer.** Electrolysis is cheaper than the gas route below 42 EUR/MWh, in 1,421 hours of 2025. If the reformer can change at once, this saves 2.9 million EUR per year. At 5 % per hour it is 2.0 million, at 1 % only 0.7 million.
- **C22 A factory plant that burns only hydrogen.** About 2.0 EUR/kg, if it should run 4,000 hours at the power prices of 2025. At 3 EUR/kg the plant would run only 133 hours, because power would have to cost 215 EUR/MWh.
- **C23 Where the hydrogen in ammonia goes.** Splitting ammonia takes heat. If part of the hydrogen is burned for it, at least 20 % is lost and 4.0 of 5.0 t are left. With the losses that I assume it is 3.8 t.
- **C24 A steady refinery on wind and sun.** 61 % without a store. A store for 12 hours raises this to 80 %, one for a day to 83 % and one for a week to 88 %. Wind and sun together do better than one alone: without a store, sun covers 41 % and wind 50 %.
- **C25 Compressors and the gas inside the pipe.** The compressors need 20 % more power: 334 instead of 278 MW per 1,000 km. The pipe can also take in more extra gas, 1.9 instead of 0.9 hours of its flow per 1,000 km. That is still a small store.

## What is assumed

- **C21 An electrolyzer next to a slow reformer.** Assumed: a site that needs 3 t per hour, a reformer of the same size, gas at 35 EUR/MWh, CO₂ at 80 EUR/t and power at the market price of 2025 without fees. All prices are known in advance. The cost of the plants is left out. The steam system, the real need of the site and the real reformers are not in the model.
- **C22 A factory plant that burns only hydrogen.** A gas boiler makes the same heat in all other hours. Assumed: gas at 35 EUR/MWh, CO₂ at 80 EUR/t, a plant that uses 91 % of its fuel and a boiler with 92 %. For 1,000 hours hydrogen may cost 2.4 EUR/kg, for 7,000 hours 1.7 EUR/kg. Starts, grid fees, taxes and a change of the burners are left out. The real plant takes 10 % hydrogen and has no such plan that I know of.
- **C23 Where the hydrogen in ammonia goes.** Heat values come from the NIST Chemistry WebBook. Assumed losses: gases leave at 150 °C and 10 % of the heat is lost. All ammonia is split in the model. I do not know how the real plant is heated. With electric heat, 1 kg of hydrogen needs about 7 kWh before losses. If demand is 40 % higher in winter and 40 % lower in summer (assumed), a steady plant needs a store for 46 days of use.
- **C24 A steady refinery on wind and sun.** The weather is that of Foggia in 2025 and not of Livorno, and weather data shows less wind there than turbines find. Assumed: 12,500 t of hydrogen per year, the lower value of study C09, half of the power from each source and electrolyzers with 154 MW, twice the mean need. A store for a day holds 34 t. Costs are left out. This is not a plan of Eni.
- **C25 Compressors and the gas inside the pipe.** The pipe is the one from study C04: 48 inch, 80 bar and 4 million t per year on land. Extra gas means gas that fits in until the whole pipe is at 80 bar. At half the flow and 100 km the compressors need only 32 MW per 1,000 km. The building costs are left out. C04 counts them, and its best distance is 52 km. This is not a project of Saipem.

Every assumed value is marked with BOUND in [models.py](models.py).

## Run it

```bash
python scripts/build_company_batch5.py
```

Start it in the main folder of the repository. It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 3 | 3 |
| GAMS HIGHS | 3 | 3 |
| MATLAB | 12 | 12 |
| Python, by hand | 1 | 1 |

I also ran the models in MATLAB. The MATLAB file is [checks.m](models/checks.m). To run it in MATLAB, open [scripts/matlab_checks.m](../../scripts/matlab_checks.m) and press Run.

## Sources and licence

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [54 MW in Ludwigshafen: BASF](https://www.basf.com/global/en/media/news-releases/2025/03/p-25-046)
- [Plant in Neuss: gasworld](https://www.gasworld.com/story/e-on-and-mm-neuss-commission-hydrogen-ready-chp-plant-in-germany/2161208.article/)
- [28 t and 4 t per day: Uniper](https://www.uniper.energy/about-uniper/projects/energy-transformation-hub-rhein-ruhr)
- [Heat values of ammonia: NIST](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7664417&Type=JANAFG&Table=on)
- [Livorno: Eni](https://www.eni.com/en-IT/media/press-release/2024/01/eni-moves-ahead-with-conversion-of-the-livorno-refinery-into-a-bio-refinery.html)
- [Pipelines under the sea: gasworld](https://www.gasworld.com/story/rina-approves-saipems-subsea-hydrogen-pipeline-proposal/2113455.article/)

My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.
