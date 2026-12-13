"""Interaction measures, correctly recognized value and partial channels (9 December 2026). Writes its own files in
results/ only.

Usage: uv run python experiments/04_interactions_and_channels.py
Same configuration, seeds and draws as experiments.py. Existing result files are read, never written.

(a) Interaction measures for the U x L style grids. The grid mean of the cell cross-differences telescopes:
    sum over cells of Delta = R(1,1) - R(0,1) - R(1,0) + R(0,0), the corner interaction (the increasing-
    differences comparison between the grid's extremes). Reported per seed: the corner interaction and the
    mean absolute cell cross-difference (which includes Monte Carlo noise). Sign stability per cell, rule fixed
    in advance: "positive" if the cell's cross-difference is > 0 in every seed, "negative" if < 0 in every seed,
    otherwise "mixed" (an exact zero in any seed counts as mixed).
(b) Correctly recognized value R_correct = value-weighted share of profitable options judged profitable with
    confidence q (recognized and exercised). For sourcing switches at baseline observability, and the corner
    interaction of R_correct over origin x lanes (U x L), per seed.
(c) Partial channels to procurement at observability 0.7 in every domain (as Table 2): procurement receives S
    plus a subset of {U, L, F}. Only procurement's information changes; outputs are for sourcing switches only.
    Recovery = (R - R_partitioned) / (R_integrated - R_partitioned), per seed, for R and R_correct.
"""
import csv, json, os, sys
from collections import defaultdict
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from recognized_flexibility.model import draw, evaluate  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for _sub in ('simulation', 'per_seed', 'interactions', 'channels', 'robustness'):
    os.makedirs(os.path.join(ROOT, "results", _sub), exist_ok=True)
RES = os.path.join(ROOT, "results")
CFG = json.load(open(os.path.join(ROOT, "config", "parameters.json")))
GRID = np.round(np.arange(0, 1 + 1e-9, CFG["grid_step"]), 10)
BASE = CFG["baseline_observability"]
SEEDS = CFG["seeds"]


def write(name, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)


def main():
    # ---------------- (a) from the saved per-seed cells (no new draws)
    cells = defaultdict(lambda: defaultdict(dict))          # experiment -> cell -> seed -> Delta
    for r in csv.DictReader(open(os.path.join(RES, "per_seed/grid_cells.csv"))):
        cells[r["experiment"]][(r["a"], r["b"])][int(r["seed"])] = float(r["cross_diff"])
    per_seed, cell_rows = [], []
    for exp, cd in cells.items():
        for seed in SEEDS:
            vals = np.array([cd[c][seed] for c in cd])
            per_seed.append({"experiment": exp, "seed": seed, "corner_interaction": vals.sum(),
                             "mean_abs_cross_diff": np.abs(vals).mean()})
        for c, by_seed in cd.items():
            v = np.array([by_seed[s] for s in SEEDS])
            sign = "positive" if (v > 0).all() else "negative" if (v < 0).all() else "mixed"
            cell_rows.append({"experiment": exp, "a": c[0], "b": c[1], "stable_sign": sign})
    write("interactions/corner_interactions_per_seed.csv", per_seed)
    write("interactions/cell_sign_stability.csv", cell_rows)
    # E7 and E8: corner interaction = 100 x grid mean (10 x 10 cells)
    write("interactions/condition_map_corners_per_seed.csv",
          [{"cell": f"t={float(r['t_cn']):g} q={float(r['q']):g}", "seed": r["seed"],
            "corner_interaction": 100 * float(r["mean_cross_diff"])}
           for r in csv.DictReader(open(os.path.join(RES, "per_seed/condition_map.csv")))])
    e8 = []
    for r in csv.DictReader(open(os.path.join(RES, "per_seed/regret_and_scale.csv"))):
        e8.append({"quantity": "regret corner interaction", "seed": r["seed"], "value": 100 * float(r["regret_cross_diff_UL"])})
        e8.append({"quantity": "R corner interaction", "seed": r["seed"], "value": 100 * float(r["R_cross_diff_UL"])})
    write("interactions/regret_corner_per_seed.csv", e8)

    # ---------------- (b) and (c) (new evaluations, same draws)
    D = [draw(CFG, np.random.default_rng(s)) for s in SEEDS]
    f3 = []
    for seed, d in zip(SEEDS, D):
        base = evaluate(CFG, d, dict(BASE))["sourcing"]
        G = {"R": np.empty((len(GRID), len(GRID))), "R_correct": np.empty((len(GRID), len(GRID)))}
        for i, x in enumerate(GRID):
            for j, y in enumerate(GRID):
                obs = dict(BASE); obs["U"] = x; obs["L"] = y
                res = evaluate(CFG, d, obs)["sourcing"]
                G["R"][i, j], G["R_correct"][i, j] = res["R"], res["R_correct"]
        corner = {k: g[-1, -1] - g[0, -1] - g[-1, 0] + g[0, 0] for k, g in G.items()}
        f3 += [{"quantity": "R baseline", "seed": seed, "value": base["R"]},
               {"quantity": "R_correct baseline", "seed": seed, "value": base["R_correct"]},
               {"quantity": "R minus R_correct baseline", "seed": seed, "value": base["R"] - base["R_correct"]},
               {"quantity": "R corner interaction (U x L)", "seed": seed, "value": corner["R"]},
               {"quantity": "R_correct corner interaction (U x L)", "seed": seed, "value": corner["R_correct"]}]
    write("interactions/correct_recognition.csv", f3)

    scenarios = {"partitioned (S)": set(), "origin (S+U)": {"U"}, "lane (S+L)": {"L"}, "facility (S+F)": {"F"},
                 "origin and lane (S+U+L)": {"U", "L"}, "integrated (S+U+L+F)": {"U", "L", "F"}}
    obs = {k: 0.7 for k in ("S", "U", "L", "F", "I")}; obs["C"] = 0.0
    f2 = []
    for seed, d in zip(SEEDS, D):
        got = {name: evaluate(CFG, d, obs, proc_signals=sig)["sourcing"] for name, sig in scenarios.items()}
        lo, hi = got["partitioned (S)"], got["integrated (S+U+L+F)"]
        for name, g in got.items():
            f2.append({"scenario": name, "seed": seed, "R_sourcing": g["R"], "R_correct_sourcing": g["R_correct"],
                       "regret_share_sourcing": g["regret"] / g["value_full"],
                       "recovery_R": (g["R"] - lo["R"]) / (hi["R"] - lo["R"]),
                       "recovery_R_correct": (g["R_correct"] - lo["R_correct"]) / (hi["R_correct"] - lo["R_correct"])})
    write("channels/partial_channels_per_seed.csv", f2)
    print("interaction and channel files written")


if __name__ == "__main__":
    main()
