# Statistics report: recognized-network-flexibility-incom-2027

Run 3, 2026-12-09T18:32:47+00:00. Plan locked by the author (0003-plan.json).

**Written after the results were known.** This plan was written for a finished paper, after its results were seen. It fixes which analyses are run and reported, but it is not a pre-registration, and should not be described as one.

## Every lock for this paper

| # | Kind | What | Locked | Status | Author's note |
|---|---|---|---|---|---|
| 1 | plan | plan.yaml | 2026-12-09T02:11:44+00:00 | superseded | Reviewed the 21 claims; seen vs not seen as in inspected.md |
| 2 | plan | plan.yaml | 2026-12-09T17:06:26+00:00 | superseded | Revision 2: adds data duty and claim d1, exploratory; design preceded the run, results seen before this revision; claims i1-r4 unchanged. |
| 3 | plan | plan.yaml | 2026-12-09T18:32:38+00:00 | in force | Revision 3: adds data corner and claim d2; plan and decision rule preceded the run; Delta R published, Delta P not seen; claims i1-d1 unchanged. |

## Claims

### i1: Corner interaction of each grid (the increasing-differences comparison between the extremes of observability), replacing the grid-mean cross-difference

Section 5.1, paragraphs 1-2 (to be revised). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['E1 sourcing (U,L)', 'E2 lane (L,F)', 'E3 sourcing (U,L) with certificate 0.8', 'E3 sourcing (own mapping U, certificate C)'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| E1 sourcing (U,L) | -0.02873 | [-0.03651, -0.02095] (95%) | – | – | 5 | mean over seeds, t-interval |
| E2 lane (L,F) | -0.06753 | [-0.07714, -0.05793] (95%) | – | – | 5 | mean over seeds, t-interval |
| E3 sourcing (U,L) with certificate 0.8 | -0.01038 | [-0.0141, -0.006667] (95%) | – | – | 5 | mean over seeds, t-interval |
| E3 sourcing (own mapping U, certificate C) | -0.6566 | [-0.6633, -0.6498] (95%) | – | – | 5 | mean over seeds, t-interval |

### i2: Mean absolute cell cross-difference of each grid (includes Monte Carlo noise; not a noise-free interaction strength)

Section 5.1 (to be added). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['E1 sourcing (U,L)', 'E2 lane (L,F)', 'E3 sourcing (U,L) with certificate 0.8', 'E3 sourcing (own mapping U, certificate C)'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| E1 sourcing (U,L) | 0.001356 | [0.001289, 0.001424] (95%) | – | – | 5 | mean over seeds, t-interval |
| E2 lane (L,F) | 0.001838 | [0.001571, 0.002105] (95%) | – | – | 5 | mean over seeds, t-interval |
| E3 sourcing (U,L) with certificate 0.8 | 0.0008789 | [0.000788, 0.0009698] (95%) | – | – | 5 | mean over seeds, t-interval |
| E3 sourcing (own mapping U, certificate C) | 0.00691 | [0.006769, 0.007051] (95%) | – | – | 5 | mean over seeds, t-interval |

### i3a: At tariffs 0.1-0.4 the corner interaction is positive for every confidence standard

Section 5.1, paragraph 3; Figure 1(a). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['t=0.1 q=0.6', 't=0.1 q=0.7', 't=0.1 q=0.8', 't=0.1 q=0.85', 't=0.1 q=0.9', 't=0.1 q=0.95', 't=0.2 q=0.6', 't=0.2 q=0.7', 't=0.2 q=0.8', 't=0.2 q=0.85', 't=0.2 q=0.9', 't=0.2 q=0.95', 't=0.3 q=0.6', 't=0.3 q=0.7', 't=0.3 q=0.8', 't=0.3 q=0.85', 't=0.3 q=0.9', 't=0.3 q=0.95', 't=0.4 q=0.6', 't=0.4 q=0.7', 't=0.4 q=0.8', 't=0.4 q=0.85', 't=0.4 q=0.9', 't=0.4 q=0.95'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| t=0.1 q=0.6 | 0.278 | [0.1022, 0.4537] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.1 q=0.7 | 0.4498 | [0.3477, 0.5519] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.1 q=0.8 | 0.4012 | [0.1861, 0.6162] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.1 q=0.85 | 0.4426 | [0.1679, 0.7172] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.1 q=0.9 | 0.4192 | [0.2772, 0.5613] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.1 q=0.95 | 0.1856 | [0.1242, 0.247] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.2 q=0.6 | 0.4766 | [0.3885, 0.5647] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.2 q=0.7 | 0.5116 | [0.4605, 0.5626] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.2 q=0.8 | 0.4717 | [0.4045, 0.5388] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.2 q=0.85 | 0.4654 | [0.3253, 0.6055] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.2 q=0.9 | 0.4283 | [0.2723, 0.5843] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.2 q=0.95 | 0.3664 | [0.2865, 0.4463] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.3 q=0.6 | 0.2105 | [0.1707, 0.2504] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.3 q=0.7 | 0.1828 | [0.1402, 0.2255] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.3 q=0.8 | 0.2011 | [0.1746, 0.2276] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.3 q=0.85 | 0.229 | [0.2107, 0.2473] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.3 q=0.9 | 0.271 | [0.2671, 0.2748] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.3 q=0.95 | 0.3229 | [0.2862, 0.3597] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.4 q=0.6 | 0.08001 | [0.06216, 0.09786] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.4 q=0.7 | 0.0286 | [-0.005185, 0.06238] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.4 q=0.8 | 0.02907 | [-0.003075, 0.06121] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.4 q=0.85 | 0.04373 | [0.0173, 0.07016] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.4 q=0.9 | 0.07481 | [0.05461, 0.09501] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.4 q=0.95 | 0.1252 | [0.1157, 0.1347] (95%) | – | – | 3 | mean over seeds, t-interval |

### i3b: At tariffs 0.5-0.6 with standards of 0.8 and above the corner interaction is negative

Section 5.1, paragraph 3; Figure 1(a). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['t=0.5 q=0.8', 't=0.5 q=0.85', 't=0.5 q=0.9', 't=0.5 q=0.95', 't=0.6 q=0.8', 't=0.6 q=0.85', 't=0.6 q=0.9', 't=0.6 q=0.95'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| t=0.5 q=0.8 | -0.02581 | [-0.04107, -0.01055] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.5 q=0.85 | -0.03843 | [-0.05535, -0.02151] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.5 q=0.9 | -0.04347 | [-0.05793, -0.02901] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.5 q=0.95 | -0.03548 | [-0.04987, -0.02109] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.6 q=0.8 | -0.02046 | [-0.03244, -0.008469] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.6 q=0.85 | -0.03733 | [-0.04743, -0.02724] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.6 q=0.9 | -0.0545 | [-0.06169, -0.04732] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=0.6 q=0.95 | -0.07816 | [-0.08525, -0.07106] (95%) | – | – | 3 | mean over seeds, t-interval |

### i3c: From a tariff of 1.0 up the corner interaction is negligible

Section 5.1, paragraph 3; Figure 1(a). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['t=1 q=0.6', 't=1 q=0.7', 't=1 q=0.8', 't=1 q=0.85', 't=1 q=0.9', 't=1 q=0.95', 't=1.26 q=0.6', 't=1.26 q=0.7', 't=1.26 q=0.8', 't=1.26 q=0.85', 't=1.26 q=0.9', 't=1.26 q=0.95'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| t=1 q=0.6 | 7.401e-17 | [-2.444e-16, 3.925e-16] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1 q=0.7 | 6.551e-06 | [-2.164e-05, 3.474e-05] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1 q=0.8 | 1.228e-05 | [-1.871e-05, 4.328e-05] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1 q=0.85 | 2.468e-05 | [-1.644e-05, 6.58e-05] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1 q=0.9 | 2.707e-05 | [-8.976e-06, 6.312e-05] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1 q=0.95 | 5.186e-05 | [-5.863e-05, 0.0001623] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1.26 q=0.6 | 0 | [0, 0] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1.26 q=0.7 | 0 | [0, 0] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1.26 q=0.8 | 0 | [0, 0] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1.26 q=0.85 | 0 | [0, 0] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1.26 q=0.9 | 0 | [0, 0] (95%) | – | – | 3 | mean over seeds, t-interval |
| t=1.26 q=0.95 | 0 | [0, 0] (95%) | – | – | 3 | mean over seeds, t-interval |

### i4: Corner interaction of regret against that of recognized flexibility over origin x lanes (complements would make regret's negative)

Section 5.1, paragraph 1. Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['regret corner interaction', 'R corner interaction'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| regret corner interaction | 0.0286 | [0.02081, 0.0364] (95%) | – | – | 5 | mean over seeds, t-interval |
| R corner interaction | -0.02873 | [-0.03651, -0.02095] (95%) | – | – | 5 | mean over seeds, t-interval |

### p1: Correctly recognized value against recognized value for sourcing switches at baseline, and the share confidently dismissed (R minus R_correct)

Section 5.1 or 5.3 (to be added). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['R baseline', 'R_correct baseline', 'R minus R_correct baseline'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| R baseline | 0.3953 | [0.3886, 0.4021] (95%) | – | – | 5 | mean over seeds, t-interval |
| R_correct baseline | 0.3865 | [0.3799, 0.3931] (95%) | – | – | 5 | mean over seeds, t-interval |
| R minus R_correct baseline | 0.008845 | [0.007431, 0.01026] (95%) | – | – | 5 | mean over seeds, t-interval |

### p2: Corner interaction of R_correct over origin x lanes, against that of R (robustness of the interaction result to the recognition definition)

Section 5.1 (to be added). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['R corner interaction (U x L)', 'R_correct corner interaction (U x L)'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| R corner interaction (U x L) | -0.02873 | [-0.03651, -0.02095] (95%) | – | – | 5 | mean over seeds, t-interval |
| R_correct corner interaction (U x L) | -0.02856 | [-0.03599, -0.02113] (95%) | – | – | 5 | mean over seeds, t-interval |

### p3: Each partial channel to procurement changes the recognized share of sourcing switches relative to the partitioned case (table rows)

Section 5.3; Table 1 (to be replaced). Type: batch. Module: seeds. Alpha 0.05, two-sided (Two-sided by default; the stated direction is recorded and checked separately.). Correction: holm.

Decided test by test: separate claims: each test is decided on its own adjusted p-value.

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| partitioned (S) vs origin (S+U) | -0.4049 | [-0.4083, -0.4015] (95%) | 4.919e-10 | 2.459e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs lane (S+L) | -0.0473 | [-0.05545, -0.03915] (95%) | 8.686e-05 | 0.0001737 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs facility (S+F) | -0.026 | [-0.03089, -0.02112] (95%) | 0.0001223 | 0.0001737 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs origin and lane (S+U+L) | -0.4405 | [-0.4464, -0.4347] (95%) | 3.154e-09 | 1.261e-08 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs integrated (S+U+L+F) | -0.4592 | [-0.4658, -0.4526] (95%) | 4.352e-09 | 1.306e-08 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |

Warnings:
- the paired t-test over a few seeds is liberal when the seed-to-seed differences are skewed, which 3 to 10 seeds cannot reveal: in the release simulations it rejected 11.4% (3 seeds) and 9.9% (10 seeds) of the time at alpha 5% with no difference, against about 5% for normal differences

### p4: Each partial channel changes correctly recognized sourcing value relative to the partitioned case (table rows)

Section 5.3; Table 1 (to be replaced). Type: batch. Module: seeds. Alpha 0.05, two-sided (Two-sided by default; the stated direction is recorded and checked separately.). Correction: holm.

Decided test by test: separate claims: each test is decided on its own adjusted p-value.

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| partitioned (S) vs origin (S+U) | -0.391 | [-0.3939, -0.3882] (95%) | 2.796e-10 | 1.398e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs lane (S+L) | -0.04782 | [-0.05623, -0.03942] (95%) | 9.377e-05 | 0.0001875 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs facility (S+F) | -0.02633 | [-0.03117, -0.02149] (95%) | 0.000112 | 0.0001875 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs origin and lane (S+U+L) | -0.4269 | [-0.4328, -0.4209] (95%) | 3.737e-09 | 1.495e-08 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs integrated (S+U+L+F) | -0.4451 | [-0.4515, -0.4386] (95%) | 4.393e-09 | 1.495e-08 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |

Warnings:
- the paired t-test over a few seeds is liberal when the seed-to-seed differences are skewed, which 3 to 10 seeds cannot reveal: in the release simulations it rejected 11.4% (3 seeds) and 9.9% (10 seeds) of the time at alpha 5% with no difference, against about 5% for normal differences

### p5: Each partial channel changes sourcing regret relative to the partitioned case (table rows)

Section 5.3; Table 1 (to be replaced). Type: batch. Module: seeds. Alpha 0.05, two-sided (Two-sided by default; the stated direction is recorded and checked separately.). Correction: holm.

Decided test by test: separate claims: each test is decided on its own adjusted p-value.

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| partitioned (S) vs origin (S+U) | 0.3768 | [0.3744, 0.3792] (95%) | 1.602e-10 | 8.011e-10 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs lane (S+L) | 0.04929 | [0.04082, 0.05776] (95%) | 8.595e-05 | 0.0001704 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs facility (S+F) | 0.02703 | [0.02239, 0.03166] (95%) | 8.518e-05 | 0.0001704 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs origin and lane (S+U+L) | 0.4129 | [0.4071, 0.4188] (95%) | 4.103e-09 | 1.231e-08 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| partitioned (S) vs integrated (S+U+L+F) | 0.4312 | [0.4256, 0.4368] (95%) | 2.891e-09 | 1.156e-08 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |

Warnings:
- the paired t-test over a few seeds is liberal when the seed-to-seed differences are skewed, which 3 to 10 seeds cannot reveal: in the release simulations it rejected 11.4% (3 seeds) and 9.9% (10 seeds) of the time at alpha 5% with no difference, against about 5% for normal differences

### p6: Share of the full integration gain in recognized sourcing value recovered by each partial channel

Section 5.3; Table 1 (to be replaced). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['origin (S+U)', 'lane (S+L)', 'facility (S+F)', 'origin and lane (S+U+L)'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| origin (S+U) | 0.8819 | [0.8748, 0.8889] (95%) | – | – | 5 | mean over seeds, t-interval |
| lane (S+L) | 0.103 | [0.08594, 0.12] (95%) | – | – | 5 | mean over seeds, t-interval |
| facility (S+F) | 0.05665 | [0.04577, 0.06754] (95%) | – | – | 5 | mean over seeds, t-interval |
| origin and lane (S+U+L) | 0.9594 | [0.9534, 0.9654] (95%) | – | – | 5 | mean over seeds, t-interval |

### p7: Share of the full integration gain in correctly recognized sourcing value recovered by each partial channel

Section 5.3; Table 1 (to be replaced). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['origin (S+U)', 'lane (S+L)', 'facility (S+F)', 'origin and lane (S+U+L)'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| origin (S+U) | 0.8787 | [0.8704, 0.8871] (95%) | – | – | 5 | mean over seeds, t-interval |
| lane (S+L) | 0.1074 | [0.08945, 0.1253] (95%) | – | – | 5 | mean over seeds, t-interval |
| facility (S+F) | 0.05919 | [0.04805, 0.07032] (95%) | – | – | 5 | mean over seeds, t-interval |
| origin and lane (S+U+L) | 0.9592 | [0.9523, 0.966] (95%) | – | – | 5 | mean over seeds, t-interval |

### s1: Partitioning lowers the recognized share of sourcing switches at every observability level

Supplementary results (original Table 1). Type: all-of. Module: seeds. Alpha 0.05, two-sided (Two-sided by default; the stated direction is recorded and checked separately.). Correction: none.

**Supported** by the declared analysis: intersection-union: every test at the full alpha, in the stated direction; the claim's p is the largest.
Claim p-value (intersection-union): 4.352e-09.

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| integrated vs partitioned on 0.5 | 0.3432 | [0.3394, 0.347] (95%) | 1.513e-09 | 1.513e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| integrated vs partitioned on 0.7 | 0.4592 | [0.4526, 0.4658] (95%) | 4.352e-09 | 4.352e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| integrated vs partitioned on 0.9 | 0.5826 | [0.5763, 0.5889] (95%) | 1.383e-09 | 1.383e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |

Warnings:
- the paired t-test over a few seeds is liberal when the seed-to-seed differences are skewed, which 3 to 10 seeds cannot reveal: in the release simulations it rejected 11.4% (3 seeds) and 9.9% (10 seeds) of the time at alpha 5% with no difference, against about 5% for normal differences

### s2: Partitioning raises regret at every observability level

Supplementary results (original Table 1). Type: all-of. Module: seeds. Alpha 0.05, two-sided (Two-sided by default; the stated direction is recorded and checked separately.). Correction: none.

**Supported** by the declared analysis: intersection-union: every test at the full alpha, in the stated direction; the claim's p is the largest.
Claim p-value (intersection-union): 7.941e-09.

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| integrated vs partitioned on 0.5 | -0.2142 | [-0.2157, -0.2127] (95%) | 2.514e-10 | 2.514e-10 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| integrated vs partitioned on 0.7 | -0.29 | [-0.2934, -0.2866] (95%) | 1.9e-09 | 1.9e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| integrated vs partitioned on 0.9 | -0.377 | [-0.3833, -0.3707] (95%) | 7.941e-09 | 7.941e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |

Warnings:
- the paired t-test over a few seeds is liberal when the seed-to-seed differences are skewed, which 3 to 10 seeds cannot reveal: in the release simulations it rejected 11.4% (3 seeds) and 9.9% (10 seeds) of the time at alpha 5% with no difference, against about 5% for normal differences

### s3: Partitioning lowers recognized lane changes at every observability level

Supplementary results (original Table 1). Type: all-of. Module: seeds. Alpha 0.05, two-sided (Two-sided by default; the stated direction is recorded and checked separately.). Correction: none.

**Supported** by the declared analysis: intersection-union: every test at the full alpha, in the stated direction; the claim's p is the largest.
Claim p-value (intersection-union): 2.881e-06.

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| integrated vs partitioned on 0.5 | 0.08517 | [0.07894, 0.09141] (95%) | 2.881e-06 | 2.881e-06 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| integrated vs partitioned on 0.7 | 0.1056 | [0.1019, 0.1093] (95%) | 1.476e-07 | 1.476e-07 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| integrated vs partitioned on 0.9 | 0.1225 | [0.1204, 0.1245] (95%) | 8.294e-09 | 8.294e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |

Warnings:
- the paired t-test over a few seeds is liberal when the seed-to-seed differences are skewed, which 3 to 10 seeds cannot reveal: in the release simulations it rejected 11.4% (3 seeds) and 9.9% (10 seeds) of the time at alpha 5% with no difference, against about 5% for normal differences

### s4: Partitioning raises the flow share of exercised value at every observability level

Supplementary results (original Table 1). Type: all-of. Module: seeds. Alpha 0.05, two-sided (Two-sided by default; the stated direction is recorded and checked separately.). Correction: none.

**Supported** by the declared analysis: intersection-union: every test at the full alpha, in the stated direction; the claim's p is the largest.
Claim p-value (intersection-union): 1.072e-08.

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| integrated vs partitioned on 0.5 | -0.1362 | [-0.138, -0.1345] (95%) | 2.554e-09 | 2.554e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| integrated vs partitioned on 0.7 | -0.1468 | [-0.1494, -0.1441] (95%) | 1.072e-08 | 1.072e-08 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| integrated vs partitioned on 0.9 | -0.1567 | [-0.1593, -0.154] (95%) | 7.696e-09 | 7.696e-09 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |

Warnings:
- the paired t-test over a few seeds is liberal when the seed-to-seed differences are skewed, which 3 to 10 seeds cannot reveal: in the release simulations it rejected 11.4% (3 seeds) and 9.9% (10 seeds) of the time at alpha 5% with no difference, against about 5% for normal differences

### r1: Corner interaction of origin x lanes for sourcing switches over 20 seeds, and separately over the original 5 and the 15 new seeds

Section 5.1 (to be revised). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['all 20 seeds', 'original seeds', 'new seeds'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| all 20 seeds | -0.02819 | [-0.03043, -0.02596] (95%) | – | – | 20 | mean over seeds, t-interval |
| original seeds | -0.02873 | [-0.03651, -0.02095] (95%) | – | – | 5 | mean over seeds, t-interval |
| new seeds | -0.02801 | [-0.03046, -0.02556] (95%) | – | – | 15 | mean over seeds, t-interval |

### r2: Local cross-differences of the origin x lanes grid, cell by cell over 20 seeds

Section 5.1 (to be revised). Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['U=0 L=0', 'U=0 L=0.1', 'U=0 L=0.2', 'U=0 L=0.3', 'U=0 L=0.4', 'U=0 L=0.5', 'U=0 L=0.6', 'U=0 L=0.7', 'U=0 L=0.8', 'U=0 L=0.9', 'U=0.1 L=0', 'U=0.1 L=0.1', 'U=0.1 L=0.2', 'U=0.1 L=0.3', 'U=0.1 L=0.4', 'U=0.1 L=0.5', 'U=0.1 L=0.6', 'U=0.1 L=0.7', 'U=0.1 L=0.8', 'U=0.1 L=0.9', 'U=0.2 L=0', 'U=0.2 L=0.1', 'U=0.2 L=0.2', 'U=0.2 L=0.3', 'U=0.2 L=0.4', 'U=0.2 L=0.5', 'U=0.2 L=0.6', 'U=0.2 L=0.7', 'U=0.2 L=0.8', 'U=0.2 L=0.9', 'U=0.3 L=0', 'U=0.3 L=0.1', 'U=0.3 L=0.2', 'U=0.3 L=0.3', 'U=0.3 L=0.4', 'U=0.3 L=0.5', 'U=0.3 L=0.6', 'U=0.3 L=0.7', 'U=0.3 L=0.8', 'U=0.3 L=0.9', 'U=0.4 L=0', 'U=0.4 L=0.1', 'U=0.4 L=0.2', 'U=0.4 L=0.3', 'U=0.4 L=0.4', 'U=0.4 L=0.5', 'U=0.4 L=0.6', 'U=0.4 L=0.7', 'U=0.4 L=0.8', 'U=0.4 L=0.9', 'U=0.5 L=0', 'U=0.5 L=0.1', 'U=0.5 L=0.2', 'U=0.5 L=0.3', 'U=0.5 L=0.4', 'U=0.5 L=0.5', 'U=0.5 L=0.6', 'U=0.5 L=0.7', 'U=0.5 L=0.8', 'U=0.5 L=0.9', 'U=0.6 L=0', 'U=0.6 L=0.1', 'U=0.6 L=0.2', 'U=0.6 L=0.3', 'U=0.6 L=0.4', 'U=0.6 L=0.5', 'U=0.6 L=0.6', 'U=0.6 L=0.7', 'U=0.6 L=0.8', 'U=0.6 L=0.9', 'U=0.7 L=0', 'U=0.7 L=0.1', 'U=0.7 L=0.2', 'U=0.7 L=0.3', 'U=0.7 L=0.4', 'U=0.7 L=0.5', 'U=0.7 L=0.6', 'U=0.7 L=0.7', 'U=0.7 L=0.8', 'U=0.7 L=0.9', 'U=0.8 L=0', 'U=0.8 L=0.1', 'U=0.8 L=0.2', 'U=0.8 L=0.3', 'U=0.8 L=0.4', 'U=0.8 L=0.5', 'U=0.8 L=0.6', 'U=0.8 L=0.7', 'U=0.8 L=0.8', 'U=0.8 L=0.9', 'U=0.9 L=0', 'U=0.9 L=0.1', 'U=0.9 L=0.2', 'U=0.9 L=0.3', 'U=0.9 L=0.4', 'U=0.9 L=0.5', 'U=0.9 L=0.6', 'U=0.9 L=0.7', 'U=0.9 L=0.8', 'U=0.9 L=0.9'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| U=0 L=0 | -0.0007936 | [-0.002124, 0.0005365] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0 L=0.1 | -0.001173 | [-0.002326, -1.976e-05] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0 L=0.2 | -0.001629 | [-0.002554, -0.0007043] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0 L=0.3 | -0.001171 | [-0.002344, 2.733e-06] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0 L=0.4 | -0.0004773 | [-0.001565, 0.0006105] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0 L=0.5 | -0.001815 | [-0.002679, -0.0009505] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0 L=0.6 | -0.001263 | [-0.002245, -0.0002807] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0 L=0.7 | -0.001637 | [-0.002432, -0.0008411] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0 L=0.8 | -0.0014 | [-0.002452, -0.000348] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0 L=0.9 | -0.001706 | [-0.002807, -0.0006063] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0 | -0.0006182 | [-0.001703, 0.0004667] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0.1 | 0.0002343 | [-0.0006574, 0.001126] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0.2 | 0.0002114 | [-0.0007049, 0.001128] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0.3 | 6.211e-05 | [-0.001033, 0.001157] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0.4 | -0.001057 | [-0.001875, -0.0002388] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0.5 | -0.0006107 | [-0.001428, 0.000207] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0.6 | -0.001046 | [-0.001753, -0.0003387] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0.7 | -0.0002711 | [-0.0008187, 0.0002765] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0.8 | -0.0005187 | [-0.001342, 0.0003048] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.1 L=0.9 | -0.0007434 | [-0.001484, -2.769e-06] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0 | -0.0002 | [-0.001176, 0.0007764] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0.1 | -0.0002913 | [-0.001026, 0.0004437] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0.2 | 4.384e-05 | [-0.0006638, 0.0007514] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0.3 | -0.0002374 | [-0.00107, 0.0005952] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0.4 | 8.207e-06 | [-0.0008046, 0.000821] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0.5 | 2.444e-05 | [-0.0006627, 0.0007116] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0.6 | -0.0001202 | [-0.0008559, 0.0006154] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0.7 | 0.0001552 | [-0.0008053, 0.001116] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0.8 | 2.126e-05 | [-0.0005171, 0.0005596] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.2 L=0.9 | 0.0001525 | [-0.001089, 0.001394] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0 | -0.0003242 | [-0.001632, 0.0009837] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0.1 | 0.000199 | [-0.0005389, 0.0009369] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0.2 | -2.733e-05 | [-0.0008922, 0.0008375] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0.3 | -0.0003817 | [-0.0009857, 0.0002222] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0.4 | 0.0001694 | [-0.0004994, 0.0008381] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0.5 | 0.000615 | [-5.808e-05, 0.001288] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0.6 | 0.0006782 | [-8.098e-05, 0.001437] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0.7 | -0.0002479 | [-0.00112, 0.000624] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0.8 | 0.0003923 | [-0.0004806, 0.001265] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.3 L=0.9 | 0.0002092 | [-0.001077, 0.001496] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0 | 0.0003422 | [-0.0005622, 0.001247] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0.1 | 0.0004827 | [-0.000178, 0.001143] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0.2 | 0.0002349 | [-0.0007747, 0.001245] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0.3 | 0.0007953 | [0.0001855, 0.001405] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0.4 | -0.0003359 | [-0.000975, 0.0003032] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0.5 | -0.0003247 | [-0.001068, 0.0004183] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0.6 | -0.000197 | [-0.0007327, 0.0003386] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0.7 | 3.697e-05 | [-0.0005768, 0.0006508] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0.8 | -0.0002273 | [-0.001116, 0.0006618] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.4 L=0.9 | 0.0006375 | [-0.0006304, 0.001905] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0 | -0.000228 | [-0.001319, 0.0008627] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0.1 | -0.0004163 | [-0.001167, 0.0003348] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0.2 | -3.163e-05 | [-0.0007209, 0.0006576] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0.3 | -0.0003054 | [-0.00106, 0.0004497] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0.4 | 0.0007106 | [0.0001259, 0.001295] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0.5 | 0.0001167 | [-0.000796, 0.001029] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0.6 | -0.0001737 | [-0.0009838, 0.0006364] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0.7 | 0.0001255 | [-0.0005765, 0.0008274] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0.8 | 0.0002512 | [-0.0005288, 0.001031] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.5 L=0.9 | -0.0009712 | [-0.001743, -0.0001992] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0 | 0.0002017 | [-0.0008002, 0.001204] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0.1 | -5.697e-05 | [-0.0009092, 0.0007953] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0.2 | -0.0003627 | [-0.000925, 0.0001996] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0.3 | 5.047e-05 | [-0.0004986, 0.0005995] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0.4 | -0.0006709 | [-0.00145, 0.0001082] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0.5 | 0.0003736 | [-0.0004834, 0.001231] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0.6 | 0.0001802 | [-0.0005548, 0.0009152] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0.7 | -0.0004894 | [-0.001024, 4.5e-05] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0.8 | -0.0001745 | [-0.0008334, 0.0004843] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.6 L=0.9 | 0.0002255 | [-0.0005107, 0.0009618] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0 | -0.0004314 | [-0.001239, 0.0003759] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0.1 | 6.984e-05 | [-0.0006576, 0.0007973] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0.2 | 0.000397 | [-0.0001546, 0.0009486] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0.3 | -0.0004541 | [-0.001179, 0.0002706] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0.4 | 0.0001161 | [-0.0007531, 0.0009853] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0.5 | -0.0006655 | [-0.001307, -2.438e-05] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0.6 | -0.0003399 | [-0.0009513, 0.0002715] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0.7 | 0.0001842 | [-0.0003323, 0.0007007] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0.8 | 0.0002121 | [-0.0004508, 0.000875] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.7 L=0.9 | -0.000713 | [-0.001379, -4.699e-05] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0 | 7.755e-05 | [-0.0008348, 0.0009899] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0.1 | -0.000125 | [-0.0008774, 0.0006274] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0.2 | -0.0005695 | [-0.001257, 0.0001182] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0.3 | -0.0002533 | [-0.000839, 0.0003324] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0.4 | 1.768e-05 | [-0.0005459, 0.0005813] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0.5 | -0.0001613 | [-0.0006438, 0.0003211] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0.6 | -0.0001613 | [-0.0006658, 0.0003431] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0.7 | -0.0004806 | [-0.001029, 6.749e-05] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0.8 | -0.0007051 | [-0.001289, -0.0001211] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.8 L=0.9 | -0.0001234 | [-0.0009195, 0.0006726] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0 | -0.001066 | [-0.001793, -0.0003395] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0.1 | -0.00133 | [-0.001919, -0.0007405] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0.2 | -0.0008128 | [-0.001217, -0.0004088] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0.3 | -0.0004737 | [-0.0008753, -7.209e-05] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0.4 | -0.000931 | [-0.001383, -0.0004794] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0.5 | -0.0006229 | [-0.001058, -0.0001878] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0.6 | -0.0006322 | [-0.0009945, -0.0002699] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0.7 | -0.0005314 | [-0.0009829, -7.984e-05] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0.8 | -0.0007717 | [-0.001204, -0.000339] (95%) | – | – | 20 | mean over seeds, t-interval |
| U=0.9 L=0.9 | -0.0001269 | [-0.0008847, 0.0006309] (95%) | – | – | 20 | mean over seeds, t-interval |

### r3: Corner interaction with 80,000 options per type against 20,000, on the same 5 seeds

Section 5.1 or supplementary. Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['20,000 options', '80,000 options'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| 20,000 options | -0.02873 | [-0.03651, -0.02095] (95%) | – | – | 5 | mean over seeds, t-interval |
| 80,000 options | -0.02861 | [-0.03138, -0.02584] (95%) | – | – | 5 | mean over seeds, t-interval |

### r4: Mean absolute local interaction on the resolution-free scale |Delta|/h^2, at grid steps 0.2, 0.1 and 0.05

Supplementary. Type: single. Module: seeds. Alpha 0.05, two-sided (No direction is tested; the interval is two-sided.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['h=0.2', 'h=0.1', 'h=0.05'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| h=0.2 | 0.05733 | [0.04818, 0.06648] (95%) | – | – | 5 | mean over seeds, t-interval |
| h=0.1 | 0.1356 | [0.1289, 0.1424] (95%) | – | – | 5 | mean over seeds, t-interval |
| h=0.05 | 0.3618 | [0.3405, 0.3832] (95%) | – | – | 5 | mean over seeds, t-interval |

### d1: Difference between the gains in recognized sourcing value from sharing origin and from sharing lane information with procurement, at each tested duty on a non-qualifying alternative source (follow-up sensitivity analysis)

Section 5.3, Table 2; Section 6. Type: single. Module: seeds. Alpha 0.05, two-sided (Table 2 reports two-sided pointwise intervals; no direction is tested.). Correction: none.

Decided test by test: a single claim needs exactly one test, got 6.

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| origin (S+U) vs lane (S+L) on 0% | -1.682 | [-1.775, -1.589] (95%) | 9.246e-07 | 9.246e-07 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| origin (S+U) vs lane (S+L) on 5% | -1.528 | [-1.601, -1.456] (95%) | 5.19e-07 | 5.19e-07 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| origin (S+U) vs lane (S+L) on 10% | 1.489 | [1.135, 1.843] (95%) | 0.0003059 | 0.0003059 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| origin (S+U) vs lane (S+L) on 15% | 9.111 | [8.631, 9.591] (95%) | 7.767e-07 | 7.767e-07 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| origin (S+U) vs lane (S+L) on 20% | 21.66 | [21.09, 22.24] (95%) | 5e-08 | 5e-08 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |
| origin (S+U) vs lane (S+L) on 25% | 35.76 | [34.94, 36.59] (95%) | 2.859e-08 | 2.859e-08 | 5 | paired t-test over 5 shared seeds, t-interval for the mean difference |

Warnings:
- the paired t-test over a few seeds is liberal when the seed-to-seed differences are skewed, which 3 to 10 seeds cannot reveal: in the release simulations it rejected 11.4% (3 seeds) and 9.9% (10 seeds) of the time at alpha 5% with no difference, against about 5% for normal differences

### d2: Corner interaction of recognition probability P (share of sourcing options with a confident judgment) and of recognized sourcing value R at the four baseline origin-lane corners, and their within-seed difference (follow-up)

Follow-up report runs/2026-12-09-corner-recognition (candidate sentence for Section 5.1). Type: single. Module: seeds. Alpha 0.05, two-sided (The decision rule reads each sign from whether the two-sided 95% interval lies entirely above or below zero; no direction is tested.). Correction: none.

Decided test by test: estimates only, no test: read the estimates and intervals (and any declared threshold) below.
Tests that produced no p-value: ['Delta P (share of sourcing options)', 'Delta R (share of full-information sourcing value)', 'Delta R minus Delta P'].

| Test | Estimate | Interval | p raw | p adjusted | n | Method |
|---|---|---|---|---|---|---|
| Delta P (share of sourcing options) | 0.02096 | [0.0173, 0.02462] (95%) | – | – | 5 | mean over seeds, t-interval |
| Delta R (share of full-information sourcing value) | -0.02873 | [-0.03651, -0.02095] (95%) | – | – | 5 | mean over seeds, t-interval |
| Delta R minus Delta P | -0.04969 | [-0.05432, -0.04506] (95%) | – | – | 5 | mean over seeds, t-interval |

## Provenance

Statistical analyses were conducted using stats-desk 0.1.0 with AI-assisted computational execution through Claude Code, following an analysis plan approved and locked by the author.

- `interact`: model/results/r2_interaction_perseed.csv (sha256 4b5540be85be)
- `e7corner`: model/results/r2_e7_corner_perseed.csv (sha256 de8ed899a504)
- `e8corner`: model/results/r2_e8_corner_long.csv (sha256 c9e2ef7bce59)
- `rcorrect`: model/results/r2_rcorrect_long.csv (sha256 630a9d27dfbf)
- `partial`: model/results/r2_channels_perseed.csv (sha256 6e13325c66ee)
- `channels`: model/results/e5_perseed.csv (sha256 23e11a760343)
- `seeds20`: stats/data/seeds20_corner_long.csv (sha256 a4922ef96ac4)
- `cells20`: model/results/r3_seeds20_cells.csv (sha256 b1a6b103e90d)
- `bigsample`: stats/data/bigsample_long.csv (sha256 ba82e9b7a5f8)
- `resolution`: stats/data/resolution_long.csv (sha256 1a14b8921bb9)
- `duty`: stats/data/duty_exposure_long.csv (sha256 5e6a950598d0)
- `corner`: stats/data/corner_recognition_long.csv (sha256 23c6951809d0)

Versions: python 3.12.13, numpy 2.5.5, pandas 3.1.1, scipy 1.18.1, statsmodels 0.15.0, pyfixest 0.70.0, stats_desk 0.1.0.
