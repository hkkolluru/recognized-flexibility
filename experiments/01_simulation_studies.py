"""Run experiments E1-E6 and write results/.

Usage: uv run python experiments/01_simulation_studies.py [--quick]
Common random numbers: within a seed, every scenario uses the same state and noise draws.
"""
import csv, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
from recognized_flexibility.model import draw, evaluate  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
for _sub in ('simulation', 'per_seed', 'interactions', 'channels', 'robustness'):
    os.makedirs(os.path.join(ROOT, "results", _sub), exist_ok=True)
CFG = json.load(open(os.path.join(ROOT, "config", "parameters.json")))
QUICK = "--quick" in sys.argv
if QUICK:
    for k in ("sourcing", "lane", "flow"):
        CFG[k]["n"] = 4000
    CFG["seeds"] = CFG["seeds"][:2]
    CFG["e4_profiles"] = 300
OUT = os.path.join(ROOT, "results")
os.makedirs(OUT, exist_ok=True)
GRID = np.round(np.arange(0, 1 + 1e-9, CFG["grid_step"]), 10)
BASE = CFG["baseline_observability"]


def write(name, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)


def draws(scale=1.0):
    return [draw(CFG, np.random.default_rng(s), scale) for s in CFG["seeds"]]


def grid_R(D, kind, a, b, fixed, **kw):
    """R for option type `kind` on the grid of domains a x b, one array per seed."""
    out = []
    for d in D:
        g = np.empty((len(GRID), len(GRID)))
        for i, x in enumerate(GRID):
            for j, y in enumerate(GRID):
                obs = dict(fixed); obs[a] = x; obs[b] = y
                g[i, j] = evaluate(CFG, d, obs, **kw)[kind]["R"]
        out.append(g)
    return np.array(out)                       # seeds x len(GRID) x len(GRID)


def cross_diff(g):
    """Discrete cross-difference R(x+h, y+h) - R(x, y+h) - R(x+h, y) + R(x, y)."""
    return g[..., 1:, 1:] - g[..., :-1, 1:] - g[..., 1:, :-1] + g[..., :-1, :-1]


def grid_rows(g, a, b, label):
    cd = cross_diff(g)
    rows = []
    for i, x in enumerate(GRID):
        for j, y in enumerate(GRID):
            row = {"panel": label, a: x, b: y, "R_mean": g[:, i, j].mean(), "R_sd": g[:, i, j].std(ddof=1)}
            if i < len(GRID) - 1 and j < len(GRID) - 1:
                row["cross_diff_mean"] = cd[:, i, j].mean(); row["cross_diff_sd"] = cd[:, i, j].std(ddof=1)
            else:
                row["cross_diff_mean"] = ""; row["cross_diff_sd"] = ""
            rows.append(row)
    return rows


def summary(cd):
    """Mean cross-difference over the grid, its sd across seeds, and share of cells > 0."""
    per_seed = cd.reshape(cd.shape[0], -1)
    m = per_seed.mean(1)
    return {"mean_cross_diff": m.mean(), "sd_across_seeds": m.std(ddof=1),
            "share_cells_positive": float((cd.mean(0) > 0).mean())}


def ols_r2(X, y, Xt, yt):
    X1 = np.column_stack([np.ones(len(X)), X]); Xt1 = np.column_stack([np.ones(len(Xt)), Xt])
    beta, *_ = np.linalg.lstsq(X1, y, rcond=None)
    res = yt - Xt1 @ beta
    return 1 - (res ** 2).sum() / ((yt - yt.mean()) ** 2).sum()


