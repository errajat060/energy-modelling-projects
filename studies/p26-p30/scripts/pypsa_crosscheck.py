"""Cross-check P26 with PyPSA + HiGHS (same LP as GAMS/SciPy)."""
import json
import pandas as pd
import pypsa

c = json.load(open("data/p26_p30_inputs.json"))["P26"]
T = 24
snap = pd.RangeIndex(T)
n = pypsa.Network()
n.set_snapshots(snap)
n.add("Bus", "power"); n.add("Bus", "h2")
# grid supply at the (PV-adjusted) hourly price
n.add("Generator", "grid", bus="power", p_nom=1e3, marginal_cost=pd.Series(c["price"], index=snap))
n.add("Link", "electrolyzer", bus0="power", bus1="h2", p_nom=c["cap"], efficiency=1000 / c["kwh"])
n.add("Store", "tank", bus="h2", e_nom=c["smax"], e_initial=c["s0"], e_cyclic=False)
n.add("Load", "offtake", bus="h2", p_set=c["offtake"][0])
def keep_end_level(n, sns):
    e = n.model["Store-e"].sel(name="tank", snapshot=sns[-1])
    n.model.add_constraints(e >= c["s0"], name="end_storage")

n.optimize(solver_name="highs", extra_functionality=keep_end_level)
print("PyPSA objective EUR:", round(n.objective, 2))
print("end storage kg:", round(float(n.stores_t.e["tank"].iloc[-1]), 1), "start:", c["s0"])
