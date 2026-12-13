"""Follow-up analyses of 8 December 2026: prior-only recognition, regret interaction and scale.

Writes results/interactions/regret_and_scale_summary.csv. Usage: uv run python experiments/03_regret_and_scale.py
Uses the same configuration, seeds and draws as experiments.py; changes no existing result file.

E8a  Prior-only recognition: recognized flexibility of sourcing switches when every domain's
     observability is 0 (recognition on prior beliefs alone), against the baseline.
E8b  Decision value on the E1 grid: cross-difference of regret (as a share of full-information
     value) over origin (U) x lane (L) observability for sourcing switches. Regret falls as
     observation improves, so complementarity in decision value means a NEGATIVE cross-difference.
E8c  Scale for the E1 cross-differences: mean absolute first difference of R along each axis of
     the same grid, so that a cross-difference can be read against the size of a single step.
"""
import csv, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from recognized_flexibility.model import draw, evaluate  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for _sub in ('simulation', 'per_seed', 'interactions', 'channels', 'robustness'):
    os.makedirs(os.path.join(ROOT, "results", _sub), exist_ok=True)
CFG = json.load(open(os.path.join(ROOT, "config", "parameters.json")))
GRID = np.round(np.arange(0, 1 + 1e-9, CFG["grid_step"]), 10)
BASE = CFG["baseline_observability"]


def main():
    D = [draw(CFG, np.random.default_rng(s)) for s in CFG["seeds"]]
    rows = []

    # E8a
    zero = {k: 0.0 for k in ("S", "U", "L", "F", "I", "C")}
    r0 = [evaluate(CFG, d, zero)["sourcing"]["R"] for d in D]
    rb = [evaluate(CFG, d, dict(BASE))["sourcing"]["R"] for d in D]
    rows.append({"check": "E8a_R_sourcing_all_obs_zero", "mean": np.mean(r0), "sd_seeds": np.std(r0, ddof=1)})
    rows.append({"check": "E8a_R_sourcing_baseline", "mean": np.mean(rb), "sd_seeds": np.std(rb, ddof=1)})

    # E8b and E8c on the E1 grid (U x L, others at baseline)
    R = np.empty((len(D), len(GRID), len(GRID)))
    G = np.empty_like(R)
    for s, d in enumerate(D):
        for i, x in enumerate(GRID):
            for j, y in enumerate(GRID):
                obs = dict(BASE); obs["U"] = x; obs["L"] = y
                res = evaluate(CFG, d, obs)["sourcing"]
                R[s, i, j] = res["R"]
                G[s, i, j] = res["regret"] / res["value_full"]
    cd = lambda g: g[:, 1:, 1:] - g[:, :-1, 1:] - g[:, 1:, :-1] + g[:, :-1, :-1]
    cg = cd(G).reshape(len(D), -1).mean(1)
    rows.append({"check": "E8b_regret_cross_diff_UL", "mean": cg.mean(), "sd_seeds": cg.std(ddof=1)})
    rows.append({"check": "E8b_regret_share_cells_negative", "mean": float((cd(G).mean(0) < 0).mean()), "sd_seeds": ""})
    fu = np.abs(R[:, 1:, :] - R[:, :-1, :]).reshape(len(D), -1).mean(1)
    fl = np.abs(R[:, :, 1:] - R[:, :, :-1]).reshape(len(D), -1).mean(1)
    rows.append({"check": "E8c_mean_abs_step_R_along_U", "mean": fu.mean(), "sd_seeds": fu.std(ddof=1)})
    rows.append({"check": "E8c_mean_abs_step_R_along_L", "mean": fl.mean(), "sd_seeds": fl.std(ddof=1)})
    cr = cd(R).reshape(len(D), -1).mean(1)
    rows.append({"check": "E8c_R_cross_diff_UL_recomputed", "mean": cr.mean(), "sd_seeds": cr.std(ddof=1)})

    # Per-seed values (added 9 Dec 2026 for the statistics run); new file only.
    with open(os.path.join(ROOT, "results", "per_seed", "regret_and_scale.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["seed", "R_sourcing_all_obs_zero", "R_sourcing_baseline", "regret_cross_diff_UL", "R_cross_diff_UL"])
        for si, seed in enumerate(CFG["seeds"]):
            w.writerow([seed, r0[si], rb[si], cg[si], cr[si]])
    with open(os.path.join(ROOT, "results", "interactions", "regret_and_scale_summary.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["check", "mean", "sd_seeds"])
        w.writeheader(); w.writerows(rows)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
