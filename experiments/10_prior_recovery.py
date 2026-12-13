"""Repeat the procurement channel comparison with narrower and wider priors."""
import csv
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from recognized_flexibility.model import draw, evaluate


def main():
    config = json.loads((ROOT / "config/parameters.json").read_text())
    observations = dict.fromkeys(("S", "U", "L", "F", "I"), 0.7)
    observations["C"] = 0.0
    rows = []
    for scale in config["e6"]["prior_sd_scale"]:
        for seed in config["seeds"]:
            states = draw(config, np.random.default_rng(seed), scale)
            values = []
            for signals in (set(), {"U"}, {"U", "L", "F"}):
                sourcing = evaluate(config, states, observations, scale=scale,
                                    proc_signals=signals)["sourcing"]
                values.append(sourcing["R"])
            partitioned, origin, full = values
            recovery = (origin - partitioned) / (full - partitioned)
            rows.append((scale, seed, partitioned, origin, full, recovery))
    with (ROOT / "results/robustness/prior_recovery.csv").open("w", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(("scale", "seed", "partitioned", "origin", "full", "recovery"))
        writer.writerows(rows)


if __name__ == "__main__":
    main()
