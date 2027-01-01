# Five new small models

First estimates with few inputs. They have no paper and are not validated with a real plant.

| Model | Question | Main result | Solved in |
|---|---|---|---|
| [Salt cavern for hydrogen](https://errajat060.github.io/energy-modelling-projects/hub/#study-cavern) | How much does a salt cavern save when power prices swing? | A cavern for two weeks of use lowers the electricity cost from 4.75 to 2.94 EUR/kg, with an electrolyzer twice as large as the need. | Python and GAMS |
| [Solid oxide or PEM](https://errajat060.github.io/energy-modelling-projects/hub/#study-soec) | When is a hot electrolyzer cheaper to run than PEM? | From about 3,300 hours per year the solid oxide type has the lower energy cost, with 0.25 % wear per 1000 hours. | Python and Octave |
| [Hydrogen in a liquid carrier](https://errajat060.github.io/energy-modelling-projects/hub/#study-carrier) | Does a liquid carrier save energy on the road? | Not without waste heat. Setting the hydrogen free takes 10.0 kWh/kg of heat, and that is more than all the diesel for 300 km. | Python and Octave |
| [Methanol from hydrogen](https://errajat060.github.io/energy-modelling-projects/hub/#study-methanol) | How large should the hydrogen buffer of a methanol plant be? | A buffer of 12 hours lowers the electricity cost from 897 to 615 EUR per t of methanol, with a reactor that always runs at full load. | Python and GAMS |
| [Wind power without a cable](https://errajat060.github.io/energy-modelling-projects/hub/#study-wind) | What can hydrogen do with wind power that the cable cannot carry? | A 1000 MW wind farm with a 700 MW cable loses about 777 GWh per year, 16 % of its power. | Python and Octave |

![Main results of the five models](results.png)

## Run

```
pip install -r studies/requirements.txt
python studies/models.py      # writes results.json, with --check it only compares
gams stores.gms               # cavern and methanol, two weeks
octave checks.m               # solid oxide, carrier and wind, also runs in MATLAB
```

## Checks

- The two weeks of the cavern and the methanol model give 6.628927 EUR/kg and 976.460782 EUR/t in Python (HiGHS) and in GAMS with CPLEX, HiGHS, CBC, SoPlex, CONOPT and IPOPT.
- Solid oxide, carrier and wind give the same numbers in Python and Octave. I did not run them in MATLAB.
- The same answer twice shows that the equations are solved correctly. It does not show that the assumptions are right.

- GitHub solves all five models again at every change and compares the numbers.

## Limits and sources

- **Salt cavern for hydrogen:** All prices of 2025 are known in advance. The cost of the cavern, the cushion gas and the larger electrolyzer is not included. Sources: [Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0](https://www.smard.de/en), [DEEP.KBB on 10 bar per day](https://smri.memberclicks.net/assets/docs/Abstracts/2023/Spring/MP2023S_Hasanpour%202.pdf).
- **Solid oxide or PEM:** Steam is bought for 30 EUR/MWh. Stack prices are not included, and the electricity need of both types is my assumption. Sources: [Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0](https://www.smard.de/en), [US Department of Energy, wear and stack targets](https://www.energy.gov/node/4827231).
- **Hydrogen in a liquid carrier:** Truck load, diesel use and compression are my assumptions. The energy for loading the carrier, and all costs, are left out. Sources: [Capacity and heat of the carrier, in US patent 12,209,018](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12209018).
- **Methanol from hydrogen:** All prices of 2025 are known in advance. The load limits of the reactor are my assumption. CO₂, plant and heat are not included. Sources: [Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0](https://www.smard.de/en), [Related study: Mucci, Mitsos and Bongartz, 2023](https://arxiv.org/abs/2305.18338).
- **Wind power without a cable:** All turbines see the same wind, so the model gives more power at full load than a real wind farm. No costs. Sources: [BSH, wind at FINO1](https://digitale-bibliothek.bsh.bund.de/viewer/fulltext/189920/9/).

## All inputs

| Name | Value | Meaning | Source |
|---|---|---|---|
| `need_pem` | 53.2 | MWh per t of hydrogen | best load of my alkaline plant model, used for PEM too |
| `need_soec` | 38 | MWh of electricity per t of hydrogen, steam comes from outside | my assumption, above the 34 of the stack alone (US DOE) |
| `steam` | 9 | MWh of steam per t of hydrogen | my assumption |
| `steam_price` | 30 | EUR per MWh | my assumption |
| `hold` | 0.05 | share of full power that keeps the hot stack warm | my assumption |
| `life` | 40000 | hours that both stacks run | my assumption |
| `wear_pem` | 0.2 | % more electricity per 1000 h | my assumption |
| `p_low` | 60 | bar, lowest cavern pressure | my assumption |
| `p_high` | 180 | bar, highest cavern pressure | my assumption |
| `p_day` | 10 | bar of pressure change per day at most | rate studied by DEEP.KBB |
| `compress` | 1 | MWh per t of hydrogen into the cavern | my assumption |
| `heat_mol` | 65.4 | kJ per mol of hydrogen set free from dibenzyltoluene | literature |
| `capacity` | 0.062 | t of hydrogen per t of loaded carrier | literature |
| `usable` | 0.9 | share of this hydrogen that comes out | my assumption |
| `burner` | 0.9 | heat used of the heat made | my assumption |
| `tank` | 24 | t of carrier per truck | my assumption |
| `gas_trailer` | 1 | t of hydrogen per trailer with compressed gas | my assumption |
| `gas_energy` | 3 | kWh per kg to compress the hydrogen for the trailer | my assumption |
| `truck` | 3.5 | kWh of diesel per km | my assumption |
| `wind_scale` | 11.2 | m/s, Weibull scale at FINO1, 102 m, 2004 to 2009 | BSH |
| `wind_shape` | 2.26 | Weibull shape at FINO1 | BSH |
| `farm` | 1000 | MW | my assumption |
| `farm_loss` | 0.1 | lost in the wakes and by faults | my assumption |

## Additional Italy-inspired hydrogen screening models

Five illustrative models, with adjustable scenarios and clearly stated limits, are documented in [italy-hydrogen](italy-hydrogen/README.md). They use Python and were not part of the earlier GAMS or Octave comparisons described below.

## Licence

Code and text: MIT. `prices_2025.csv`: Bundesnetzagentur | [SMARD.de](https://www.smard.de/en), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), only the time and price columns, unchanged values. All drawings are my own. AI tools helped with code and text.