def e4(D, n_profiles, **kw):
    rng = np.random.default_rng(999)
    doms = ["S", "U", "L", "F", "I"]
    P = rng.uniform(0, 1, (n_profiles, len(doms)))
    R = np.zeros(n_profiles); Reg = np.zeros(n_profiles)
    for t, row in enumerate(P):
        obs = dict(zip(doms, row)); obs["C"] = 0.0
        rr = [evaluate(CFG, d, obs, **kw)["all"] for d in D]
        R[t] = np.mean([x["R"] for x in rr]); Reg[t] = np.mean([x["regret_share"] for x in rr])
    A = P.mean(1)
    half = n_profiles // 2
    tr, te = slice(0, half), slice(half, None)
    sep = np.column_stack([P, P ** 2, P ** 3])
    pairs = np.column_stack([P[:, i] * P[:, j] for i in range(5) for j in range(i + 1, 5)])
    fits = {
        "equal_weight_index": ols_r2(A[tr, None], R[tr], A[te, None], R[te]),
        "weighted_additive": ols_r2(P[tr], R[tr], P[te], R[te]),
        "separable_cubic": ols_r2(sep[tr], R[tr], sep[te], R[te]),
        "separable_plus_pairs": ols_r2(np.column_stack([sep, pairs])[tr], R[tr],
                                        np.column_stack([sep, pairs])[te], R[te]),
    }
    lo, hi = CFG["e4_band"]
    band = (A >= lo) & (A <= hi)
    spread = {"band_profiles": int(band.sum()),
              "R_min": R[band].min(), "R_max": R[band].max(),
              "R_p10": np.percentile(R[band], 10), "R_p90": np.percentile(R[band], 90),
              "regret_p10": np.percentile(Reg[band], 10), "regret_p90": np.percentile(Reg[band], 90)}
    return P, A, R, Reg, fits, spread


def e5(D, levels, perseed=None, **kw):
    rows = []
    for lev in levels:
        obs = {k: lev for k in ("S", "U", "L", "F", "I")}; obs["C"] = 0.0
        for ch in ("integrated", "partitioned"):
            rr = [evaluate(CFG, d, obs, channels=ch, **kw) for d in D]
            if perseed is not None:  # one row per seed (added 9 Dec 2026 for the statistics run)
                for seed, x in zip(CFG["seeds"], rr):
                    prow = {"observability": lev, "channels": ch, "seed": seed}
                    for k in ("sourcing", "lane", "flow"):
                        prow["R_" + k] = x[k]["R"]
                    prow["R_all"] = x["all"]["R"]
                    prow["regret_share"] = x["all"]["regret_share"]
                    prow["flow_share_of_exercised"] = x["all"]["flow_share_of_exercised"]
                    perseed.append(prow)
            row = {"observability": lev, "channels": ch}
            for k in ("sourcing", "lane", "flow"):
                row["R_" + k] = np.mean([x[k]["R"] for x in rr])
            row["R_all"] = np.mean([x["all"]["R"] for x in rr])
            row["regret_share"] = np.mean([x["all"]["regret_share"] for x in rr])
            row["flow_share_of_exercised"] = np.mean([x["all"]["flow_share_of_exercised"] for x in rr])
            rows.append(row)
    return rows


