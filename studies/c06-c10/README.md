# C06 to C10: five more questions behind public projects

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CPLEX solver](https://img.shields.io/badge/CPLEX%20solver-052FAD)](check.py) [![HiGHS solver](https://img.shields.io/badge/HiGHS%20solver-2e7d32)](check.py) [![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](models/checks.m) [![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](models/checks.m) [![CoolProp](https://img.shields.io/badge/CoolProp-00695C)](check.py)

No affiliation or endorsement. Working paper, not peer reviewed. This is the second set of questions from projects in Germany and Italy: heat and power for a factory, hydrogen for chemistry and biofuels, a test loop and the risk in building a pipeline. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/company-questions-2/) in English, German, Italian or Punjabi.

![Results of the five studies](../../docs/figures/company_batch2_gate.png)

## Results

- **C06 A factory plant that could burn hydrogen.** 10 % hydrogen by volume saves only 3 % of the CO₂, because a cubic metre of hydrogen holds much less energy than one of natural gas. The plant is cheaper than a gas boiler once power costs more than 58 EUR/MWh. At the prices of 2025 it would run 7,905 hours.
- **C07 Electrolysis, pyrolysis or reforming.** With power at 80 EUR/MWh, energy and CO₂ cost 4.32 EUR/kg for electrolysis, 3.01 EUR/kg for pyrolysis and 2.28 EUR/kg for reforming natural gas. Electrolysis is cheaper than pyrolysis only when power costs less than 50 EUR/MWh. In 2025 that was the case in 1,515 hours.
- **C08 A hydrogen loop for tests.** A tank for 321 kg holds 7 hours of full production. It lets the stacks run in cheap hours and cuts the power costs from 147,000 to 80,000 EUR per year, compared with a tank for 46 kg. The fuel cell gives back about 31 % of the power.
- **C09 Hydrogen for a biorefinery.** 12,500 to 19,000 t of hydrogen per year, depending on the feed. Made from gas, this causes up to 171,000 t of CO₂. Replacing all of it takes about 167 MW of electrolyzers and costs 439 EUR per t of CO₂, if that hydrogen costs 5.5 EUR/kg.
- **C10 What delays cost in a pipeline project.** One year of delay costs as much as 5 % higher building costs. With the overruns of past projects and up to four years of delay, 8 out of 10 results are between 0.15 and 0.29 EUR/kg. The plan was 0.17 EUR/kg.

## What is assumed

- **C06 A factory plant that could burn hydrogen.** Assumed: gas at 35 EUR/MWh, CO₂ at 80 EUR/t, a plant that uses 91 % of its fuel, a boiler with 92 %, steady heat demand, half load as the lowest load and 5,000 EUR per start. With these starts the plant starts 53 times per year, without start costs 231 times. Hydrogen would cost the same as gas with CO₂ at 1.7 EUR/kg. Grid fees and taxes are left out.
- **C07 Electrolysis, pyrolysis or reforming.** BASF says that pyrolysis needs about one fifth of the electricity. Processes with plasma need up to 39 kWh/kg, and then the limit is 143 EUR/MWh. If the carbon sells for 200 EUR/t, it is 36 EUR/MWh. Assumed: gas at 35 EUR/MWh, CO₂ at 80 EUR/t and a yield of 90 %. Where the power comes from matters: with the German mix of 2025, electrolysis causes 18.6 kg of CO₂ per kg and reforming 9.0 kg. Both are equal at 166 g of CO₂ per kWh.
- **C08 A hydrogen loop for tests.** The volume of the real tank is not public, so 100 m³ is assumed. Also assumed: tests on working days from 8 to 16 h that use as much hydrogen as one stack makes, a fuel cell with 50 % efficiency and 25 EUR per start. Starts wear out the stacks: if one costs 100 EUR instead of nothing, the best plan has 340 instead of 685 starts, and power costs 10 % more. Prices are market prices of 2025 without fees.
- **C09 Hydrogen for a biorefinery.** The hydrogen demand of 2.5 to 3.8 % comes from a data sheet of the process, not from Eni. Assumed: the electrolyzers run 5,000 full hours and the plant uses a feed mix that needs less hydrogen. Choosing such a feed is the first step in the model, at 83 EUR per t of CO₂. This number depends on my assumption that the easier feed costs 15 EUR/t more.
- **C10 What delays cost in a pipeline project.** The pipeline is the one from study C04: 1,900 km, 2 million t per year, without electricity. Overruns come from about 200 public oil and gas projects: 18 % on average with a spread of 29 %. For 400 pipelines the average was only 7 %. Assumed: 6 % interest, five years of building, a pipe that fills up over ten years, and a delay of zero to four years. In 82 % of the random runs the result was above the plan. This says nothing about a real project or about Saipem.

Every assumed value is marked with BOUND in [models.py](models.py).

## Run it

```bash
python scripts/build_company_batch2.py
```

Start it in the main folder of the repository. It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CPLEX | 4 | 4 |
| GAMS HIGHS | 5 | 5 |
| GNU Octave | 7 | 7 |
| MATLAB | 7 | 7 |
| Python, exact mean | 1 | 1 |
| Python, by hand | 1 | 1 |
| CoolProp | 1 | 1 |

I also ran the models in MATLAB. The MATLAB file [checks.m](models/checks.m) also runs in GNU Octave. To run it in MATLAB, open [scripts/matlab_checks.m](../../scripts/matlab_checks.m) and press Run.

## Sources and licence

- [Power prices: Bundesnetzagentur, SMARD.de](https://www.smard.de/en)
- [Plant in Neuss: gasworld](https://www.gasworld.com/story/e-on-and-mm-neuss-commission-hydrogen-ready-chp-plant-in-germany/2161208.article/)
- [22 and 59 MW: Bayern Innovativ](https://www.bayern-innovativ.de/en/emagazine/detail/eon-puts-fully-automated-chp-plant-into-operation)
- [54 MW in Ludwigshafen: BASF](https://www.basf.com/global/en/media/news-releases/2025/03/p-25-046)
- [Methane pyrolysis: BASF](https://www.basf.com/global/en/media/news-releases/2025/12/p-25-241)
- [Pyrolysis with plasma: Argonne National Laboratory](https://www.anl.gov/argonne-scientific-publications/pub/200535)
- [CO₂ of German power: Umweltbundesamt](https://www.umweltbundesamt.de/themen/co2-emissionen-pro-kilowattstunde-strom-2025-nur)
- [Loop in Bamberg: pv magazine](https://www.pv-magazine.com/2025/11/06/bosch-starts-up-2-5-mw-hydrogen-electrolyzer-in-germany/)
- [Livorno: Eni](https://www.eni.com/en-IT/media/press-release/2024/01/eni-moves-ahead-with-conversion-of-the-livorno-refinery-into-a-bio-refinery.html)
- [Hydrogen demand: Ecofining data sheet](https://www.honeywell.com/content/dam/honcorp/us-en/pat/solutions/refining/documents/hon-uop-ecofining-process-datasheet.pdf)
- [Pipelines under the sea: gasworld](https://www.gasworld.com/story/rina-approves-saipems-subsea-hydrogen-pipeline-proposal/2113455.article/)
- [Cost overruns: Rui et al. (2017)](https://is.muni.cz/el/fss/jaro2017/MEB439/um/Rui_et_al.__2017.pdf)

My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.
