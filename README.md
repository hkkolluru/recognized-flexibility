# Recognized Flexibility in Supply Networks

Code, results and statistical records for the paper

> *Recognized Flexibility in Supply Networks: Information Access and Decision Rights.*
> Regular paper prepared for INCOM 2027.

The paper asks when a firm can value the options its supply network holds after a tariff shock. In a
stylized Bayesian model, the function that holds decision rights over an option observes some of the network
states that set the option's value, and recognizes the option when it can state its exercise condition with
a set confidence. The paper proves when observability of two domains is complementary for the probability of
recognition, and simulates where complementarity appears, what additive visibility indices capture, and how
much recognized value each information channel to procurement recovers.

**Every command in this repository runs locally. All data are simulated from fixed seeds; no external data,
network or paid service is used.**

## Contents

| Study | Paper | Material |
|---|---|---|
| Model | Section 3 | states, signals, Bayesian updating, recognition, exercise and value in `src/recognized_flexibility/model.py`; every parameter in `config/parameters.json` |
| Formal result | Section 4, Proposition 1, Remark 1 | Monte Carlo and closed-form checks in `experiments/02_proposition_checks.py` |
| Origin, lanes and substitute sources | Section 5.1 | corner interactions over 5 and 20 seeds, larger samples, grid resolution, regret and correctly recognized value; recognition frequency against recognized value at the four baseline corners (follow-up) |
| Condition map | Figure 1(a), Section 5.1 | corner interaction by tariff and confidence standard |
| Additive visibility indices | Figure 1(b, c), Section 5.2 | 1,500 random observability profiles, fitted indices, transfer of fitted weights across conditions |
| Production shift | Section 5.4, Table 4 | See [experiment design](docs/shift.md) for the exploratory analysis outside the locked tariff plan. |
| Information channels | Table 2, Section 5.3 | six channel scenarios for procurement; the integrated-against-partitioned comparison at three observability levels as supplementary results |
| Duty exposure | Table 3, Sections 5.3 and 6 | the origin and lane channels at six duties on a non-qualifying alternative source (follow-up sensitivity analysis); the facility channel at the same duties is stored but not printed |
| Statistics | intervals and tests in Section 5 and Tables 1 to 3 | the locked analysis plan, its stored output and an independent recomputation in `statistics/` |
| Printed results | every result printed in the paper's text, tables and captions | `numbers/make_numbers.py`, which writes `numbers/numbers.tex` from the stored results |

## Requirements

