"""Rerun every analysis on a temporary copy of the repository and compare each output with the stored file.

Usage:
    uv run python reproduce.py            # all steps, about 6 minutes
    uv run python reproduce.py --quick    # skips the two long simulation steps (1 and 5), about 1 minute

Each step deletes its outputs in the copy, runs, and compares every output with the stored file. Tables are
compared byte for byte and, if the bytes differ, cell by cell to a relative tolerance of 1e-9, so that the
check also holds on platforms whose floating-point output differs in the last digits. The paper's numbers.tex
is compared byte for byte. The statistics step recomputes every stored estimate itself. Figure 1 is checked to
be written; its pixels depend on the platform's fonts and are not compared. The script prints PASS or FAIL per
step and exits with a non-zero status if any step fails. The stored files are never written; no network is used.
"""
import csv
import filecmp
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
QUICK = "--quick" in sys.argv
WALL_TIME = "results/simulation/run_metadata.json"   # records seconds of wall time, which differ between runs


def res(*names):
    return ["results/" + n for n in names]


STEPS = [
    # (number, label, working dir, scripts, outputs, slow)
    (1, "Simulation studies E1-E7", "experiments", ["01_simulation_studies.py"],
     res("simulation/e1_e3_origin_lane_grids.csv", "simulation/e2_lane_facility_grid.csv",
         "simulation/e3_mapping_certificate_grid.csv", "simulation/cross_difference_summary.csv",
         "simulation/e4_index_profiles.csv", "simulation/e4_index_fit.csv", "simulation/e4_equal_score_band.csv",
         "simulation/e5_channels_by_observability.csv", "simulation/e6_sensitivity.csv",
         "simulation/e7_condition_map.csv", "per_seed/cross_differences.csv", "per_seed/grid_cells.csv",
         "per_seed/channels_by_observability.csv", "per_seed/condition_map.csv"), True),
    (2, "Numerical checks of Proposition 1 and Remark 1", "experiments", ["02_proposition_checks.py"],
     res("proposition_checks.csv"), False),
    (3, "Prior-only recognition, regret interaction and scale", "experiments", ["03_regret_and_scale.py"],
     res("interactions/regret_and_scale_summary.csv", "per_seed/regret_and_scale.csv"), False),
    (4, "Corner interactions, correctly recognized value and partial channels", "experiments",
     ["04_interactions_and_channels.py"],
     res("interactions/corner_interactions_per_seed.csv", "interactions/cell_sign_stability.csv",
         "interactions/condition_map_corners_per_seed.csv", "interactions/regret_corner_per_seed.csv",
         "interactions/correct_recognition.csv", "channels/partial_channels_per_seed.csv"), False),
    (5, "Robustness (20 seeds, larger samples, grid resolution) and index-weight transfer", "experiments",
     ["05_robustness_and_transfer.py"],
     res("robustness/corner_20_seeds.csv", "robustness/cells_20_seeds.csv", "robustness/corner_larger_samples.csv",
         "robustness/grid_resolution.csv", "robustness/index_weight_transfer.csv"), True),
    (6, "Duty-exposure sensitivity (Table 3) and prior-width recovery", "experiments", ["07_duty_exposure.py", "10_prior_recovery.py"],
     res("robustness/duty_exposure_per_seed.csv", "robustness/prior_recovery.csv"), False),
    (7, "Recognition frequency and recognized value at the four baseline corners (Section 5.1)", "experiments",
     ["08_corner_recognition.py"], res("interactions/corner_recognition_per_seed.csv"), False),
    (8, "Figure 1 (written; pixels not compared)", "experiments", ["06_figure1.py"], [], False),
    (9, "Input tables of the analysis plan", "statistics/inputs", ["make_inputs.py"],
     ["statistics/inputs/corner_20_seeds_long.csv", "statistics/inputs/corner_by_sample_size_long.csv",
      "statistics/inputs/local_interaction_by_step_long.csv", "statistics/inputs/duty_exposure_long.csv",
      "statistics/inputs/corner_recognition_long.csv"], False),
    (10, "Every estimate, interval and p-value of the locked statistics run", "statistics", ["check_statistics.py"],
     [], False),
    (11, "Extra shift decisions", "experiments", ["09_shift.py"],
     res("shift_exact.csv", "shift_effects.csv", "shift_seeds.csv"), False),
    (12, "Results printed in the paper (numbers.tex)", "numbers", ["make_numbers.py"], ["numbers/numbers.tex"], False),
]

