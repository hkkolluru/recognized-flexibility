"""Write numbers.tex: every result the paper quotes, read from ../results.

Usage: python3 -I make_numbers.py   (standard library only)
Rerun after experiments.py or check_formal.py; never edit numbers.tex by hand.
"""
import csv, json, os, re, sys
from collections import defaultdict
from statistics import mean

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
CFG = json.load(open(os.path.join(HERE, "..", "config", "parameters.json")))


def rows(name):
    return list(csv.DictReader(open(os.path.join(RES, name))))


def f(x, nd=2):
    return f"{float(x):.{nd}f}"


def signed(x, nd=4):
    v = float(x)
    s = f"{abs(v):.{nd}f}"
    return ("+" if v > 0 else "-" if v < 0 else "") + s


def pct(x):
    return f"{round(float(x) * 100):d}\\%"


M = {}
meta = json.load(open(os.path.join(RES, "simulation/run_metadata.json")))
M["nSeeds"] = str(len(meta["seeds"]))
M["nOptions"] = f"{meta['n_per_type']:,}".replace(",", "{,}")
M["runSeconds"] = f"{round(meta['seconds']):d}"
M["qBase"] = f(CFG["q"])
M["tBase"] = f(CFG["tariff"]["t_cn"])
M["tMx"] = f(CFG["tariff"]["t_mx_nonqualifying"])
M["rvc"] = f(CFG["tariff"]["rvc_threshold"])
M["gridStep"] = f(CFG["grid_step"], 1)
M["nProfiles"] = f"{CFG['e4_profiles']:,}".replace(",", "{,}")
_np = len(rows("simulation/e4_index_profiles.csv"))  # Figure 1(b, c): fitted on the first half, plotted for the other half
_half = _np // 2
assert _np == CFG["e4_profiles"] and _np - _half == _half, _np
M["nHeldOut"] = f"{_np - _half:,}".replace(",", "{,}")
b = CFG["baseline_observability"]
for k, n in (("S", "S"), ("U", "U"), ("L", "L"), ("F", "F"), ("I", "I")):
    M["obsBase" + n] = f(b[k], 1)

cd = {r["experiment"]: r for r in rows("simulation/cross_difference_summary.csv")}
M["eOneCD"] = signed(cd["E1 sourcing (U,L)"]["mean_cross_diff"])
M["eOneSD"] = f(cd["E1 sourcing (U,L)"]["sd_across_seeds"], 4)
M["eOnePos"] = pct(cd["E1 sourcing (U,L)"]["share_cells_positive"])
M["eTwoCD"] = signed(cd["E2 lane (L,F)"]["mean_cross_diff"])
M["eTwoPos"] = pct(cd["E2 lane (L,F)"]["share_cells_positive"])
M["eThreeCertCD"] = signed(cd["E3 sourcing (U,L) with certificate 0.8"]["mean_cross_diff"])
M["eThreeSubCD"] = signed(cd["E3 sourcing (own mapping U, certificate C)"]["mean_cross_diff"])
M["eThreeSubPos"] = pct(cd["E3 sourcing (own mapping U, certificate C)"]["share_cells_positive"])

band = rows("simulation/e4_equal_score_band.csv")[0]
M["eFourBandN"] = str(int(float(band["band_profiles"])))
M["eFourRten"], M["eFourRninety"] = f(band["R_p10"]), f(band["R_p90"])
M["eFourRegTen"], M["eFourRegNinety"] = f(band["regret_p10"]), f(band["regret_p90"])
fit = {r["model"]: float(r["out_of_sample_R2"]) for r in rows("simulation/e4_index_fit.csv")}
M["eFourEqRsq"] = f(fit["equal_weight_index"])
M["eFourWRsq"] = f(fit["weighted_additive"], 3)
M["eFourPairGain"] = f(fit["separable_plus_pairs"] - fit["separable_cubic"], 4)

