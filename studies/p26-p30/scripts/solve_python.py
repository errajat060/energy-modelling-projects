"""Solve P26-P30 dispatch LPs with SciPy HiGHS; write results + figure."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

inputs = json.loads(Path("data/p26_p30_inputs.json").read_text())
T = 24
res = {}
for pid, c in inputs.items():
    price = np.array(c["price"]); off = np.array(c["offtake"]); k = 1000 / c["kwh"]
    # vars: x[0..T-1], s[0..T-1]; s_t - s_{t-1} - k x_t = -off_t
    A = np.zeros((T, 2 * T)); b = np.zeros(T)
    for t in range(T):
        A[t, T + t] = 1; A[t, t] = -k
        if t > 0: A[t, T + t - 1] = -1
        b[t] = -off[t] + (c["s0"] if t == 0 else 0)
    bounds = [(0, c["cap"])] * T + [(0, c["smax"])] * (T - 1) + [(c["s0"], c["smax"])]
    r = linprog(np.r_[price, np.zeros(T)], A_eq=A, b_eq=b, bounds=bounds, method="highs")
    x = r.x[:T]
    res[pid] = dict(name=c["name"], region=c["region"], status=r.message.split(".")[0],
                    cost_eur=round(r.fun, 2), h2_kg=round(sum(off)),
                    eur_per_kg_power=round(r.fun / sum(off), 3), full_load_h=round(x.sum() / c["cap"], 2),
                    x=x.round(3).tolist())
Path("data/p26_p30_results_python.json").write_text(json.dumps(res, indent=2))

ids = list(res)
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8), dpi=200)
colors = ["#0284c7"] * 3 + ["#16a34a"] * 2
ax[0].bar(ids, [res[i]["eur_per_kg_power"] for i in ids], color=colors)
ax[0].set_title("P26-P30 electricity cost per kg H2 (solved LP)")
ax[0].set_ylabel("EUR/kg H2 (power only)"); ax[0].grid(axis="y", ls="--", alpha=.4)
for i, pid in enumerate(ids):
    ax[1].step(range(T), res[pid]["x"], where="mid", label=f"{pid} {res[pid]['name']}")
ax[1].set_title("Optimal electrolyzer dispatch"); ax[1].set_xlabel("hour"); ax[1].set_ylabel("MW")
ax[1].legend(fontsize=6); ax[1].grid(ls="--", alpha=.4)
fig.text(0.5, 0.005, "Synthetic illustrative inputs - not measured market data", ha="center", fontsize=7)
fig.tight_layout(); fig.savefig("plots/p26_p30_benchmarks.png")
for i in ids:
    print(i, res[i]["name"], res[i]["status"], "cost", res[i]["cost_eur"], "EUR/kg", res[i]["eur_per_kg_power"], "FLH", res[i]["full_load_h"])