def main():
    t0 = time.time()
    D = draws()
    fixed = dict(BASE)
    meta = {"seeds": CFG["seeds"], "n_per_type": CFG["sourcing"]["n"], "quick": QUICK}

    # E1: sourcing options over (U, L)
    g1 = grid_R(D, "sourcing", "U", "L", fixed)
    rows = grid_rows(g1, "U", "L", "E1 sourcing, no certificate")
    # E2: lane options over (L, F); flow options depend on one channel by construction
    g2 = grid_R(D, "lane", "L", "F", fixed)
    rows2 = grid_rows(g2, "L", "F", "E2 lane")
    # E3: certificate as a second signal on U
    fixed_c = dict(fixed); fixed_c["C"] = 0.8
    g3 = grid_R(D, "sourcing", "U", "L", fixed_c)
    rows3 = grid_rows(g3, "U", "L", "E3 sourcing, certificate 0.8")
    g3b = grid_R(D, "sourcing", "U", "C", fixed)
    rows3b = grid_rows(g3b, "U", "C", "E3 sourcing, own mapping x certificate")
    write("simulation/e1_e3_origin_lane_grids.csv", rows + rows3)
    write("simulation/e2_lane_facility_grid.csv", rows2)
    write("simulation/e3_mapping_certificate_grid.csv", rows3b)
    s = [dict(experiment="E1 sourcing (U,L)", **summary(cross_diff(g1))),
         dict(experiment="E2 lane (L,F)", **summary(cross_diff(g2))),
         dict(experiment="E3 sourcing (U,L) with certificate 0.8", **summary(cross_diff(g3))),
         dict(experiment="E3 sourcing (own mapping U, certificate C)", **summary(cross_diff(g3b)))]
    write("simulation/cross_difference_summary.csv", s)
    # Per-seed outputs (added 9 Dec 2026 for the statistics run); new files only, no new random draws.
    ps_rows, cell_rows = [], []
    for label, g, a, b in (("E1 sourcing (U,L)", g1, "U", "L"), ("E2 lane (L,F)", g2, "L", "F"),
                           ("E3 sourcing (U,L) with certificate 0.8", g3, "U", "L"),
                           ("E3 sourcing (own mapping U, certificate C)", g3b, "U", "C")):
        c = cross_diff(g)
        for si, seed in enumerate(CFG["seeds"]):
            ps_rows.append({"experiment": label, "seed": seed, "mean_cross_diff": c[si].mean(),
                            "share_cells_positive": float((c[si] > 0).mean())})
            for i in range(c.shape[1]):
                for j in range(c.shape[2]):
                    cell_rows.append({"experiment": label, "seed": seed, "axis_a": a, "a": GRID[i],
                                      "axis_b": b, "b": GRID[j], "cross_diff": c[si, i, j]})
    write("per_seed/cross_differences.csv", ps_rows)
    write("per_seed/grid_cells.csv", cell_rows)

    # E4
    P, A, R, Reg, fits, spread = e4(D, CFG["e4_profiles"])
    write("simulation/e4_index_profiles.csv", [dict(zip(["S", "U", "L", "F", "I"], p), additive_index=a, R=r, regret_share=g)
                              for p, a, r, g in zip(P, A, R, Reg)])
    write("simulation/e4_index_fit.csv", [dict(model=k, out_of_sample_R2=v) for k, v in fits.items()])
    write("simulation/e4_equal_score_band.csv", [spread])

    # E5
    e5_ps = []
    write("simulation/e5_channels_by_observability.csv", e5(D, CFG["e5_levels"], perseed=e5_ps))
    write("per_seed/channels_by_observability.csv", e5_ps)

    # E6 sensitivity: cross-difference (E1), interaction gain (E4), channel regret gap (E5 at 0.7)
    sens = []
    def sens_row(label, value, D_, **kw):
        g = grid_R(D_, "sourcing", "U", "L", fixed, **kw)
        sm = summary(cross_diff(g))
        _, _, _, _, ft, _ = e4(D_, max(200, CFG["e4_profiles"] // 4), **kw)
        ch = e5(D_, [0.7], **kw)
        sens.append({"parameter": label, "value": value, **sm,
                     "R2_gain_pairs_over_separable": ft["separable_plus_pairs"] - ft["separable_cubic"],
                     "R2_weighted_additive": ft["weighted_additive"],
                     "regret_gap_partitioned_minus_integrated": ch[1]["regret_share"] - ch[0]["regret_share"]})
    e6 = CFG["e6"]
    for qv in e6["q"]:
        sens_row("q", qv, D, q=qv)
    for t in e6["t_cn"]:
        sens_row("t_cn", t, D, t_cn=t)
    for sc in e6["prior_sd_scale"]:
        sens_row("prior_sd_scale", sc, draws(sc) if sc != 1.0 else D, scale=sc)
    for fm in e6["observability_form"]:
        sens_row("observability_form", fm, D, form=fm)
    write("simulation/e6_sensitivity.csv", sens)

    # E7: where complementarity appears. Mean cross-difference of sourcing R over (U, L)
    # for each tariff level (how close options are to break-even) and confidence standard q.
    e7, e7_ps = [], []
    for t in CFG["e7"]["t_cn"]:
        for qv in CFG["e7"]["q"]:
            g = grid_R(D[:CFG["e7"]["seeds"]], "sourcing", "U", "L", fixed, q=qv, t_cn=t)
            sm = summary(cross_diff(g))
            e7.append({"t_cn": t, "q": qv, **sm})
            c7 = cross_diff(g)
            for si, seed in enumerate(CFG["seeds"][:CFG["e7"]["seeds"]]):
                e7_ps.append({"t_cn": t, "q": qv, "seed": seed, "mean_cross_diff": c7[si].mean(),
                              "share_cells_positive": float((c7[si] > 0).mean())})
    write("simulation/e7_condition_map.csv", e7)
    write("per_seed/condition_map.csv", e7_ps)

    meta["seconds"] = round(time.time() - t0, 1)
    json.dump(meta, open(os.path.join(OUT, "simulation/run_metadata.json"), "w"), indent=2)
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