FIGURE = 8   # the step whose output is checked to be written, not compared


def table_diff(a, b, limit=5):
    """Cells where two CSVs differ beyond a relative tolerance of 1e-9: [] if they agree."""
    if filecmp.cmp(a, b, shallow=False):
        return []
    if not a.endswith(".csv"):
        return ["files differ"]
    ra, rb = list(csv.reader(open(a))), list(csv.reader(open(b)))
    if len(ra) != len(rb):
        return [f"{len(ra)} rows, stored file has {len(rb)}"]
    out = []
    for i, (xa, xb) in enumerate(zip(ra, rb)):
        if len(xa) != len(xb):
            out.append(f"row {i}: {len(xa)} columns, stored file has {len(xb)}")
            continue
        for j, (u, v) in enumerate(zip(xa, xb)):
            if u == v:
                continue
            try:
                if math.isclose(float(u), float(v), rel_tol=1e-9, abs_tol=1e-12):
                    continue
            except ValueError:
                pass
            out.append(f"row {i}, column {rb[0][j] if j < len(rb[0]) else j}: {u!r}, stored {v!r}")
    return out[:limit] + ([f"... {len(out) - limit} more"] if len(out) > limit else [])


def main():
    tmp = tempfile.mkdtemp(prefix="recognized-flexibility-")
    work = os.path.join(tmp, "repo")
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(".venv", "__pycache__", ".git", "*.zip"))
    print(f"Working copy: {work}{'  (quick: steps 1 and 5 skipped)' if QUICK else ''}\n")
    failed = []
    for num, label, cwd, scripts, outputs, slow in STEPS:
        if QUICK and slow:
            print(f"[{num}] SKIP  {label}")
            continue
        for o in outputs:
            p = os.path.join(work, o)
            if os.path.exists(p):
                os.remove(p)
        if num == FIGURE:
            for f in ("figure1.pdf", "figure1.png"):
                os.remove(os.path.join(work, "figures", f))
        t0 = time.time()
        ok, note = True, ""
        for s in scripts:
            r = subprocess.run([sys.executable, s], cwd=os.path.join(work, cwd), capture_output=True, text=True)
            if r.returncode != 0:
                ok, note = False, f"{s} exited {r.returncode}: {(r.stderr or r.stdout).strip()[-400:]}"
                break
        if num == 1:   # wall time is not reproducible; later steps read the stored record
            shutil.copy(os.path.join(ROOT, WALL_TIME), os.path.join(work, WALL_TIME))
        if ok:
            bad, cells = [], []
            for o in outputs:
                if not os.path.exists(os.path.join(work, o)):
                    bad.append(o + " (not written)")
                    continue
                d = table_diff(os.path.join(work, o), os.path.join(ROOT, o))
                if d:
                    bad.append(o)
                    cells += [f"{o}: {x}" for x in d]
            if num == FIGURE:
                bad = [f for f in ("figures/figure1.pdf", "figures/figure1.png") if not os.path.exists(os.path.join(work, f))]
            if bad:
                ok, note = False, ("missing: " if num == FIGURE else "differs from stored: ") + ", ".join(bad)
                if num != FIGURE and cells:
                    note += "\n      " + "\n      ".join(cells)
        print(f"[{num}] {'PASS' if ok else 'FAIL'}  {label}  ({time.time() - t0:.0f} s)")
        if note:
            print("      " + note)
        if not ok:
            failed.append(num)
    print("\nAll steps passed." if not failed else f"\nFailed steps: {failed}")
    shutil.rmtree(tmp, ignore_errors=True)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
