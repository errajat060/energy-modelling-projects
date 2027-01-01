"""Cost of one kWh delivered from a battery or from hydrogen, depending on how long the store lasts.

A battery is cheap in power and expensive in energy. Hydrogen is the other way round.
Educational model. All inputs are illustrative, not quotes.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Store:
    name: str
    power_capex: float    # EUR per kW delivered
    energy_capex: float   # EUR per kWh stored
    efficiency: float     # electricity out per electricity in
    life: int             # years
    opex_share: float = 0.02


BATTERY = Store("battery", power_capex=100.0, energy_capex=250.0, efficiency=0.90, life=15)
HYDROGEN = Store("hydrogen", power_capex=2500.0, energy_capex=10.0, efficiency=0.35, life=20)


def annuity(wacc: float, life: int) -> float:
    return wacc / (1.0 - (1.0 + wacc) ** -life) if wacc else 1.0 / life


def cost_per_kwh(s: Store, hours: float, cycles: float = 50.0, power_price: float = 40.0, wacc: float = 0.06) -> float:
    """EUR per kWh delivered by 1 kW that discharges for `hours` hours, `cycles` times a year."""
    cycles = min(cycles, 8760.0 / (2.0 * hours))  # discharging and recharging must fit into the year
    delivered = hours * cycles
    fixed = (s.power_capex + s.energy_capex * hours) * (annuity(wacc, s.life) + s.opex_share)
    charging = power_price / 1000.0 / s.efficiency
    return fixed / delivered + charging


def crossover(cycles: float = 50.0, **kw) -> float:
    """Discharge time in hours above which hydrogen is cheaper than the battery."""
    lo, hi = 0.1, 10000.0
    if cost_per_kwh(HYDROGEN, hi, cycles, **kw) >= cost_per_kwh(BATTERY, hi, cycles, **kw):
        return float("inf")
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if cost_per_kwh(HYDROGEN, mid, cycles, **kw) < cost_per_kwh(BATTERY, mid, cycles, **kw):
            hi = mid
        else:
            lo = mid
    return hi


if __name__ == "__main__":
    for h in (2, 4, 8, 24, 100, 500, 2000):
        b, g = cost_per_kwh(BATTERY, h), cost_per_kwh(HYDROGEN, h)
        print(f"{h:>5} h: battery {b:.2f}  hydrogen {g:.2f} EUR/kWh")
    for c in (10, 50, 200):
        print(f"{c} cycles a year: hydrogen is cheaper above {crossover(c):.0f} h")