e5 = {(f(r["observability"], 1), r["channels"]): r for r in rows("simulation/e5_channels_by_observability.csv")}
for lev, tag in (("0.5", "Five"), ("0.7", "Seven"), ("0.9", "Nine")):
    for ch, c in (("integrated", "Int"), ("partitioned", "Part")):
        r = e5[(lev, ch)]
        M[f"eFive{tag}{c}Src"] = f(r["R_sourcing"])
        M[f"eFive{tag}{c}Lane"] = f(r["R_lane"])
        M[f"eFive{tag}{c}Flow"] = f(r["R_flow"])
        M[f"eFive{tag}{c}Reg"] = f(r["regret_share"])
        M[f"eFive{tag}{c}FlowShare"] = f(r["flow_share_of_exercised"])

e6 = rows("simulation/e6_sensitivity.csv")
def e6row(p, v):
    return next(r for r in e6 if r["parameter"] == p and r["value"] == v)
M["eSixLowTCD"] = signed(e6row("t_cn", "0.2")["mean_cross_diff"])
M["eSixLowTPos"] = pct(e6row("t_cn", "0.2")["share_cells_positive"])
M["eSixMinWRsq"] = f(min(float(r["R2_weighted_additive"]) for r in e6))
M["eSixMaxPairGain"] = f(max(float(r["R2_gain_pairs_over_separable"]) for r in e6), 4)
gaps = [float(r["regret_gap_partitioned_minus_integrated"]) for r in e6 if r["parameter"] != "t_cn"]
M["eSixMinRegGap"], M["eSixMaxRegGap"] = f(min(gaps)), f(max(gaps))
M["eSixHighTRegGap"] = f(e6row("t_cn", "1.26")["regret_gap_partitioned_minus_integrated"], 3)
M["eSixLowQCD"] = signed(e6row("q", "0.6")["mean_cross_diff"])

