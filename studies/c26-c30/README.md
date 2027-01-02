# C26 to C30: questions about the energy change in Lusatia

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CPLEX solver](https://img.shields.io/badge/CPLEX%20solver-052FAD)](check.py) [![HiGHS solver](https://img.shields.io/badge/HiGHS%20solver-2e7d32)](check.py) [![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](models/checks.m)

No affiliation or endorsement. Working paper, not peer reviewed. This is the sixth set of questions. They come from Lusatia, the coal region around Cottbus where I study: a backup plant for calm weeks, heat from cheap power, waiting for a hydrogen pipeline, a battery behind one cable and saving for the land after the mines. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/company-questions-6/) in English, German, Italian or Punjabi.

![Results of the five studies](../../docs/figures/company_batch6_lusatia.png)

## Results

- **C26 A backup plant for calm, dark weeks.** 84 MW, even with a battery for 4 hours. It supplies only 25 % of the energy and runs 2,582 full hours. With twice as much wind and sun it still needs 80 MW, but runs only 1,186 full hours. Backup is about power, not about energy.
- **C27 Heat for a town from cheap power.** An electric boiler with 120 MW supplies 12 % of the heat of 2025. With a hot water store for 600 MWh it is 22 %, and the cost of energy falls from 50 to 45 EUR per MWh of heat. Gas alone costs 56 EUR. A store twice as large brings only 0.4 EUR more.
- **C28 Waiting for the hydrogen pipeline.** It depends on the price by road. At 9 EUR/kg the own plant is cheaper if the pipeline takes longer than 3.7 years. At 7 EUR/kg it takes 9.2 years, longer than the 8 years until 2034. With 9 EUR/kg and a pipeline in 2034, 20 years of hydrogen cost 68 instead of 80 million EUR in the money of today.
- **C29 Wind, sun and a battery behind one cable.** With 1,000 MW of wind and 1,500 MW of solar plants almost nothing is lost, only 0.9 %. With twice as many plants it is 19 %, and the battery lowers this to 13 %. Electrolyzers with 100 MW that only use the rest run 1,427 full hours per year and make 2,643 t of hydrogen.
- **C30 Saving for the land after the mines.** For every 1,000 million EUR of work from 2039 to 2068, 62 million EUR per year from 2026 to 2038 are enough, if the fund earns 1 % above inflation. If mining ends in 2034, it is 90 million per year. A fund that was planned with 2 % and earns nothing above inflation is empty in 2058. If 100 million are taken out in 2032 for other investments, 141 million of work stay unpaid.

## What is assumed

- **C26 A backup plant for calm, dark weeks.** Half of the energy comes from wind and half from the sun, with the weather of 2025. Burning only hydrogen would take 11,153 t per year, if the plant turns 58 % of it into power (assumed). The size is the smallest possible one, because the model knows the weather in advance and has no outages. Costs, imports and the power grid are left out. Not all plants of LEAG are in Lusatia, and this is not a plan of LEAG.
- **C27 Heat for a town from cheap power.** The town is made up: 190 MW on the coldest day of 2025 and 561 GWh per year. The size of the boiler is my assumption too. Gas costs 35 EUR/MWh, CO₂ 80 EUR/t and power the market price without fees. With 30 EUR/MWh of fees the share with the store falls to 17 %. All prices are known in advance. The heat pump itself and the cost of the plants are left out. This is not the plan of the town.
- **C28 Waiting for the hydrogen pipeline.** Assumed: an electrolyzer with 6.2 MW that runs all year at the mean power price of 2025 without fees, 2,000 EUR per kW, 7 % interest and 5 EUR/kg by pipeline. Once the pipeline is there, the factory uses it. Power from the market is not automatically green power. The hydrogen prices by road and by pipeline are my assumptions, not offers.
- **C29 Wind, sun and a battery behind one cable.** The size of the connection and of the wind and solar plants is assumed, the weather is that of Cottbus in 2025. The battery takes every surplus and gives it back as early as possible. It does not trade on the market, although a real battery would mostly do that. Costs are left out. This is not a model of the real site.
- **C30 Saving for the land after the mines.** 1,000 million EUR is a unit for the calculation and not an estimate of the real cost. All amounts are in the money of today. Assumed: equal payments, the same amount of work in every year and the same return in every year. I did not use the contracts of the real funds, and the result says nothing about whether they hold enough money.

Every assumed value is marked with BOUND in [models.py](models.py).

## Run it

```bash
python scripts/build_company_batch6.py
```

Start it in the main folder of the repository. It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 7 | 7 |
| GAMS HIGHS | 7 | 7 |
| MATLAB | 13 | 13 |

I also ran the models in MATLAB. The MATLAB file is [checks.m](models/checks.m). To run it in MATLAB, open [scripts/matlab_checks.m](../../scripts/matlab_checks.m) and press Run.

## Sources and licence

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [Tenders of LEAG and 2045: Volksstimme (German)](https://www.volksstimme.de/panorama/leag-gewinnt-zuschlag-fur-sieben-gaskraftwerks-projekte-4349786)
- [Heat pump in Cottbus: EU tender](https://ted.europa.eu/en/notice/36238-2026/pdf)
- [Pipeline not before 2034: IHK Cottbus (German)](https://www.ihk.de/cottbus/presse/pressemitteilungen/lausitz-droht-bei-wasserstoff-abgehaengt-zu-werden-7096058)
- [400 MW and 1,600 MWh in Boxberg: LEAG](https://www.leag.de/en/gigawattfactory/batteriespeicher/gigabatteries/)
- [Funds for the land after the mines: Federal Ministry for Economic Affairs (German)](https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Pressemitteilungen/2025/11/20251118-europaeische-kommission-genehmigt-zahlungen-fuer-kohleausstieg-der-leag.html)

My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.
