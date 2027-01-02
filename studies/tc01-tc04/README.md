# TC-01 to TC-04: four studies on metal hydrides

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](models.py) [![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](models.py) [![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)](models.py) [![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)](figure.py) [![GAMS](https://img.shields.io/badge/GAMS-1f5fa8)](models) [![CONOPT solver](https://img.shields.io/badge/CONOPT%20solver-6A1B9A)](check.py) [![IPOPT solver](https://img.shields.io/badge/IPOPT%20solver-AD1457)](check.py) [![GNU Octave](https://img.shields.io/badge/GNU%20Octave-0790C0?logo=octave&logoColor=white)](models/checks.m) [![CoolProp](https://img.shields.io/badge/CoolProp-00695C)](check.py)

Working paper, not peer reviewed. Some metals soak up hydrogen when they are cold and give it back when they are warm. Four small models show what that can do: clean hydrogen, compress it, store it and make cold. [Read it on the website](https://errajat060.github.io/energy-modelling-projects/metal-hydrides/).

![Results of the four studies](../../docs/figures/thermochemical_h2_gate.png)

## Results

- **TC-01 Cleaning hydrogen from N₂ and CO₂.** From a gas that is half hydrogen, the bed recovers 79 % at 10 bar and 90 % at 20 bar. Without flushing, the gas left in the pores limits the purity to 98.3 %.
- **TC-02 Compressing hydrogen with heat.** Delivering at 12 bar takes 27 minutes per cycle, at 18 bar 58 minutes. Each kilogram needs about 4.9 kWh of heat in both cases.
- **TC-03 A tank that works at room temperature.** No heater is needed, but emptying is slow. With water, a 10 mm layer charges in 7 minutes and empties in 47. Pressed with graphite it empties in 28 minutes, and with plain air it takes about 12 hours.
- **TC-04 Making cold with a hydrogen compressor.** On paper about 3.7 kWh of cooling at 35 °C outside and 2.7 kWh at 45 °C. Published experiments reached 1.8 and 0.95, so real systems still lose much on the way.

## What is assumed

- **TC-01.** Nitrogen is treated as inert. CO₂ is not: it can slow the uptake and lower the capacity of the metal. If the reaction were ten times slower, charging would take 16 instead of 5 minutes. The factor of ten is assumed. The model leaves out gas that blocks the way inside the bed, and damage over many cycles.
- **TC-02.** A layer of 10 mm, cooled and heated by water, filled between 10 and 90 %. At 12 bar, 100 kg of alloy deliver 2.4 kg per hour, at 18 bar 1.1 kg. Tubes and vessel are left out, so a real machine needs more heat and time.
- **TC-03.** When charging, the metal can warm up to 67 °C, far above the water. When emptying, it can only cool to 12 °C, so just 8 degrees drive the heat in. Assumed heat transfer: 1,000 W/m²K for water and 20 W/m²K for air. The tank is a flat layer without fins.
- **TC-04.** Alloy TiFe, room at 15 °C, 5 degrees difference at each bed, compressor efficiency 55 %. Fans, pumps and pressure losses are left out. The measured systems had other alloys and conditions. I did not build or test a system.

The equations are at the top of [models.py](models.py). The [screening of 110 alloy pairs](https://github.com/errajat060/metal-hydride-compressor-screening) covers two-stage compression at equilibrium.

## Run it

```bash
../../scripts/setup_thermochemical_h2.sh
```

It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave, CoolProp and COMSOL are used if they are installed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons | Passed |
|---|---|---|
| GAMS CONOPT | 3 | 3 |
| GAMS IPOPT | 3 | 3 |
| GNU Octave | 7 | 7 |
| Python, finer grid | 1 | 1 |
| Python, energy balance | 2 | 2 |
| CoolProp | 2 | 2 |
| COMSOL | – | – |

COMSOL: [inputs and steps](models/comsol/README.md).

## Sources and licence

- [Alloy data: Modi and Aguey-Zinsou (2021)](https://doi.org/10.3389/fenrg.2021.616115)
- [Reaction speed: Ranjith and Satheesh (2026)](https://doi.org/10.3389/fmech.2026.1961950)
- [Density and heat capacity: Wu et al. (2026)](https://doi.org/10.3390/ma19071308)
- [Heat conduction and porosity: Wang et al. (2026)](https://doi.org/10.1016/j.icheatmasstransfer.2025.109972)
- [Graphite compacts: Rodriguez Sanchez et al. (2003)](https://doi.org/10.1016/S0360-3199(02)00057-5)
- [Effect of CO₂: Hanada et al. (2015)](https://doi.org/10.1016/j.jallcom.2015.05.253)
- [Measured cooling: Park et al. (2002)](https://doi.org/10.1016/S0360-3199(01)00187-2)
- [Measured cooling: Jana and Muthukumar (2024)](https://doi.org/10.1016/j.ijhydene.2023.07.007)

My code and text: MIT licence. The material values belong to the cited papers. I have no link to their authors.
