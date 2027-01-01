"""Surrogate regression on solved dispatch LPs: predict EUR/kg H2 from scenario inputs, scored on held-out data."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import RidgeCV
from sklearn.model_selection import KFold, cross_val_predict, train_test_split
from sklearn.metrics import r2_score, mean_absolute_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

T = 24
h = np.arange(T)
rng = np.random.default_rng(42)

def solve(mean_p, amp, pv_peak, cap, kwh, smax, demand):
    price = np.clip(mean_p - amp * np.sin((h - 6) / 24 * 2 * np.pi) + rng.normal(0, 6, T), 5, None)
    pv = np.clip(pv_peak * np.sin((h - 6) / 12 * np.pi), 0, None)
    price = price * (1 - pv)
    k = 1000 / kwh; off = demand / T; s0 = 0.25 * smax
    A = np.zeros((T, 2 * T)); b = np.full(T, -off); b[0] += s0
    for t in range(T):
        A[t, T + t] = 1; A[t, t] = -k
        if t: A[t, T + t - 1] = -1
    bounds = [(0, cap)] * T + [(0, smax)] * (T - 1) + [(s0, smax)]
    r = linprog(np.r_[price, np.zeros(T)], A_eq=A, b_eq=b, bounds=bounds, method="highs")
    return r.fun / demand if r.status == 0 else np.nan

X, y = [], []
while len(y) < 3000:
    p = [rng.uniform(70, 150), rng.uniform(10, 60), rng.uniform(0, 0.8), rng.uniform(25, 80),
         rng.uniform(50, 60), rng.uniform(2000, 20000), rng.uniform(8000, 24000)]
    v = solve(*p)
    if np.isfinite(v): X.append(p); y.append(v)
X, y = np.array(X), np.array(y)
names = ["mean_price", "price_amp", "pv_peak", "cap_MW", "kWh_per_kg", "storage_kg", "demand_kg"]

models = {
    "Ridge poly(2)": make_pipeline(StandardScaler(), PolynomialFeatures(2), RidgeCV(alphas=np.logspace(-4, 2, 20))),
    "Ridge poly(3)": make_pipeline(StandardScaler(), PolynomialFeatures(3), RidgeCV(alphas=np.logspace(-4, 2, 20))),
    "Gradient boosting": GradientBoostingRegressor(n_estimators=400, max_depth=4, learning_rate=0.05, random_state=0),
}
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=1)
out = {"n_scenarios": len(y), "target_range_eur_per_kg": [float(y.min()), float(y.max())], "models": {}}
fig, axs = plt.subplots(1, len(models), figsize=(11, 3.6), dpi=200)
for ax, (n, m) in zip(axs, models.items()):
    cv = cross_val_predict(m, Xtr, ytr, cv=KFold(5, shuffle=True, random_state=0))
    m.fit(Xtr, ytr); pr = m.predict(Xte)
    out["models"][n] = dict(cv_r2=round(r2_score(ytr, cv), 4), test_r2=round(r2_score(yte, pr), 4),
                            test_mae_eur_per_kg=round(mean_absolute_error(yte, pr), 4))
    ax.scatter(yte, pr, s=4, alpha=.5); lim = [y.min(), y.max()]; ax.plot(lim, lim, "k--", lw=.8)
    ax.set_title(f"{n}\nheld-out R²={out['models'][n]['test_r2']:.3f}", fontsize=8)
    ax.set_xlabel("solved LP EUR/kg"); ax.set_ylabel("predicted")
fig.tight_layout(); fig.savefig("plots/p26_p30_regression.png")
gb = models["Gradient boosting"]
out["gb_feature_importance"] = dict(zip(names, gb.feature_importances_.round(4).tolist()))
Path("data/p26_p30_regression.json").write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
