"""Work to compress hydrogen in stages with cooling between the stages.

Educational model with an ideal gas. Real hydrogen at 350 bar and more is not ideal,
so the work at high pressure is underestimated.
"""
from math import log

R = 4124.0           # J/(kg K), specific gas constant of hydrogen
GAMMA = 1.41         # heat capacity ratio of hydrogen near room temperature
LHV = 33.3           # kWh/kg, lower heating value of hydrogen
J_PER_KWH = 3.6e6


def work(p_in: float, p_out: float, stages: int = 1, t_in: float = 300.0, efficiency: float = 0.75) -> float:
    """Electricity in kWh per kg of hydrogen for `stages` equal pressure ratios, cooled to t_in after each."""
    if p_out <= p_in or stages < 1:
        raise ValueError("p_out must be above p_in and stages at least 1")
    ratio = (p_out / p_in) ** (1.0 / stages)
    k = (GAMMA - 1.0) / GAMMA
    per_stage = R * t_in / k * (ratio ** k - 1.0)
    return stages * per_stage / efficiency / J_PER_KWH


def isothermal_limit(p_in: float, p_out: float, t_in: float = 300.0, efficiency: float = 0.75) -> float:
    """Lowest possible work: infinitely many stages with perfect cooling."""
    return R * t_in * log(p_out / p_in) / efficiency / J_PER_KWH


def outlet_temperature(p_in: float, p_out: float, stages: int = 1, t_in: float = 300.0) -> float:
    """Gas temperature in K at the end of one stage, before the cooler."""
    ratio = (p_out / p_in) ** (1.0 / stages)
    return t_in * ratio ** ((GAMMA - 1.0) / GAMMA)


def share_of_energy(p_in: float, p_out: float, stages: int) -> float:
    """Compression work as a share of the heating value of the hydrogen."""
    return work(p_in, p_out, stages) / LHV


if __name__ == "__main__":
    for p_in, p_out in ((30, 350), (30, 700), (1, 350)):
        print(f"{p_in} -> {p_out} bar")
        for n in (1, 2, 3, 4, 6):
            print(f"  {n} stages: {work(p_in, p_out, n):.2f} kWh/kg, "
                  f"{share_of_energy(p_in, p_out, n) * 100:.1f} % of LHV, "
                  f"{outlet_temperature(p_in, p_out, n):.0f} K before cooler")
        print(f"  limit: {isothermal_limit(p_in, p_out):.2f} kWh/kg")
