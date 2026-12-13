# What was seen before the plan was locked

Written 9 December 2026, before the revised plan was locked, so that the report can separate exploratory claims from prospective ones.

## Seen (exploratory claims)

| What | When and why | Claims affected |
|---|---|---|
| Grid means of the cell cross-differences for E1, E2, E3 (both), E7 (all 54 cells) and E8 (regret and recognition) | Published in the paper and in `cross_diff_summary.csv`, `e7_condition_map.csv`, `e8_review_checks.csv` since 8 December | i1, i3a-c, i4 (corner interaction = 100 × grid mean) |
| E1 corner interaction −0.0287 (= −0.000287 × 100), mean absolute cross-difference of the seed-averaged E1 grid 0.00074, share of E1 cell means positive 0.38 | Computed on 9 December during feedback triage, to check the telescoping claim (F5) | i1, i2 |
| E1 sign stability: 1 cell positive in all 5 seeds, 7 negative in all 5, 92 mixed | Computed on 9 December during feedback triage from `perseed_cells.csv` | descriptive sign-stability shares (not a stats-desk claim); i2 |
| E1-E3 per-seed grid means averaged back to the published summaries in the pilot (2 seeds, 4,000 options), as an identity check | 9 December, run pilot | none beyond the published means |
| E5 per-seed means equal `e5_channels.csv` in the pilot (identity check, 2 seeds) | 9 December, run pilot | c9-c12 (only their already published means) |

## Not seen (prospective claims)

- Per-seed values of every file from the round 2 run: `r2_rcorrect_long.csv` (F3), `r2_channels_perseed.csv` (F2), and the per-seed corner interactions and mean absolute cross-differences for E2 and E3.
- Per-seed values in `e5_perseed.csv`, `e7_perseed.csv` and `e8_perseed.csv` beyond the identity checks above.
- Any interval or test result.

Run checks printed only row counts, missing-value counts and true/false identity results.

## Rule fixed before seeing the round 2 files

Sign stability of a cell: "positive" if its cross-difference is > 0 in every seed, "negative" if < 0 in every seed, otherwise "mixed"; an exact zero in any seed counts as mixed. Shares are reported descriptively from `r2_interaction_cells.csv`; stats-desk has no module for them.

## Round 3 (added before the round 3 run finished)

Not seen: every value in `r3_seeds20_corner.csv`, `r3_seeds20_cells.csv`, `r3_bigsample_corner.csv`, `r3_resolution.csv`, `r3_transfer.csv`. The pilot (2 + 2 seeds, 4,000 options) printed only row counts, missing-value counts and two true/false identities. Claims r1-r4 are prospective. F4 (fixed-weight transfer) is reported descriptively from `r3_transfer.csv` (out-of-sample R² and RMSE); stats-desk has no module for comparing fit.

## Follow-up, 9 December 2026: duty exposure (claim d1, plan revision 2)

| What | When and why | Claims affected |
|---|---|---|
| Design of the follow-up: settings, comparisons, the paired 95% t-interval over 5 seeds, the ranking rule and the endpoint checks | Written in `model/runs/2026-12-09-duty-exposure/plan.md` before the run computed any value | d1 (method chosen before results) |
| Every result of the follow-up: per-seed R for S, S+U, S+L, S+F at six duties; mean gains; paired intervals for origin minus lane, origin minus facility and lane minus facility, computed by the run script with the same method d1 uses | Seen 9 December in the run report, before this plan revision was written; the paper's Table 2 and its Section 6 sentence were drafted from them | d1 (EXPLORATORY) |

d1 adds no new comparison: it reruns, under the locked plan, the origin-minus-lane intervals the run script already reported. The facility comparisons stay descriptive (code release only).

## Follow-up of 9 December 2026: recognition probability versus recognized sourcing value (plan revision 3, claim d2)

| What | When and why | Claims affected |
|---|---|---|
| Delta R at the four baseline origin-lane corners, per seed and its 5-seed mean -0.0287 [-0.0365, -0.0210] | Published (claim i1, E1); the motivation for the follow-up. The run script asserts reproduction of the stored per-seed values; its output line printed only the maximum deviation (5.6e-17) | d2, Delta R: EXPLORATORY |
| Delta P and Delta R minus Delta P | Not computed before the run plan was written. Generated after the computational run and neither displayed to nor inspected by the AI assistant before this revision was prepared. The run script and `data/reshape_corner_recognition.py` print no value; the data audit is deferred until after the lock | d2, Delta P and the difference: PROSPECTIVE |

The design and decision rule are in `model/runs/2026-12-09-corner-recognition/plan.md`, written before the run.
