# C16 to C20: questions about hydrogen storage, pipelines and turbines

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CPLEX solver](https://img.shields.io/badge/CPLEX%20solver-052FAD)](check.py) [![HiGHS solver](https://img.shields.io/badge/HiGHS%20solver-2e7d32)](check.py) [![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](models/checks.m) [![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](models/checks.m)

No affiliation or endorsement. Working paper, not peer reviewed. This is the fourth set of questions from projects in Germany and Italy: a salt cavern, the fee for the hydrogen network, wind power for a chemical site, hydrogen in a town gas network and a gas turbine with hydrogen. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/company-questions-4/) in English, German, Italian or Punjabi.

![Results of the five studies](../../docs/figures/company_batch4_gate.png)

## Results

- **C16 What a hydrogen cavern earns.** Not in this model. With a store for 3 days, a hydrogen plant saves 70 million EUR of power costs per year. A cavern for 230 GWh saves 75 million EUR, hardly more. Large caverns are useful for something else: if the same hydrogen is needed only in the 1,000 dearest hours of the year, the store must hold 217 GWh.
- **C17 One fee for the whole hydrogen network.** About 78 GW by 2040, entries and exits together. If these bookings come five years later, the fee would have to be 28.8 EUR. For one kg, entry and exit cost 0.33 EUR if they are used for 6,000 full hours per year, and 0.98 EUR with 2,000 hours.
- **C18 Surplus wind power as steam.** With 100 MW of wind power, 42 % of the need is covered in the same hour, with 200 MW 62 %. The surplus then brings 69 EUR/MWh at the market, while the mean price is 89 EUR. An electric boiler that turns it into steam in cheap hours raises this to 81 EUR. With fees of 20 EUR/MWh on its power, the boiler is hardly worth building.
- **C19 Solar hydrogen in a town gas network.** About 5,800 homes at 20 %. With the mean of the year one would expect only 1,800. Without the tank for 550 kg it takes 11,000 homes, and with a limit of 5 % about 25,900.
- **C20 A gas turbine with hydrogen.** With natural gas it runs about 5,900 hours per year. With half the volume as hydrogen at 4 EUR/kg it runs only 2,200. Half the volume is just 23 % of the energy, but already 8.9 t of hydrogen per hour. Hydrogen costs as much as gas with its CO₂ price only at 1.7 EUR/kg.

## What is assumed

- **C16 What a hydrogen cavern earns.** Assumed: electrolyzers with 500 MW for a steady need of 250 MW, 54 kWh per kg, 1.5 kWh per kg to fill the store, 1 % loss, 2,000 EUR per kW, 7 % interest and 20 years. The extra electrolyzers cost 62 million EUR per year. A cavern costs 3.66 USD per kWh in a US study, taken here as the same number in EUR. That makes 15 EUR per kg and year. The model knows all prices of 2025 in advance. If it only knows them until the end of the day, the cavern saves 65 million EUR. Grid fees and the gas that must always stay in the cavern are left out.
- **C17 One fee for the whole hydrogen network.** Assumed: 19 billion EUR spent in equal parts from 2025 to 2032, bookings that grow in equal steps, 5 % interest on the network, 3 % on the account and 1.5 % upkeep per year, all without inflation. At the lowest point, in 2038, 8.2 billion EUR are missing. With 30 % fewer bookings the fee would have to be 35.7 EUR. Capacity counts with the upper heating value of 39.4 kWh per kg. Discounts, the share paid by the state and real bookings are left out. The Bundesnetzagentur reviews the fee at least every three years.
- **C18 Surplus wind power as steam.** I had no wind data for the sea. The model uses the wind in Papenburg in 2025, 1.39 times as strong, so that it gives 3,700 full hours per year. That number is an assumption too. Also assumed: a boiler with 76 MW for 150 EUR per kW, gas at 35 EUR/MWh and CO₂ at 80 EUR/t, so that 1 MWh of power is worth 55 EUR as steam. With 200 MW of wind power the boiler saves 12,100 t of CO₂ per year. 10 % of the surplus comes in hours with a price of zero or less. The real need and the contract price of Covestro are not public.
- **C19 Solar hydrogen in a town gas network.** Public are 0.5 MW of electrolyzers, 1 MW of panels and the tank. Weather data for Sestu in 2025. Assumed: 250 m³ of gas per home and year for hot water and cooking and 450 m³ for heating, no shops or factories, and electrolyzers that only follow the sun. They make 26 t per year in the model, Italgas names about 21 t. 20 % of the volume is only 7 % of the energy and saves 173 t of CO₂ per year. Each m³ then holds 14 % less energy, so the bill has to take the mix into account. With half the homes, 27 % of the hydrogen finds no place. The planned 70 t per year would need 7,600 full hours of these electrolyzers, more than the sun gives.
- **C20 A gas turbine with hydrogen.** The efficiency of 62.6 % with a steam turbine is public. Assumed: 800 MW, a smallest load of 30 %, 60 EUR per MW for each start, 3 EUR/MWh for upkeep, gas at 35 EUR/MWh and CO₂ at 80 EUR/t. At half load the efficiency is 10 % lower, from a UK report. The model knows all prices in advance and starts 212 times with natural gas. Full load with the mix needs about 480 MW of electrolyzers. Each t of CO₂ that is saved with hydrogen at 4 EUR/kg costs about 420 EUR. Heat, reserve power and changes of the efficiency with hydrogen are left out.

