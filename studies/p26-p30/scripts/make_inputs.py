"""Generate illustrative inputs for P26-P30 (synthetic profiles, NOT measured SMARD/Terna data)."""
import json
from pathlib import Path
import numpy as np

T = 24
h = np.arange(T)
rng = np.random.default_rng(26)

def price_profile(base, amp, noise):
    p = base + amp * np.sin((h - 6) / 24 * 2 * np.pi) * -1 + rng.normal(0, noise, T)
    return np.clip(p, 5, None)

def pv_profile(peak):
    return np.clip(peak * np.sin((h - 6) / 12 * np.pi), 0, None)

# cap MW, kWh/kg (stack+compression), storage kg, daily offtake kg, start storage kg, PV share (0-1 of power free)
cases = {
    "P26": dict(region="DE", name="Lausitz", cap=40, kwh=54, smax=6000, demand=14000, s0=1500, price=price_profile(95, 35, 6), pv=pv_profile(0.35)),
    "P27": dict(region="DE", name="Ruhr",    cap=60, kwh=56, smax=4000, demand=22000, s0=1000, price=price_profile(105, 30, 6), pv=pv_profile(0.15)),
    "P28": dict(region="DE", name="Cavern",  cap=50, kwh=58, smax=20000, demand=18000, s0=5000, price=price_profile(98, 40, 6), pv=pv_profile(0.20)),
    "P29": dict(region="IT", name="South PV", cap=45, kwh=54, smax=5000, demand=12000, s0=800, price=price_profile(120, 50, 8), pv=pv_profile(0.70)),
    "P30": dict(region="IT", name="North hub", cap=35, kwh=55, smax=3500, demand=13000, s0=700, price=price_profile(135, 55, 8), pv=pv_profile(0.25)),
}

Path("data").mkdir(exist_ok=True)
out = {}
for pid, c in cases.items():
    eff_price = c["price"] * (1 - c["pv"])
    hourly_off = c["demand"] / T
    out[pid] = {**{k: v for k, v in c.items() if k not in ("price", "pv")},
                "price": eff_price.round(3).tolist(), "offtake": [hourly_off] * T}
    lines = [f"Scalar cap /{c['cap']}/, kwh /{c['kwh']}/, stmax /{c['smax']}/, s0 /{c['s0']}/;",
             "Parameter price(t) /"]
    lines += [f"t{i+1} {eff_price[i]:.4f}" for i in range(T)] + ["/;", "Parameter off(t) /"]
    lines += [f"t{i+1} {hourly_off:.4f}" for i in range(T)] + ["/;"]
    Path(f"data/{pid}.inc").write_text("\n".join(lines) + "\n")
Path("data/p26_p30_inputs.json").write_text(json.dumps(out, indent=2))
print("Inputs written for", ", ".join(out))