e7 = rows("simulation/e7_condition_map.csv")
low = [r for r in e7 if float(r["t_cn"]) <= 0.4]
M["eSevenLowMinPos"] = pct(min(float(r["share_cells_positive"]) for r in low))
M["eSevenLowMaxPos"] = pct(max(float(r["share_cells_positive"]) for r in low))
M["eSevenLowAllPositive"] = "yes" if all(float(r["mean_cross_diff"]) > 0 for r in low) else "NO"
mid = [r for r in e7 if 0.5 <= float(r["t_cn"]) <= 0.6 and float(r["q"]) >= 0.8]
M["eSevenMidMinPos"] = pct(min(float(r["share_cells_positive"]) for r in mid))
M["eSevenMidAllNegative"] = "yes" if all(float(r["mean_cross_diff"]) < 0 for r in mid) else "NO"
M["eSevenSeeds"] = str(CFG["e7"]["seeds"])
high = [r for r in e7 if float(r["t_cn"]) >= 1.0]
mx = max(abs(float(r["mean_cross_diff"])) for r in high)
assert mx < 1e-6, mx
M["eSevenHighBound"] = "10^{-6}"
e8 = {float(r["q"]): float(r["mean_cross_diff"]) for r in e7 if float(r["t_cn"]) == 0.8}
assert all(v > 0 for q_, v in e8.items() if q_ <= 0.85) and all(v < 0 for q_, v in e8.items() if q_ >= 0.9), e8
M["eSixProfiles"] = str(max(200, CFG["e4_profiles"] // 4))
M["eSixLowTRegGap"] = f(e6row("t_cn", "0.2")["regret_gap_partitioned_minus_integrated"], 3)

fc = rows("proposition_checks.csv")
splits = [r for r in fc if r["check"] == "a_split"]
M["fcMCvalues"] = ", ".join(f(r["value"], 4) for r in splits)
M["fcFormula"] = f(splits[0]["reference"], 4)
M["fcMCmaxGap"] = f(max(abs(float(r["value"]) - float(r["reference"])) for r in splits), 4)
tp = next(r for r in fc if r["check"] == "c_turning_points" and r["detail"] == "q=0.8")
u1, u2 = tp["reference"].split(";")
M["fcUone"], M["fcUtwo"] = f(u1, 3), f(u2, 3)

vw = next(r for r in fc if r["check"] == "e_value_weighted_curvature" and "X=0.7" in r["detail"])
M["fcVWh"], M["fcVWf"] = signed(vw["value"], 2), signed(vw["reference"], 2)

e8 = {r["check"]: r for r in rows("interactions/regret_and_scale_summary.csv")}
M["eEightPriorOnlyR"] = f(e8["E8a_R_sourcing_all_obs_zero"]["mean"])
M["eEightBaselineR"] = f(e8["E8a_R_sourcing_baseline"]["mean"])
M["eEightPriorOnlyShare"] = pct(float(e8["E8a_R_sourcing_all_obs_zero"]["mean"]) / float(e8["E8a_R_sourcing_baseline"]["mean"]))
M["eEightRegretCD"] = signed(e8["E8b_regret_cross_diff_UL"]["mean"])
M["eEightRegretNegPos"] = pct(e8["E8b_regret_share_cells_negative"]["mean"])
M["eEightStepU"] = f(e8["E8c_mean_abs_step_R_along_U"]["mean"], 3)
M["eEightStepL"] = f(e8["E8c_mean_abs_step_R_along_L"]["mean"], 3)
M["eEightCDShareOfStepL"] = pct(abs(float(e8["E8c_R_cross_diff_UL_recomputed"]["mean"])) / float(e8["E8c_mean_abs_step_R_along_L"]["mean"]))
assert abs(float(e8["E8c_R_cross_diff_UL_recomputed"]["mean"]) - float(cd["E1 sourcing (U,L)"]["mean_cross_diff"])) < 1e-12

# ---- Follow-up analyses (9 December 2026): from the locked statistics run and the follow-up result files
ST = json.load(open(os.path.join(HERE, "..", "statistics", "results.json")))
cl = {c["id"]: {x["label"]: x for x in c["tests"]} for c in ST["claims"]}
def est(cid, label, nd=3, sign=False):
    x = cl[cid][label]
    g = (lambda v: signed(v, nd)) if sign else (lambda v: f(v, nd))
    return g(x["estimate"]), g(x["ci"][0]), g(x["ci"][1])
for name, lab, nd in (("EOne", "E1 sourcing (U,L)", 3), ("ETwo", "E2 lane (L,F)", 3),
                      ("ECert", "E3 sourcing (U,L) with certificate 0.8", 3), ("ESub", "E3 sourcing (own mapping U, certificate C)", 2)):
    M["corner" + name], M["corner" + name + "Lo"], M["corner" + name + "Hi"] = est("i1", lab, nd)
M["cornerTwenty"], M["cornerTwentyLo"], M["cornerTwentyHi"] = est("r1", "all 20 seeds")
# The E1 corner interaction in percentage points of full-information value, from the unrounded estimate
# (not the difference of two separately rounded gains); checked against the grid's four corners.
_e1 = cl["i1"]["E1 sourcing (U,L)"]["estimate"]
_g = {(float(r["U"]), float(r["L"])): float(r["R_mean"]) for r in rows("simulation/e1_e3_origin_lane_grids.csv")
      if r["panel"] == "E1 sourcing, no certificate"}
assert _e1 < 0 and abs((_g[(1.0, 1.0)] - _g[(1.0, 0.0)]) - (_g[(0.0, 1.0)] - _g[(0.0, 0.0)]) - _e1) < 1e-9, _e1
M["cornerEOnePP"] = f(-100 * _e1, 1)
# 9 December 2026: recognition frequency P at the same four corners (stats claim d2, plan lock 3), in
# percentage points of sourcing options. Lane gains are 5-seed means from the per-seed corner file; their difference
# and its interval come from d2 and are checked against those gains and against claim i1.
_d2 = cl["d2"]["Delta P (share of sourcing options)"]
_cr = {(int(r["seed"]), float(r["U"]), float(r["L"])): float(r["P"]) for r in rows("interactions/corner_recognition_per_seed.csv")}
_g0 = mean(_cr[(s, 0.0, 1.0)] - _cr[(s, 0.0, 0.0)] for s in meta["seeds"])
_g1 = mean(_cr[(s, 1.0, 1.0)] - _cr[(s, 1.0, 0.0)] for s in meta["seeds"])
assert _d2["n"] == len(meta["seeds"]) and abs(_d2["estimate"] - (_g1 - _g0)) < 1e-12 and _d2["ci"][0] > 0, _d2["estimate"]
assert cl["d2"]["Delta R (share of full-information sourcing value)"]["estimate"] == _e1
M["recLaneGainNoOrigin"], M["recLaneGainOrigin"] = f(100 * _g0, 1), f(100 * _g1, 1)
M["recShareGainPP"], M["recShareGainLo"], M["recShareGainHi"] = (f(100 * v, 1) for v in (_d2["estimate"], *_d2["ci"]))
M["cornerBig"], M["cornerBigLo"], M["cornerBigHi"] = est("r3", "80,000 options")
M["cornerRegret"], M["cornerRegretLo"], M["cornerRegretHi"] = est("i4", "regret corner interaction", 3, sign=True)
r2t = list(cl["r2"].values())
M["cellsTotal"] = str(len(r2t))
M["cellsPos"] = str(sum(x["ci"][0] > 0 for x in r2t)); M["cellsNeg"] = str(sum(x["ci"][1] < 0 for x in r2t))
M["cellsResolved"] = str(int(M["cellsPos"]) + int(M["cellsNeg"]))
M["nSeedsTwenty"] = str(len({r["seed"] for r in rows("robustness/corner_20_seeds.csv")}))
M["localCoarse"], M["localMid"], M["localFine"] = (f(cl["r4"][h]["estimate"], 2) for h in ("h=0.2", "h=0.1", "h=0.05"))
for name, cid, test in (("low", "i3a", lambda x: x["ci"][0] > 0), ("mid", "i3b", lambda x: x["ci"][1] < 0),
                        ("high", "i3c", lambda x: x["ci"][0] <= 0 <= x["ci"][1])):
    ts = list(cl[cid].values()); M[name + "Cells"] = str(len(ts)); M[name + "CellsHold"] = str(sum(test(x) for x in ts))
M["Rbase"], _, _ = est("p1", "R baseline"); M["RcorrectBase"], _, _ = est("p1", "R_correct baseline")
M["dismissed"], M["dismissedLo"], M["dismissedHi"] = est("p1", "R minus R_correct baseline")
M["cornerRcorrect"], M["cornerRcorrectLo"], M["cornerRcorrectHi"] = est("p2", "R_correct corner interaction (U x L)")
ch = defaultdict(lambda: defaultdict(list))
for r in rows("channels/partial_channels_per_seed.csv"):
    for k in ("R_sourcing", "R_correct_sourcing", "regret_share_sourcing"):
        ch[r["scenario"]][k].append(float(r[k]))
for tag, sc in (("Part", "partitioned (S)"), ("Origin", "origin (S+U)"), ("Lane", "lane (S+L)"), ("Fac", "facility (S+F)"),
                ("OL", "origin and lane (S+U+L)"), ("Int", "integrated (S+U+L+F)")):
    M["ch" + tag + "R"] = f(mean(ch[sc]["R_sourcing"]))
    M["ch" + tag + "Rc"] = f(mean(ch[sc]["R_correct_sourcing"]))
    M["ch" + tag + "Reg"] = f(mean(ch[sc]["regret_share_sourcing"]))
    if tag not in ("Part", "Int"):
        x = cl["p6"][sc]; M["ch" + tag + "Rec"] = pct(x["estimate"])
        M["ch" + tag + "RecLo"], M["ch" + tag + "RecHi"] = pct(x["ci"][0]), pct(x["ci"][1])
tf = defaultdict(dict)
for r in rows("robustness/index_weight_transfer.csv"):
    tf[r["condition"]][r["index"]] = float(r["out_of_sample_R2"])
changed = [c for c in tf if c not in ("baseline", "q=0.8", "t_cn=0.5", "prior_sd_scale=1.0", "form=linear")]
M["transferChanged"] = str(len(changed))
M["transferFixedNeg"] = str(sum(tf[c]["fixed baseline weights"] < 0 for c in changed))
M["transferRefitMin"] = f(min(tf[c]["refitted weights"] for c in changed))
M["transferBaseR"] = f(tf["baseline"]["fixed baseline weights"], 3)
# Table 3: follow-up duty-exposure sensitivity analysis. Gains from the per-seed results;
# the origin-minus-lane difference and its interval from stats claim d1 (plan lock 2), checked against both.
_du = rows("robustness/duty_exposure_per_seed.csv")
_R = {(float(r["duty"]), int(r["seed"]), r["scenario"]): float(r["R"]) for r in _du}
_seeds = sorted({int(r["seed"]) for r in _du})
assert _seeds == sorted(meta["seeds"]), _seeds
for _letter, _t in zip("ABCDEF", (0.0, 0.05, 0.10, 0.15, 0.20, 0.25)):
    _gain = {c: mean(100 * (_R[(_t, s, c)] - _R[(_t, s, "S")]) for s in _seeds) for c in ("S+U", "S+L")}
    _x = cl["d1"][f"origin (S+U) vs lane (S+L) on {round(100 * _t)}%"]
    assert _x["n"] == len(_seeds) and abs(_x["estimate"] - (_gain["S+U"] - _gain["S+L"])) < 1e-9, (_t, _x["estimate"])
    assert all(abs(_x["extra"]["by_system"][k]["mean"] - _gain[c]) < 1e-9 for k, c in (("origin (S+U)", "S+U"), ("lane (S+L)", "S+L")))
    M["dutyOrigin" + _letter], M["dutyLane" + _letter] = f(_gain["S+U"]), f(_gain["S+L"])
    M["dutyDiff" + _letter], M["dutyDiffLo" + _letter], M["dutyDiffHi" + _letter] = f(_x["estimate"]), f(_x["ci"][0]), f(_x["ci"][1])
    M["dutyLabel" + _letter] = pct(_t)   # the tested duty itself, as printed in the paper
    # The text says lane gains more at the two lowest duties and origin at the others: require resolved intervals.
    assert (_x["ci"][1] < 0) if _letter in "AB" else (_x["ci"][0] > 0), (_letter, _x["ci"])
assert sorted({float(r["duty"]) for r in _du}) == [0.0, 0.05, 0.10, 0.15, 0.20, 0.25]
M["dutyBasePct"] = pct(CFG["tariff"]["t_mx_nonqualifying"])   # the baseline duty on a nonqualifying alternative source
assert M["dutyBasePct"] == M["dutyLabelF"], (M["dutyBasePct"], M["dutyLabelF"])

for k in [k for k in M if k.startswith(("corner", "cells", "local", "low", "mid", "high", "ch", "transfer", "dismissed", "Rbase", "Rcorrect"))]:
    assert M[k] not in ("", "nan", "-nan"), k

# Extra shift calculations are separate from the locked tariff analyses.
prior_recovery = rows("robustness/prior_recovery.csv")
for scale, macro in [(0.5, "priorHalfRecovery"), (1.0, "chOriginRec"), (2.0, "priorDoubleRecovery")]:
    sample = [row for row in prior_recovery if float(row["scale"]) == scale]
    assert sorted(int(row["seed"]) for row in sample) == sorted(meta["seeds"])
    value = pct(mean(float(row["recovery"]) for row in sample))
    if macro in M:
        assert M[macro] == value
    M[macro] = value

shift = {(row["case"], row["reports"]): row for row in rows("shift_exact.csv")}
for case, label in [("base", "Low"), ("ample", "High")]:
    for reports, suffix in [("Cmw", "Demand"), ("Dmw", "Capacity")]:
        for metric, name in [("R", "Value"), ("regret", "Regret")]:
            change = float(shift[case, "DCmw"][metric]) - float(shift[case, reports][metric])
            M["shift" + label + suffix + name] = f"{100 * change:+.1f}"

# Negative numbers print with a true minus that cannot be split from its digits at a line end (
# a text-mode hyphen broke after "to -", leaving "0.021" alone on the next line).
for k, v in M.items():
    if re.fullmatch(r"-\d[\d.,{}]*(\\%)?", v):
        M[k] = "\\mbox{$-$" + v[1:] + "}"

OUTDIR = sys.argv[sys.argv.index("--outdir") + 1] if "--outdir" in sys.argv else HERE  # regen_check writes to a temp folder
with open(os.path.join(OUTDIR, "numbers.tex"), "w") as out:
    out.write("% Generated by make_numbers.py from ../results. Do not edit by hand.\n")
    for k, v in M.items():
        assert k.isalpha(), k
        out.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
print(f"{len(M)} macros written; checks: low-tariff all positive = {M['eSevenLowAllPositive']}, "
      f"mid-tariff strict all negative = {M['eSevenMidAllNegative']}")
