"""Duty-exposure sensitivity (Table 3): Table 2's single-channel scenarios for procurement at six duties on a
non-qualifying alternative source. Follow-up of 9 December 2026.

Usage: uv run python experiments/07_duty_exposure.py
Same configuration, seeds and draws as 04_interactions_and_channels.py; only the duty t_m varies. Writes
results/robustness/duty_exposure_per_seed.csv. Every other result file is read, never written.
Checks: at t_m = 0.25 (the baseline) every value equals the stored Table 2 value; at t_m = 0 origin information
adds nothing; full-information value does not depend on procurement's channel.
"""
import copy, csv, json, os, sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from recognized_flexibility.model import draw, evaluate  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
os.makedirs(os.path.join(RES, "robustness"), exist_ok=True)
CFG = json.load(open(os.path.join(ROOT, "config", "parameters.json")))
SEEDS = CFG["seeds"]
DUTIES = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25]
SCEN = {"S": set(), "S+U": {"U"}, "S+L": {"L"}, "S+F": {"F"}}
STORED = {"S": "partitioned (S)", "S+U": "origin (S+U)", "S+L": "lane (S+L)", "S+F": "facility (S+F)"}
OBS = {k: 0.7 for k in ("S", "U", "L", "F", "I")}
OBS["C"] = 0.0


def main():
    D = {s: draw(CFG, np.random.default_rng(s)) for s in SEEDS}   # one draw per seed, reused everywhere
    rows = []
    for t_m in DUTIES:
        cfg = copy.deepcopy(CFG)
        cfg["tariff"]["t_mx_nonqualifying"] = t_m
        for seed in SEEDS:
            for name, sig in SCEN.items():
                g = evaluate(cfg, D[seed], OBS, proc_signals=sig)["sourcing"]
                rows.append({"duty": t_m, "seed": seed, "scenario": name, "R": g["R"], "R_correct": g["R_correct"],
                             "regret_share": g["regret"] / g["value_full"], "value_full": g["value_full"]})
    R = {(r["duty"], r["seed"], r["scenario"]): r for r in rows}
    stored = {(int(r["seed"]), r["scenario"]): float(r["R_sourcing"])
              for r in csv.DictReader(open(os.path.join(RES, "channels", "partial_channels_per_seed.csv")))}
    assert all(R[(0.25, s, n)]["R"] == stored[(s, STORED[n])] for s in SEEDS for n in SCEN), "baseline differs from Table 1"
    assert all(abs(R[(0.0, s, "S+U")]["R"] - R[(0.0, s, "S")]["R"]) <= 1e-12 for s in SEEDS), "origin informative at t_m=0"
    assert all(R[(t, s, n)]["value_full"] == R[(t, s, "S")]["value_full"] for t in DUTIES for s in SEEDS for n in SCEN)
    with open(os.path.join(RES, "robustness", "duty_exposure_per_seed.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("results/robustness/duty_exposure_per_seed.csv written; endpoint checks pass")


if __name__ == "__main__":
    main()