Every assumed value is marked with BOUND in [models.py](models.py).

## Run it

```bash
python scripts/build_company_batch4.py
```

Start it in the main folder of the repository. It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 6 | 6 |
| GAMS HIGHS | 5 | 5 |
| GNU Octave | 8 | 8 |
| MATLAB | 8 | 8 |
| Python, by stretches | 1 | 1 |
| Python, by hand | 1 | 1 |

I also ran the models in MATLAB. The MATLAB file is [checks.m](models/checks.m), it also runs in GNU Octave. To run it in MATLAB, open [scripts/matlab_checks.m](../../scripts/matlab_checks.m) and press Run.

## Sources and licence

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Weather data: ERA5, Open-Meteo.com](https://open-meteo.com/en/docs/historical-weather-api)
- [Krummhörn: Uniper](https://www.uniper.energy/energy-storage-uniper/hydrogen-storage/hpc-krummhorn)
- [Cost of a cavern: Pacific Northwest National Laboratory](https://www.pnnl.gov/sites/default/files/media/file/Hydrogen_Methodology.pdf)
- [400 km of hydrogen pipeline: FNB Gas](https://fnb-gas.de/en/news/gascade-puts-400-kilometers-of-hydrogen-core-network-into-operation/)
- [Fee for the core network: Bundesnetzagentur (German)](https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2025/20250714_Hochlauf.html)
- [Cost of the core network: Bloomberg](https://www.bloomberg.com/news/articles/2024-10-22/germany-approves-plans-for-19-billion-hydrogen-network)
- [Contract for wind power: Covestro](https://www.covestro.com/press/covestro-goes-for-green-electricity)
- [Contract for wind power: Ørsted](https://orsted.com/en/media/news/2019/12/799146415974816)
- [Sestu: Italgas](https://www.italgas.it/en/innovation/hyround/hydrogen-in-sestus-digitally-native-network)
- [Tests of the GT36: Power Magazine](https://www.powermag.com/press-releases/new-ansaldo-energia-gt36-validation-accomplished)
- [Efficiency of the GT36: Turbomachinery International](https://www.turbomachinerymag.com/view/presentation-of-the-first-gt36-gas-turbine-produced-in-genoa)
- [Efficiency at half load: UK Energy Research Centre](https://ukerc.rl.ac.uk/publications/technical_report/AdHoc_CCS_CC1011_12.pdf)

My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.
