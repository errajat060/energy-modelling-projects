"""Levelised cost of hydrogen (LCOH) of an electrolyzer, and what it depends on.

Educational model. All inputs are illustrative, not data of a real plant.
"""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Plant:
    capex: float = 1000.0      # EUR per kW of electrolyzer input
    opex_share: float = 0.03   # fixed operating cost per year, share of capex
    life: int = 20             # years
    wacc: float = 0.06         # cost of capital per year
    sec: float = 52.0          # kWh of electricity per kg of hydrogen
    hours: float = 4000.0      # full-load hours per year
    power_price: float = 60.0  # EUR per MWh


def annuity(wacc: float, life: int) -> float:
    """Capital recovery factor: share of the investment paid per year."""
    if wacc == 0:
        return 1.0 / life
    return wacc / (1.0 - (1.0 + wacc) ** -life)


def lcoh(p: Plant) -> dict:
    """Cost of 1 kg of hydrogen, split into capital, operation and electricity."""
    kg_per_kw_year = p.hours / p.sec
    capital = p.capex * annuity(p.wacc, p.life) / kg_per_kw_year
    operation = p.capex * p.opex_share / kg_per_kw_year
    electricity = p.power_price / 1000.0 * p.sec
    return {"capital": capital, "operation": operation, "electricity": electricity,
            "total": capital + operation + electricity}


def sensitivity(p: Plant, change: float = 0.2) -> dict:
    """Change of the total cost in EUR/kg if one input rises by `change` (20 % by default)."""
    base = lcoh(p)["total"]
    out = {}
    for name in ("capex", "power_price", "hours", "sec", "wacc"):
        out[name] = lcoh(replace(p, **{name: getattr(p, name) * (1 + change)}))["total"] - base
    return out


def hours_for_equal_shares(p: Plant) -> float:
    """Full-load hours at which capital plus operation cost as much as electricity."""
    fixed = p.capex * (annuity(p.wacc, p.life) + p.opex_share) * p.sec
    return fixed / (p.power_price / 1000.0 * p.sec)


if __name__ == "__main__":
    base = Plant()
    print("Base case:", {k: round(v, 2) for k, v in lcoh(base).items()})
    print("Effect of +20 % in one input (EUR/kg):", {k: round(v, 2) for k, v in sensitivity(base).items()})
    print("Hours with equal cost shares:", round(hours_for_equal_shares(base)))
    for h in (2000, 4000, 6000, 8000):
        print(h, "h ->", round(lcoh(replace(base, hours=h))["total"], 2), "EUR/kg")
