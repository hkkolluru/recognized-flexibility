# File map

The analyses were run in a working layout whose file names appear in `statistics/analysis_plan.locked.yaml` and in `statistics/report.md`. This repository renames the files for readability; the content of every result file is unchanged (`reproduce.py` regenerates each one under its new name).

| Name in the locked plan and the statistics report | Name in this repository |
|---|---|
| `model/config.json` | `config/parameters.json` |
| `model/model.py` | `src/recognized_flexibility/model.py` |
| `model/experiments.py` | `experiments/01_simulation_studies.py` |
| `model/check_formal.py` | `experiments/02_proposition_checks.py` |
| `model/extra_checks.py` | `experiments/03_regret_and_scale.py` |
| `model/round2.py` | `experiments/04_interactions_and_channels.py` |
| `model/round3.py` | `experiments/05_robustness_and_transfer.py` |
| `model/figures.py` | `experiments/06_figure1.py` |
| `model/duty_exposure.py` | `experiments/07_duty_exposure.py` |
| `model/corner_recognition.py` | `experiments/08_corner_recognition.py` |
| `model/results/e1_e3_grids.csv` | `results/simulation/e1_e3_origin_lane_grids.csv` |
| `model/results/e2_lane_grid.csv` | `results/simulation/e2_lane_facility_grid.csv` |
| `model/results/e3_mapping_certificate_grid.csv` | `results/simulation/e3_mapping_certificate_grid.csv` |
| `model/results/cross_diff_summary.csv` | `results/simulation/cross_difference_summary.csv` |
| `model/results/e4_profiles.csv` | `results/simulation/e4_index_profiles.csv` |
| `model/results/e4_fit.csv` | `results/simulation/e4_index_fit.csv` |
| `model/results/e4_band_spread.csv` | `results/simulation/e4_equal_score_band.csv` |
| `model/results/e5_channels.csv` | `results/simulation/e5_channels_by_observability.csv` |
| `model/results/e6_sensitivity.csv` | `results/simulation/e6_sensitivity.csv` |
| `model/results/e7_condition_map.csv` | `results/simulation/e7_condition_map.csv` |
| `model/results/run_meta.json` | `results/simulation/run_metadata.json` |
| `model/results/perseed_cross_diff.csv` | `results/per_seed/cross_differences.csv` |
| `model/results/perseed_cells.csv` | `results/per_seed/grid_cells.csv` |
| `model/results/e5_perseed.csv` | `results/per_seed/channels_by_observability.csv` |
| `model/results/e7_perseed.csv` | `results/per_seed/condition_map.csv` |
| `model/results/e8_perseed.csv` | `results/per_seed/regret_and_scale.csv` |
| `model/results/formal_check.csv` | `results/proposition_checks.csv` |
| `model/results/e8_review_checks.csv` | `results/interactions/regret_and_scale_summary.csv` |
| `model/results/r2_interaction_perseed.csv` | `results/interactions/corner_interactions_per_seed.csv` |
| `model/results/r2_interaction_cells.csv` | `results/interactions/cell_sign_stability.csv` |
| `model/results/r2_e7_corner_perseed.csv` | `results/interactions/condition_map_corners_per_seed.csv` |
| `model/results/r2_e8_corner_long.csv` | `results/interactions/regret_corner_per_seed.csv` |
| `model/results/r2_rcorrect_long.csv` | `results/interactions/correct_recognition.csv` |
| `model/results/r2_channels_perseed.csv` | `results/channels/partial_channels_per_seed.csv` |
| `model/results/r3_seeds20_corner.csv` | `results/robustness/corner_20_seeds.csv` |
| `model/results/r3_seeds20_cells.csv` | `results/robustness/cells_20_seeds.csv` |
| `model/results/r3_bigsample_corner.csv` | `results/robustness/corner_larger_samples.csv` |
| `model/results/r3_resolution.csv` | `results/robustness/grid_resolution.csv` |
| `model/results/r3_transfer.csv` | `results/robustness/index_weight_transfer.csv` |
| `model/results/r4_duty_exposure_perseed.csv` | `results/robustness/duty_exposure_per_seed.csv` |
| `model/results/r5_corner_recognition_perseed.csv` | `results/interactions/corner_recognition_per_seed.csv` |
| `stats/data/seeds20_corner_long.csv` | `statistics/inputs/corner_20_seeds_long.csv` |
| `stats/data/bigsample_long.csv` | `statistics/inputs/corner_by_sample_size_long.csv` |
| `stats/data/resolution_long.csv` | `statistics/inputs/local_interaction_by_step_long.csv` |
| `stats/data/duty_exposure_long.csv` | `statistics/inputs/duty_exposure_long.csv` |
| `stats/data/reshape_duty.py` | `statistics/inputs/make_inputs.py` (duty block) |
| `stats/data/corner_recognition_long.csv` | `statistics/inputs/corner_recognition_long.csv` |
| `stats/data/reshape_corner_recognition.py` | `statistics/inputs/make_inputs.py` (last block) |
| `stats/data/reshape_round3.py` | `statistics/inputs/make_inputs.py` |
| `stats/plan.yaml` (lock 3) | `statistics/analysis_plan.locked.yaml` (verbatim) and `statistics/analysis_plan.yaml` (paths renamed) |
| `stats/plan-locked-2-2026-12-09.yaml` (lock 2) | `statistics/analysis_plan.locked-2.yaml` (verbatim) |
| `stats/plan-locked-1-2026-12-09.yaml` (lock 1) | `statistics/analysis_plan.locked-1.yaml` (verbatim) |
| `stats/check_stats.py` | `statistics/check_statistics.py` |
