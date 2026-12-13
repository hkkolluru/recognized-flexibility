"""Exact shift outcomes and independent Monte Carlo check. See docs/shift.md."""
import csv
from itertools import product
from pathlib import Path

import numpy as np

output = Path(__file__).resolve().parents[1] / "results"
states = np.array(list(product([0, 1], repeat=4)))
base = dict(D=(70, 120), C=(60, 100), m=(10, 14), w=(16, 24))
cases = dict(base={}, ample=dict(C=(100, 140)), narrow=dict(D=(85, 105)),
             wide=dict(D=(55, 135)), premium=dict(w=(20, 30)))
metrics = ["frequency", "R", "Rc", "regret"]


def outcomes(weights, payoff, recognize, exercise):
    # Rows are physical states, columns are reports.
    positive = np.maximum(payoff, 0)
    benchmark = positive @ weights.sum(axis=1)
    return np.array([weights.sum(axis=0) @ recognize / weights.sum(),
                     positive @ weights @ recognize / benchmark,
                     positive @ weights @ exercise / benchmark,
                     1 - payoff @ weights @ exercise / benchmark])


# Sample states and noisy reports directly, independently of the exact weights.
counts = []
for seed in range(20):
    rng = np.random.default_rng(seed)
    truth = rng.integers(2, size=(20000, 4))
    report = truth ^ (rng.random(truth.shape) >= 0.85)
    indices = np.column_stack((truth, report)) @ (2 ** np.arange(7, -1, -1))
    counts.append(np.bincount(indices, minlength=256).reshape(16, 16))

matches = states[:, None, :] == states[None, :, :]
# Likelihood numerators with common denominator 20 per report.
likelihood = np.where(matches, 17, 3)
joint = likelihood.prod(axis=2) / (16 * 20**4)
assert np.isclose(joint.sum(), 1)
exact_rows, simulation_rows, comparisons = [], [], []
for case, changes in cases.items():
    settings = base | changes
    demand, capacity, margin, wage = np.array(list(settings.values()))[np.arange(4), states].T
    payoff = margin * np.minimum(demand, capacity) - 40 * wage - 160
    results = {}
    for mask in states:
        label = ''.join(key for key, shared in zip(base, mask) if shared) or 'none'
        weights = likelihood[:, :, mask.astype(bool)].prod(axis=2)
        profitable = (payoff > 0) @ weights
        total = weights.sum(axis=0)
        exercise = 5 * profitable >= 4 * total
        recognize = exercise | (5 * profitable <= total)
        exact = outcomes(joint, payoff, recognize, exercise)
        results[label] = exact
        exact_rows.append([case, label, *exact])
        for seed, sample in enumerate(counts):
            simulation_rows.append([case, label, seed, *outcomes(sample, payoff, recognize, exercise)])
        pooled = outcomes(np.sum(counts, axis=0), payoff, recognize, exercise)
        assert np.max(abs(pooled - exact)) < 0.01, (case, label, pooled, exact)
    for extra in ('DC', 'Cm', 'Cw', 'DCmw'):
        comparisons.append([case, 'over_C', extra, *(results[extra] - results['C'])])
    for suffix in ('', 'mw'):
        both = results['DC' + suffix]
        gain_d = both - results['C' + suffix]
        gain_c = both - results['D' + suffix]
        interaction = gain_d - results['D' + suffix] + results[suffix or 'none']
        for name, values in [('add_D_given_C', gain_d), ('add_C_given_D', gain_c),
                             ('interaction', interaction)]:
            comparisons.append([case, name, suffix or 'none', *values])

for name, fields, rows in [('exact', ['reports'], exact_rows),
                           ('seeds', ['reports', 'seed'], simulation_rows),
                           ('effects', ['contrast', 'context'], comparisons)]:
    with (output / f'shift_{name}.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['case', *fields, *metrics])
        writer.writerows(rows)
