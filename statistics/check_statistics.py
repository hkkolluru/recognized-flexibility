"""Recompute every estimate, interval and p-value of the locked statistics run from analysis_plan.yaml and the data.

Usage: uv run python statistics/check_statistics.py

The analysis plan (analysis_plan.yaml) was locked by the author before the run, and results.json is the stored
output of that run. This script does not use the tool that ran the plan: it reads each claim's data file and
settings from analysis_plan.yaml and recomputes, with scipy,
  - analysis: summary  -> mean over seeds and a t-interval (level from the plan, default 0.95);
  - analysis: test     -> paired t-test over shared seeds (first system minus second), its t-interval, and
                          Holm-adjusted p-values within the claim for claim type "batch".
It then compares every test in results.json, by label, to a relative tolerance of 1e-9, and prints PASS or FAIL.
"""
import csv
import json
import math
import os
import sys
from collections import defaultdict

import yaml
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 1e-9


def close(a, b):
    if a is None or b is None:
        return a is None and b is None
    return math.isclose(a, b, rel_tol=TOL, abs_tol=1e-12)


def load(claim, plan):
    path = os.path.join(HERE, plan["data"][claim["data"]])
    by = defaultdict(lambda: defaultdict(dict))  # group -> system -> seed -> value
    for r in csv.DictReader(open(path)):
        g = r[claim["groups"]] if "groups" in claim else None
        by[g][r[claim["system_col"]]][r[claim["seed_col"]]] = float(r[claim["measure"]])
    return by


def summary(values, level):
    n = len(values)
    m = sum(values) / n
    sd = math.sqrt(sum((v - m) ** 2 for v in values) / (n - 1))
    h = stats.t.ppf(0.5 + level / 2, n - 1) * sd / math.sqrt(n)
    return m, (m - h, m + h)


def paired(a, b, level):
    seeds = sorted(set(a) & set(b))
    d = [a[s] - b[s] for s in seeds]
    m, ci = summary(d, level)
    p = stats.ttest_rel([a[s] for s in seeds], [b[s] for s in seeds]).pvalue
    return m, ci, float(p)


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = running
    return adj


def recompute(claim, plan):
    level = claim.get("interval_level", 0.95)
    data = load(claim, plan)
    out = {}
    for g, systems in data.items():
        suffix = f" on {g}" if g is not None else ""
        if claim["analysis"] == "summary":
            for s in claim["systems"]:
                m, ci = summary(list(systems[s].values()), level)
                out[f"{s}{suffix}"] = {"estimate": m, "ci": ci, "p_raw": None}
        else:
            sy = claim["systems"]
            pairs = [(sy[0], s) for s in sy[1:]] if len(sy) > 2 else [(sy[0], sy[1])]
            for first, second in pairs:
                m, ci, p = paired(systems[first], systems[second], level)
                out[f"{first} vs {second}{suffix}"] = {"estimate": m, "ci": ci, "p_raw": p}
    if claim["analysis"] == "test":
        labels = list(out)
        raw = [out[k]["p_raw"] for k in labels]
        adj = holm(raw) if claim["type"] == "batch" and claim.get("correction", "holm") == "holm" else raw
        for k, a in zip(labels, adj):
            out[k]["p_adj"] = a
    return out


def main():
    plan = yaml.safe_load(open(os.path.join(HERE, "analysis_plan.yaml")))
    stored = {c["id"]: {t["label"]: t for t in c["tests"]} for c in json.load(open(os.path.join(HERE, "results.json")))["claims"]}
    n_tests, failures = 0, []
    for claim in plan["claims"]:
        mine = recompute(claim, plan)
        theirs = stored[claim["id"]]
        if set(mine) != set(theirs):
            failures.append(f"{claim['id']}: labels differ")
            continue
        for label, t in theirs.items():
            n_tests += 1
            r = mine[label]
            ok = close(r["estimate"], t["estimate"]) and all(close(x, y) for x, y in zip(r["ci"], t["ci"]))
            if claim["analysis"] == "test":
                ok = ok and close(r["p_raw"], t["p_raw"]) and close(r["p_adj"], t["p_adj"])
            if not ok:
                failures.append(f"{claim['id']} / {label}")
    print(f"{len(plan['claims'])} claims, {n_tests} estimates checked against results.json")
    for f in failures:
        print("  mismatch:", f)
    print("PASS" if not failures else "FAIL")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
