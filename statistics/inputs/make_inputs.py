"""Build the long-format input tables that statistics/analysis_plan.yaml reads (labels and pivots only, no statistics).

Usage: uv run python statistics/inputs/make_inputs.py
"""
import csv, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results")
H = os.path.dirname(os.path.abspath(__file__))
rows = lambda n: list(csv.DictReader(open(os.path.join(R, n))))
def write(name, fields, out):
    with open(os.path.join(H, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(out)
# F7d: corner interaction, pooled 20 seeds and by seed set (a seed appears under "all 20 seeds" and under its set)
out = []
for r in rows("robustness/corner_20_seeds.csv"):
    out.append({"seeds": "all 20 seeds", "seed": r["seed"], "corner_interaction": r["corner_interaction"]})
    out.append({"seeds": f"{r['set']} seeds", "seed": r["seed"], "corner_interaction": r["corner_interaction"]})
write("corner_20_seeds_long.csv", ["seeds", "seed", "corner_interaction"], out)
# F7d: corner interaction at 20,000 vs 80,000 options per type, same 5 seeds
out = [{"sample": "20,000 options", "seed": r["seed"], "corner_interaction": r["corner_interaction"]}
       for r in rows("interactions/corner_interactions_per_seed.csv") if r["experiment"] == "E1 sourcing (U,L)"]
out += [{"sample": "80,000 options", "seed": r["seed"], "corner_interaction": r["corner_interaction"]}
        for r in rows("robustness/corner_larger_samples.csv")]
write("corner_by_sample_size_long.csv", ["sample", "seed", "corner_interaction"], out)
# F7c: local interaction by grid step
write("local_interaction_by_step_long.csv", ["step", "seed", "mean_abs_local_interaction"],
      [{"step": f"h={float(r['h']):g}", "seed": r["seed"], "mean_abs_local_interaction": r["mean_abs_local_interaction"]}
       for r in rows("robustness/grid_resolution.csv")])
# d1: gain over procurement's own information, 100 (R_channel - R_S), per duty and seed, from unrounded values
du = rows("robustness/duty_exposure_per_seed.csv")
base = {(r["duty"], r["seed"]): float(r["R"]) for r in du if r["scenario"] == "S"}
label = {"S+U": "origin (S+U)", "S+L": "lane (S+L)", "S+F": "facility (S+F)"}
write("duty_exposure_long.csv", ["duty", "seed", "channel", "gain_pp"],
      [{"duty": f"{round(float(r['duty']) * 100):d}%", "seed": r["seed"], "channel": label[r["scenario"]],
        "gain_pp": 100 * (float(r["R"]) - base[(r["duty"], r["seed"])])} for r in du if r["scenario"] in label])
# d2: corner interactions of P (share of sourcing options judged confidently) and R, and their within-seed difference
cr = rows("interactions/corner_recognition_per_seed.csv")
M = {(r["seed"], float(r["U"]), float(r["L"])): r for r in cr}
dd = lambda s, k: (float(M[(s, 1.0, 1.0)][k]) - float(M[(s, 1.0, 0.0)][k])) - (float(M[(s, 0.0, 1.0)][k]) - float(M[(s, 0.0, 0.0)][k]))
out = []
for s in sorted({r["seed"] for r in cr}, key=int):
    dp, dr = dd(s, "P"), dd(s, "R")
    out += [{"quantity": "Delta P (share of sourcing options)", "seed": s, "value": dp},
            {"quantity": "Delta R (share of full-information sourcing value)", "seed": s, "value": dr},
            {"quantity": "Delta R minus Delta P", "seed": s, "value": dr - dp}]
write("corner_recognition_long.csv", ["quantity", "seed", "value"], out)
print("written: corner_20_seeds_long.csv, corner_by_sample_size_long.csv, local_interaction_by_step_long.csv, "
      "duty_exposure_long.csv, corner_recognition_long.csv")
