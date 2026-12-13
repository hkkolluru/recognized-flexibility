"""Robustness and transfer analyses (9 December 2026). Writes its own files in results/ only.

Usage: uv run python experiments/05_robustness_and_transfer.py [--quick]
Reads config.json; existing result files are never written. All analyses use the E1 setting (sourcing switches,
origin U x lanes L, other domains at baseline observability) unless stated.

(a)  More seeds and larger samples. E1 grid (h = 0.1) on 20 seeds: the original 5 (101-505) plus 15 new
     independent seeds (1001-1015). Per seed: corner interaction and every cell's cross-difference. Separately,
     the original 5 seeds with 4 x the options (80,000 per type): corner interaction per seed.
(b)  Grid resolution. E1 on the original 5 seeds at h = 0.2, 0.1 and 0.05. Per seed: corner interaction (identical
     across h by construction; recorded as a check) and the mean absolute local interaction on a resolution-free
     scale, |Delta| / h^2 (an estimate of the absolute cross-partial derivative).
(c)  Fixed-weight transfer of the visibility index. Weights fitted once on baseline profiles; evaluated without
     refitting on held-out profiles under each E6 variant (confidence standard, tariff, prior width, form of w),
     against the equal-weight index (baseline mapping) and against weights refitted under the variant.
     750 profiles per condition (rng 999, as E4): first 375 train, last 375 test; R averaged over the 5 seeds.
"""
import csv, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from recognized_flexibility.model import draw, evaluate  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for _sub in ('simulation', 'per_seed', 'interactions', 'channels', 'robustness'):
    os.makedirs(os.path.join(ROOT, "results", _sub), exist_ok=True)
RES = os.path.join(ROOT, "results")
CFG = json.load(open(os.path.join(ROOT, "config", "parameters.json")))
BASE = CFG["baseline_observability"]
QUICK = "--quick" in sys.argv
SEEDS5 = CFG["seeds"]
NEW_SEEDS = list(range(1001, 1016))
if QUICK:
    for k in ("sourcing", "lane", "flow"):
        CFG[k]["n"] = 4000
    SEEDS5, NEW_SEEDS = SEEDS5[:2], NEW_SEEDS[:2]


def write(name, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)


def e1_grid(d, h, cfg=CFG):
    grid = np.round(np.arange(0, 1 + 1e-9, h), 10)
    G = np.empty((len(grid), len(grid)))
    for i, x in enumerate(grid):
        for j, y in enumerate(grid):
            obs = dict(BASE); obs["U"] = x; obs["L"] = y
            G[i, j] = evaluate(cfg, d, obs)["sourcing"]["R"]
    return grid, G


def cross(G):
    return G[1:, 1:] - G[:-1, 1:] - G[1:, :-1] + G[:-1, :-1]


def ols_fit(X, y):
    X1 = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(X1, y, rcond=None)
    return beta


def predict(beta, X):
    return np.column_stack([np.ones(len(X)), X]) @ beta


def r2_rmse(pred, y):
    res = y - pred
    return 1 - (res ** 2).sum() / ((y - y.mean()) ** 2).sum(), float(np.sqrt((res ** 2).mean()))


def main():
    # ---------------- (a) 20 seeds, per-cell and corner
    seed_rows, cell_rows = [], []
    for seed in SEEDS5 + NEW_SEEDS:
        d = draw(CFG, np.random.default_rng(seed))
        grid, G = e1_grid(d, 0.1)
        c = cross(G)
        seed_rows.append({"seed": seed, "set": "original" if seed in SEEDS5 else "new",
                          "corner_interaction": G[-1, -1] - G[0, -1] - G[-1, 0] + G[0, 0]})
        for i in range(c.shape[0]):
            for j in range(c.shape[1]):
                cell_rows.append({"seed": seed, "cell": f"U={grid[i]:g} L={grid[j]:g}", "cross_diff": c[i, j]})
    write("robustness/corner_20_seeds.csv", seed_rows)
    write("robustness/cells_20_seeds.csv", cell_rows)
    # larger samples: 4 x options on the original seeds
    big = json.loads(json.dumps(CFG))
    for k in ("sourcing", "lane", "flow"):
        big[k]["n"] = 4 * CFG[k]["n"]
    big_rows = []
    for seed in SEEDS5:
        d = draw(big, np.random.default_rng(seed))
        grid, G = e1_grid(d, 0.1, big)
        big_rows.append({"seed": seed, "options_per_type": big["sourcing"]["n"],
                         "corner_interaction": G[-1, -1] - G[0, -1] - G[-1, 0] + G[0, 0],
                         "mean_abs_cross_diff": float(np.abs(cross(G)).mean())})
    write("robustness/corner_larger_samples.csv", big_rows)

    # ---------------- (b) grid resolution on the original seeds
    res_rows = []
    for seed in SEEDS5:
        d = draw(CFG, np.random.default_rng(seed))
        for h in (0.2, 0.1, 0.05):
            grid, G = e1_grid(d, h)
            c = cross(G)
            res_rows.append({"seed": seed, "h": h, "corner_interaction": G[-1, -1] - G[0, -1] - G[-1, 0] + G[0, 0],
                             "mean_abs_local_interaction": float(np.abs(c).mean() / h ** 2)})
    write("robustness/grid_resolution.csv", res_rows)

    # ---------------- (c) fixed-weight transfer
    D = [draw(CFG, np.random.default_rng(s)) for s in SEEDS5]
    doms = ["S", "U", "L", "F", "I"]
    n_prof = 100 if QUICK else 750
    P = np.random.default_rng(999).uniform(0, 1, (n_prof, len(doms)))
    tr, te = slice(0, n_prof // 2), slice(n_prof // 2, None)
    A = P.mean(1)

    def R_profiles(D_, **kw):
        R = np.zeros(n_prof)
        for t, row in enumerate(P):
            obs = dict(zip(doms, row)); obs["C"] = 0.0
            R[t] = np.mean([evaluate(CFG, d, obs, **kw)["all"]["R"] for d in D_])
        return R

    R0 = R_profiles(D)
    b_w = ols_fit(P[tr], R0[tr])           # fixed weights, fitted once at baseline
    b_eq = ols_fit(A[tr, None], R0[tr])    # equal-weight index, baseline mapping
    variants = [("baseline", None, D, {})]
    e6 = CFG["e6"]
    variants += [(f"q={v}", v, D, {"q": v}) for v in e6["q"]]
    variants += [(f"t_cn={v}", v, D, {"t_cn": v}) for v in e6["t_cn"]]
    for sc in e6["prior_sd_scale"]:
        Ds = D if sc == 1.0 else [draw(CFG, np.random.default_rng(s), sc) for s in SEEDS5]
        variants.append((f"prior_sd_scale={sc}", sc, Ds, {"scale": sc}))
    variants += [(f"form={v}", v, D, {"form": v}) for v in e6["observability_form"]]
    tf_rows = []
    for name, _, D_, kw in variants:
        Rv = R0 if name == "baseline" else R_profiles(D_, **kw)
        b_r = ols_fit(P[tr], Rv[tr])        # refitted under the variant
        for label, pred in (("equal-weight (baseline mapping)", predict(b_eq, A[te, None])),
                            ("fixed baseline weights", predict(b_w, P[te])),
                            ("refitted weights", predict(b_r, P[te]))):
            r2, rmse = r2_rmse(pred, Rv[te])
            tf_rows.append({"condition": name, "index": label, "out_of_sample_R2": r2, "rmse": rmse})
    write("robustness/index_weight_transfer.csv", tf_rows)
    print("robustness and transfer files written")


if __name__ == "__main__":
    main()
