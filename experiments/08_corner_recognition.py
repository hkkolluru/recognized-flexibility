"""Recognition probability versus recognized sourcing value at the four baseline origin-lane corners
(follow-up, 9 December 2026).

Same configuration, seeds, draws, confidence standard and baseline observabilities as 01_simulation_studies.py (E1)
and 04_interactions_and_channels.py: sourcing switches, integrated channels, S=0.8, F=0.5, I=0.9, C=0, q from config.json; only origin U
and lane L observability are set to 0 or 1. For each seed and corner, from the same 20,000 sourcing options and the
same judgments (recognized if P(v>0 | info) >= q or <= 1-q):
  P = share of sourcing options with a confident judgment in either direction (model.evaluate's rec_rate);
  R = value-weighted recognized share of full-information sourcing value (model.evaluate's R).
Writes results/interactions/corner_recognition_per_seed.csv; every other result file is read, never written.
The script prints no P value: the checks below concern only R (already published) and the validity of P.

Usage: uv run python experiments/08_corner_recognition.py [--seeds 101 ...] [--out DIR]   (defaults: config seeds, results/interactions/)
"""
import argparse, csv, json, math, os, sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from recognized_flexibility.model import draw, evaluate  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CFG = json.load(open(os.path.join(ROOT, "config", "parameters.json")))
RES = os.path.join(ROOT, "results")
os.makedirs(os.path.join(RES, "interactions"), exist_ok=True)
GRID = np.round(np.arange(0, 1 + 1e-9, CFG["grid_step"]), 10)
LO, HI = float(GRID[0]), float(GRID[-1])
assert (LO, HI) == (0.0, 1.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="*", default=CFG["seeds"])
    ap.add_argument("--out", default=os.path.join(RES, "interactions"))
    a = ap.parse_args()
    rows = []
    for seed in a.seeds:
        d = draw(CFG, np.random.default_rng(seed))
        for u in (LO, HI):
            for l in (LO, HI):
                obs = dict(CFG["baseline_observability"]); obs["U"] = u; obs["L"] = l
                g = evaluate(CFG, d, obs)["sourcing"]
                rows.append({"seed": seed, "U": u, "L": l, "P": g["rec_rate"], "R": g["R"],
                             "value_full": g["value_full"], "n_options": CFG["sourcing"]["n"]})

    # Checks (no P value is printed)
    M = {(r["seed"], r["U"], r["L"]): r for r in rows}
    corner = lambda s, k: (M[(s, HI, HI)][k] - M[(s, HI, LO)][k]) - (M[(s, LO, HI)][k] - M[(s, LO, LO)][k])
    stored_tele = {int(r["seed"]): float(r["corner_interaction"]) for r in csv.DictReader(open(os.path.join(RES, "interactions", "corner_interactions_per_seed.csv")))
                   if r["experiment"] == "E1 sourcing (U,L)"}
    stored_direct = {int(r["seed"]): float(r["value"]) for r in csv.DictReader(open(os.path.join(RES, "interactions", "correct_recognition.csv")))
                     if r["quantity"] == "R corner interaction (U x L)"}
    # 04_interactions_and_channels.py evaluates g11 - g01 - g10 + g00; with the same four corner values that order must match exactly.
    r2_order = lambda s: M[(s, HI, HI)]["R"] - M[(s, LO, HI)]["R"] - M[(s, HI, LO)]["R"] + M[(s, LO, LO)]["R"]
    assert all(r2_order(s) == stored_direct[s] for s in a.seeds), "corner R values differ from the stored corner interactions"
    dev_tele = max(abs(corner(s, "R") - stored_tele[s]) for s in a.seeds)
    dev_direct = max(abs(corner(s, "R") - stored_direct[s]) for s in a.seeds)
    assert dev_direct < 1e-15, dev_direct         # the plan's grouping (M11-M10)-(M01-M00): last-bit rounding only
    assert dev_tele < 1e-12, dev_tele             # sum of 100 stored cell cross-differences: telescoping rounding only
    grid_mean = {(float(r["U"]), float(r["L"])): float(r["R_mean"]) for r in csv.DictReader(open(os.path.join(RES, "simulation", "e1_e3_origin_lane_grids.csv")))
                 if r["panel"] == "E1 sourcing, no certificate"}
    if sorted(a.seeds) == sorted(CFG["seeds"]):
        for u in (LO, HI):
            for l in (LO, HI):
                m = sum(M[(s, u, l)]["R"] for s in a.seeds) / len(a.seeds)
                assert abs(m - grid_mean[(u, l)]) < 1e-12, (u, l)
    for r in rows:
        assert math.isfinite(r["P"]) and 0.0 <= r["P"] <= 1.0
        assert math.isfinite(r["R"]) and 0.0 <= r["R"] <= 1.0
    vf = {s: {M[(s, u, l)]["value_full"] for u in (LO, HI) for l in (LO, HI)} for s in a.seeds}
    assert all(len(v) == 1 for v in vf.values()), "full-information value differs across corners"

    with open(os.path.join(a.out, "corner_recognition_per_seed.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"corner_recognition_per_seed.csv written ({len(rows)} rows, seeds {a.seeds}); checks pass. "
          f"R corner interaction vs stored: max |dev| direct {dev_direct:.1e}, telescoped {dev_tele:.1e}")


if __name__ == "__main__":
    main()