- Python 3.13 or later
- [uv](https://docs.astral.sh/uv/) for the pinned environment (`uv.lock`)

Tested with Python 3.13.7 on macOS 15.8 (arm64). The dependencies are numpy 2.3.5, scipy 1.16.3 and
matplotlib 3.10.9, plus PyYAML for reading the analysis plan.

## Reproducing the results

```
uv sync --frozen
uv run python reproduce.py            # about 6 minutes
uv run python reproduce.py --quick    # skips steps 1 and 5, about 1 minute
```

The script copies the repository to a temporary folder, reruns each step there and compares its output with
the stored file. Result tables are compared byte for byte, and cell by cell to a relative tolerance of 1e-9
where the bytes differ, so the check also holds on platforms whose floating-point output differs in the last
digits; `numbers/numbers.tex` is compared byte for byte. Before each step the script deletes that step's
outputs, so a step that writes nothing fails. Each step prints `PASS` or `FAIL`, and the script exits with a
non-zero status if any step fails. The stored files are never written.

| Step | Paper item | Verifies | Does not verify |
|---|---|---|---|
| 1 `experiments/01_simulation_studies.py` | Section 5, Figure 1, supplementary channel results | the simulation tables E1 to E7 and their per-seed files reproduce from the seeds | that the stylized parameters describe a real network |
| 2 `experiments/02_proposition_checks.py` | Proposition 1, Remark 1 | the Monte Carlo agreement with part (a), the closed-form turning points of part (c), and the counterexample in Remark 1 | the proof itself, which is in Section 4 |
| 3 `experiments/03_regret_and_scale.py` | Section 5.1 (regret) | prior-only recognition, the regret interaction and the step sizes | |
| 4 `experiments/04_interactions_and_channels.py` | Section 5.1, Tables 1 and 2 | corner interactions and sign stability, correctly recognized value, the six channel scenarios and their recovery shares | |
| 5 `experiments/05_robustness_and_transfer.py` | Sections 5.1 and 5.2 | the 20-seed and larger-sample corner interactions, the grid-resolution check and the transfer of fitted index weights | whether fixed weights still rank profiles (not computed) |
| 6 `experiments/07_duty_exposure.py` and `experiments/10_prior_recovery.py` | Table 3 | the gains of the origin, lane and facility channels at six duties, the baseline comparison with Table 2, and origin-channel recovery under three prior widths | |
| 7 `experiments/08_corner_recognition.py` | Section 5.1 | the share of sourcing options judged confidently and the recognized share of value at the four baseline origin-lane corners, and that the value interaction reproduces the stored one | |
| 8 `experiments/06_figure1.py` | Figure 1 | that the figure is drawn from the stored results without error | the pixels, which depend on the platform's fonts |
| 9 `statistics/inputs/make_inputs.py` | statistics inputs | the long-format tables the analysis plan reads | |
| 10 `statistics/check_statistics.py` | every interval and test in Section 5 and Tables 1 to 3 | all 211 estimates, intervals and p-values of the locked statistics run, recomputed with scipy from the plan and the data | that the plan's choices were the right ones |
| 11 `experiments/09_shift.py` | Production shifts | Exact enumeration and Monte Carlo checks for all information subsets (see [design](docs/shift.md)) | Field validity |
| 12 `numbers/make_numbers.py` | every printed result | that each result printed in the paper comes from the stored results | design settings typed in the text (tariff levels, confidence standards, grid steps), and the wording around the numbers |

**Not reproduced by the script.** `results/simulation/run_metadata.json` records wall time, which differs
between runs; after step 1 the script restores the stored copy, because step 12 prints the stored run time.
The statistics were run with the author's statistics tool under a plan the author locked before the run; the
lock record and run provenance stay with the author because they contain local file paths.
`statistics/report.md` is that run's report with paths shortened, and step 10 checks every number in it.

## Layout

```
README.md, LICENSE, CITATION.cff   this file, the license and citation metadata
MANIFEST.json                      build time (UTC) and SHA-256 of every file
pyproject.toml, uv.lock            package definition and pinned dependencies
reproduce.py                       reruns every step and compares with the stored outputs
config/parameters.json             every model parameter and seed
src/recognized_flexibility/        the model
experiments/                       one numbered script per study, run in order
results/simulation/                studies E1 to E7: grids, index profiles and fits, channels, sensitivity,
                                   condition map, and the run's metadata
results/per_seed/                  the same studies seed by seed
results/interactions/              corner interactions, cell sign stability, regret, correctly recognized value,
                                   recognition frequency at the baseline corners
results/channels/                  partial information channels to procurement (Table 2)
results/robustness/                20 seeds, larger samples, grid resolution, transfer of index weights,
                                   duty exposure (Table 3)
results/proposition_checks.csv     numerical checks of Proposition 1 and Remark 1
figures/                           Figure 1 (PDF and PNG)
statistics/                        analysis plan, its output (results.json, report.md, pvalues.csv), the record
                                   of what was seen before locking (inspected.md), check_statistics.py, and
                                   the input tables in statistics/inputs/
numbers/                           make_numbers.py and the generated numbers.tex
docs/file_map.md                   working file names used in the locked plan and the report
docs/shift.md                      design of the production-shift experiment
```

## Data and provenance

- **Simulated data only.** Every value comes from `src/recognized_flexibility/model.py` with the seeds and
  parameters in `config/parameters.json`: seeds 101, 202, 303, 404 and 505, with 15 further seeds (1001 to
  1015) for the 20-seed check, and 20,000 options of each type per seed. Within a seed every scenario uses the
  same draws, so scenarios are compared on common random numbers.
- **Parameters.** All parameters are stylized and expressed as fractions of a part's annual import value. The
  tariff levels in the condition map (0.1 to 1.26) span the range of United States tariffs on Chinese goods in
  2025 and 2026 described in the paper's introduction; no parameter is estimated from data.
- **Statistics.** The analysis plan was written after the main results were known and was locked by the author
  before the statistics were run. The author locked a revised plan (lock 2) to add claim d1 for Table 3,
  after the duty-exposure results had been seen; d1 is marked exploratory. Lock 3 added claim d2 (recognition
  frequency against recognized value at the baseline corners) before its new values were read; d2 marks the
  published value interaction exploratory and the rest prospective. Every earlier claim is unchanged.
  `statistics/analysis_plan.locked.yaml` is the plan of lock 3, unchanged; `analysis_plan.locked-2.yaml` and
  `analysis_plan.locked-1.yaml` are the plans of locks 2 and 1; all name files by their working names. `statistics/analysis_plan.yaml` is the same plan with the file names of
  this repository, which `check_statistics.py` reads. `statistics/inspected.md` lists which results had been
  seen before the lock; the plan marks each claim as exploratory or prospective accordingly.
- **File names.** The analyses ran in a working layout. This repository renames the scripts and result files
  for readability without changing their content; `docs/file_map.md` maps every working name to its name here.
- **AI assistance.** The study was conducted within an author-directed research workflow, with Claude
  (Anthropic) and OpenAI Codex used to support methodological development, computational experiments,
  statistical analysis, verification, and documentation. The author maintained scientific oversight and
  decision-making authority throughout the research process. Further details on AI-assisted contributions are
  documented in the corresponding experimental and analytical records.

## Scope

The tariff simulation uses independent normal states. The exploratory shift model enumerates binary states and
noisy reports, with a Monte Carlo check. Both use a fixed confidence rule within each comparison. The results
illustrate assumed conditions: nothing is estimated from firm data, and no claim is made about any real firm or
tariff episode beyond illustration. The formal proposition concerns recognition probability for linear Gaussian
payoffs; value-weighted results are simulated. The paper's Discussion and Limits section gives the full scope.

## Integrity

`MANIFEST.json` records when this repository was built and the SHA-256 of every file. To check the files:

```
python3 -c "import json,hashlib,pathlib; m=json.load(open('MANIFEST.json')); print([p for p,h in m['sha256'].items() if hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()!=h] or 'all files match')"
```

## License

MIT. See `LICENSE`.

## Citation

See `CITATION.cff`, or:

```bibtex
@unpublished{recognizedflexibility2027,
  title = {Recognized Flexibility in Supply Networks: Information Access and Decision Rights},
  note  = {Prepared for INCOM 2027 (IFAC)},
  year  = {2026}
}
```
