# ORNL's windowed online CAN masquerade benchmark, run on ROAD with two controls

_Run commands from the repository root. Data, venv and the parse cache live under `.cache/` and are never committed._

**What is ORNL's and what is ours.** The detector code that ran is ORNL's: `code/helpers.py` from `pmoriano/benchmarking-unsupervised-online-IDS-masquerade-attacks` (DOE CODE 141444, MIT, "Copyright (c) 2024 Pablo Moriano"), pinned at `695a24e89dcbeee4b3eb9ef34484e4c731e4bb59`, imported unchanged from `.cache/src/bench-online-695a24e/code/` (blob `0a7d6f50…`, sha256 `43c29fd3…71ca`, clone status clean before and after, `raw/environment.txt`, `raw/unit_checks.json`). Everything in this folder is ours. That includes `shim/signal_based_preprocess_functions.py`, a stand-in for an unpublished ORNL-internal module, written from the reader's inferred rule (B2 to B4 in [the reconstruction](../../../deep-dives/can-online-benchmark/reconstruction.md)), and a one-function `IPython.display` stub. The window grid, labels, per-window scores and the AUC aggregation are ORNL's logic. The driver, crops, controls and statistics are ours.

Date: 2026-11-22 (UTC). Paper: arXiv 2406.13778 (v1 and v3). Spec: `deep-dives/can-online-benchmark/reconstruction.md` (choices B1 to B14, R0 table).

## In plain English

Cars pass messages between their computers on a network called CAN. ORNL published a test of tools that try to spot an attacker faking those messages. We reran one tool, the clustering detector, and got the paper's published numbers.

Then we tried a trick question. We took recordings of normal driving with **no attack in them**, pretended an attack happened at the same moments, and scored the tool again. For four of five attack types, the published score landed inside the range that normal driving gets.

So on this test, a decent score doesn't show that the tool noticed the attack. It might just be reacting to the car doing something different, such as speeding up. That last part is our guess, not something we proved. [INFERRED]

What this doesn't say: that the tool can't work, or that anyone made a mistake. The paper itself says these tools miss some attacks. We used one dataset, one car, 19 sets of normal driving that share nine recordings, and our own stand-in for a part that isn't in the public release. AI agents did the work and the review; no human expert has checked it.

We looked for anyone who had already published this test and didn't find it. The idea is older: seizure researchers did nearly the same thing in 2003. See [prior work](prior-work.md).

## Questions

- **R0.** With the stand-in and the AHC detector, do we reproduce the paper's Table 2 AHC rows (mean, min, max per attack over the 180-cell window grid)? Training on `dyno_drive_basic_long` (code-path default) or `highway_street_driving_long` (paper text); zero-order hold or linear interpolation at 100 Hz.
- **Q1 (null band).** Run the identical pipeline on clean benign crops matched in length, each labelled with its attack's own injection interval. Do Table 2's means and maxima fall inside that null distribution?
- **Q2 (pre-injection control).** Score each attack capture's pre-injection segment with a fake interval scaled to the segment. Same comparison.
- **Q3.** The same for ORNL's correlation detector ("Matrix Correlation Correlation").

## Result in brief

1. **R0 reproduces exactly, but only with the paper's training capture.** Trained on `highway_street_driving_long` with zero-order hold, ORNL's AHC code on ROAD's released files matches every printed Table 2 AHC value. Means, standard deviations and medians agree within 1.9e-4, minima and maxima are identical; locations match the notebook in 9 of 10 (the tenth a tie at 1.00) and the printed table in 8 of 10, since Table 2 prints the max_speedometer minimum at (300, 100) where the notebook and this run give (300, 110). The correlation detector also reproduces its notebook rows (within 4.8e-4). Trained on `dyno_drive_basic_long`, the reader's code-path default, it does not (|Δμ| up to 0.34). So the reader's B5 inference was wrong and the paper's text is right. Linear interpolation also misses (|Δμ| 0.008 to 0.039), and ORNL's printed 100 Hz training matrix matches hold to within 6.5e-6 over 700 cells.
2. **Q1: the clustering (AHC) column of Table 2 is mostly inside the clean-data null.** Over 19 full-grid replicates of length-matched benign crops, the per-type null bands for μ (5th to 95th percentile) span 0.20 to 0.51 in width and straddle 0.5. Table 2's μ is inside the band for 4 of 5 attack types. The exception is reverse_light_off (0.612, above all 19 null replicates, so empirical p = 0.05, the smallest 19 replicates can give). Table 2's maxima are at or below the null 95th percentile for 4 of 5 types. The paper's headline "mean of per-attack maxima" 0.732 has an empirical p of 0.15 (null 95th percentile 0.745). Falling inside the band does not mean the detector senses nothing: with 0 of 19 clean sets above a score, the true rate could still be about 18% (95% exact interval).
3. **Q2: for the three 0xD0 attacks, sessions with no injection score like the attacks.** On pre-injection segments with a scaled fake interval (full grid), per-type μ is 0.81 / 0.57 / 0.49 / 0.60 / 0.60 (correlated, coolant, speedometer, light off, light on). The real attacks score 0.35 / 0.67 / 0.49 / 0.61 / 0.60. For the three 0xD0 attack types, the clean part of the same sessions lands within 0.015 of the real AUC. The speedometer match says little, because both scores are near 0.5. The group includes reverse_light_off, the one Q1 outlier. This points to the session itself, not the injected frames, as what lifts reverse_light_off above the benign-crop null [INFERRED].
4. **Q3: one candidate signal.** The correlation detector's correlated-attack μ (0.726, reduced grid) is above all 20 of its null replicates (p = 0.048), and its pre-injection control (0.58, on only 4 cells) does not reach it. Its speedometer μ (0.317) is below all 20, in the anti-detector direction. With 10 type-by-detector tests at a floor p of about 0.05, one or two such extremes are expected by chance. Correlated plus correlation detector is a lead, not a finding.

The windowed design does not have the whole-capture length confound, since every window is compared with one fixed reference at a fixed length. It has a related problem instead. Within-capture AUC contrasts driving phases inside one short dyno session, and clean data with the same label geometry produces Table-2-sized AUCs.

The general method is not new. A 2003 seizure-prediction study scored event-free data with 19 sets of moved labels, and a 2026 paper shows that drifting scores can reach a high AUC by luck. Links are in [prior work](prior-work.md).

## Prediction ordering

Predictions are in [predictions.md](predictions.md), written at 2026-11-22T02:37Z before this lab's venv existed and before any lab script was written or run. `raw/predictions.sha256` records SHA-256 `5525fb7b…c95acb` at 02:37:40Z. The file was made read-only at 02:55:17Z with unchanged content (re-hash in the same file). The data extraction and parse cache predate this lab (prior rounds). The reader's scratchpad checks were the only earlier contact with this pipeline, and their results were known when the predictions were written. `raw/run_log.txt` timestamps every step. Re-hash with `shasum -a 256 atlas/labs/can-online-benchmark-road/predictions.md`.

## Deviations

Full text with UTC timestamps in `raw/deviations.txt`. In short:

- **D1** Isolation uses `env -i` and `python -s -B` instead of `-I`, because `-I` implies `-E` and would ignore `PYTHONHASHSEED` (B9). `ref.py` and `summarize.py` run with `-I`.
- **D2** ORNL's "3301" at ω=100, δ=1 is the partition count. There are 3300 intervals, with 2186/1114 labels, matching ORNL exactly.
- **D3 (02:51Z, after R0)** The training reference for Q1 to Q3 became `highway_street_driving_long`, the capture that reproduces Table 2, not the pre-registered primary `basic_long`. `basic_long` therefore joins the crop sources.
- **D4** Linear interpolation was rerun with highway training. **D5** Added `check_training_corr.py`.
- **D6** The stand-in's source cache is LRU(2) and tasks are grouped by source, to bound memory. The reduced R0 was rerun after the change: identical AUCs.
- **D7 (after the first Q1 run)** A crop screen was added. 11 of 260 first-draw crops (from `benign_anomaly`, `exercise_all_bits` and `extended_long`) made ORNL's code raise in 154 of 4160 configs. They cover spans where IDs 14 and 208 go silent for 8.7 to 24.9 s, which is not clean driving. A crop is now redrawn unless all 8 fast IDs have no gap over 0.1 s across it (attack captures: at most 0.018 s). The unscreened run is kept (`raw/q1_crops_reduced_s0_unscreened.json.gz`, reproduced by step `q1raw` with identical specs and AUCs). Rejections are counted in every crop output. With the screen, 1 of 44,460 full-grid configs still raised (seed 102, ω=50, δ=10); its cell is dropped by nanmean. The unscreened run is not aggregated by summarize.py; a NaN-tolerant aggregation (referee check) leaves every Q1 verdict unchanged.
- **D8** Two more full-grid null steps (8 replicates each, seeds 101 and 102) were added to the planned 3 (seed 100), because the reduced-grid maxima are biased low; decided after seeing the reduced-grid result, where the headline sat at the null 95th percentile.
- **D9 (Q3)** The first `q3r0` start crashed in `roc_auc_score` with "Input contains NaN" (`common.py` line 182). The traceback went to stderr, which the rerun's `.time` overwrote. The stdout is kept as `raw/q3_corr_attacks_full_failed_start.stdout`. Cause (`raw/diag_corr_nan.json`): tail windows with an empty training intersection, where scipy 1.9.3 `mstats.spearmanr` returns NaN. ORNL's except branch (helpers.py L314 to L327) scores such windows 0, and their metric step cannot take NaN, so NaN is mapped to 0 and counted (`n_nan_scored_0`). There are 136 such windows, the same 136 that the AHC code scores 0 as empty. That scipy 1.5.3 raised here is [INFERRED]. The exact Q3 R0 match supports it.
- Process slips that did not affect results: one run of `check_training_corr.py` crashed at start (SyntaxError, our code), and a second had a header-parsing bug (pandas `...` elision) that produced spurious diffs. Both are fixed and logged. Editing `run.sh` during a batch broke sh's incremental read after the `q1full` step had already finished and logged its end. Large raw JSONs were gzipped after all runs, and the summary regenerates byte for byte.

## Resource caps

Per step (`run.sh`): wall clock 1800 s (`perl alarm` plus `SIGALRM` in the driver), CPU 1800 s per process (`ulimit -t`), processes limited to the user's current count + 16 (`ulimit -u`), 8 pool workers, BLAS/OpenMP threads 1. Memory is capped at 8 GiB through a watchdog that sums the RSS of the driver and all its workers every 0.5 s and kills everything with exit 97 (macOS does not enforce `RLIMIT_AS`). No cap fired. The peak summed RSS was 3.07 GB (`guard.peak_tree_rss_bytes` in each output). The longest step was 857 s (8 full-grid null replicates). Total step wall time was about 50 min, against a budget of about 3 h. One full-grid AHC run over the 13 attacks (182,258 windows) took 110 s. The median time per window was 3.9 ms, against ORNL's reported ~10 ms on an EPYC 7702.

## Setup and reproduce

- macOS 26.6.2 arm64 (Apple M4, 10 cores, 32 GB). Python 3.10.20. The venv `.cache/venv-online` was created with `uv venv --python 3.10.20`, then `uv pip install clusim==0.4 igraph==0.9.9 python-igraph==0.9.9 networkx==3.4.2 numpy==1.23.5 pandas==1.5.3 python-dateutil==3.0.0 pytz==2026.6 scipy==1.9.3 six==1.17.0 texttable==1.7.3 tzdata==2026.6 mpmath==1.4.1 scikit-learn==1.2.2 tqdm` (PyPI only; these are the prior lab's pins plus scikit-learn 1.2.2 and tqdm 4.70.1). Full freeze in `raw/environment.txt`. ORNL's `environment.yaml` pins Python 3.8.12, scipy 1.5.3 and scikit-learn 0.23.2. The exact R0 match shows the differences do not matter for AHC. For the correlation detector they matter only through D9.
- Data: ROAD `signal_extractions/` (Zenodo 10462796, CC BY 4.0), read through the prior lab's parse cache `.cache/data/road/work-clusim/*.npz`, built by `atlas/labs/can-signal-clustering-rebuild/prep.py`. `road.zip` md5 is in `raw/environment.txt`. Benign crops come only from `ambient/metadata.json` keys, never by globbing `ambient/*.csv`, which holds 17 byte-identical attack copies (`raw/unit_checks.json` `crop_sources_in_ambient_keys`).
- Run: `sh atlas/labs/can-online-benchmark-road/run.sh env ref unit b9s0 b9s1 r0 r0hw r0lin tcorr r0hwred r0hwlin q1raw q1 q2s q2sr q2h q1full q1full2 q1full3 diagnan q3r0 q3red q3q1 q3q2 summ`. The order actually run, including the failed starts, is in `raw/run_log.txt`. A rerun writes `<name>.json` next to the committed `<name>.json.gz`, and `summarize.py` prefers the plain file.

| File | What it is |
|---|---|
| `shim/signal_based_preprocess_functions.py` | **our** stand-in: ID filter (median gap < 1/f + 0.005 s, non-constant), zero-order hold (or linear), grid `arange(0, ceil(T_end), 1/f)`, crop specs `src\|t0\|t1\|grid_end` |
| `shim/IPython/display.py` | no-op `display` so ORNL's top-level import works offline |
| `common.py` | guards, the ORNL import (shim first, then the clone's `code/`), per-config task calling `helpers.process_testing_capture_{AHC,correlation}_ROAD`, AUC via `roc_auc_score` |
| `run_grid.py` | driver: attack set, length-matched crops (seeded, screened), pre-injection segments; full (180), reduced (16) or B9 (3) grid |
| `unit_checks.py` → `raw/unit_checks.json` | pin and isolation checks, stand-in shapes and values against ORNL's printed outputs |
| `check_training_corr.py` → `raw/check_training_corr.json` | ORNL's printed 100 Hz training correlation matrix vs ours, hold and linear |
| `ref.py` → `raw/paper_reference.json` | ORNL's stored per-method, per-attack grid statistics from `notebooks/Compute-performance-metrics-ROAD-average.ipynb` (parsed, never executed), which equal Table 2 |
| `diag_corr_nan.py` → `raw/diag_corr_nan.json` | where the correlation detector's NaN scores come from |
| `summarize.py` → `results_r0.csv`, `results_null.csv`, `results.json` | all tables below |

## Results

### Stand-in checks (before any AUC)

`raw/unit_checks.json`: `basic_long` gives (125100, 47) with 35 non-constant columns at 100 Hz and (12510, 337) with 211 at 10 Hz. `correlated_1` gives (3400, 47) with 32, and (340, 344) with 157. All 12 printed cell values stored in `raw/unit_checks.json` match (the reader's scratchpad check covered 20; a referee spot check of 50 printed cells also matched). All 13 attack captures enter with the same 8 IDs (14, 51, 167, 208, 293, 852, 1505, 1760), 25 to 34 non-constant signals each. 0x4E7, the coolant attack's target, is not in the input. `raw/check_training_corr.json`: ORNL's printed 100 Hz matrix (35 signals, 700 cells, deleted notebook `20. …AHC-ROAD-quick` cell 18 at `bf3e3db`) matches hold with max |diff| 6.5e-6, and 683 of 700 cells agree within print rounding. Linear gives max |diff| 0.058, with 56 cells agreeing. So B3 is zero-order hold at 100 Hz too.

### R0: Table 2 AHC rows (`results_r0.csv`, full 180-cell grid)

Δ = ours − paper (paper values are the notebook's unrounded outputs).

| Attack | Paper μ | Δμ basic_long, hold | **Δμ highway, hold** | Δμ highway, linear | Paper min / max | highway, hold: Δmin / Δmax | max location paper / ours |
|---|---|---|---|---|---|---|---|
| correlated | 0.353 | +0.341 | **−1e-7** | +0.008 | 0.151 / 0.603 | 0 / 0 | (300,180) / (300,180) |
| max_engine_coolant | 0.666 | +0.006 | **0** | −0.023 | 0.000 / 1.000 | 0 / 0 | (400,400) / (350,340), tie: 4 cells at 1.00 |
| max_speedometer | 0.495 | −0.210 | **+4e-6** | +0.022 | 0.415 / 0.618 | 0 / 0 | (400,300) / (400,300) |
| reverse_light_off | 0.612 | −0.071 | **+4e-7** | +0.018 | 0.438 / 0.750 | 0 / 0 | (150,140) / (150,140) |
| reverse_light_on | 0.596 | −0.145 | **+6e-5** | +0.039 | 0.514 / 0.689 | 0 / 0 | (400,290) / (400,290) |

Locations are (ω, δ) in samples at 100 Hz. All 5 min locations also match under highway/hold. Basic_long with linear (planned sensitivity) gives Δμ +0.302, +0.062, −0.174, −0.045, −0.106. B12: 0 configs raised on the 13 attack captures. B9: 39 configs rerun at `PYTHONHASHSEED=1` give AUCs identical to seed 0. Correlation detector, highway/hold: every mean, median, min and max matches the notebook (largest |diff| 4.8e-4, on a median). Printed Table 2 gives the correlation light_on minimum as 0.28; the notebook and this run give 0.298.

Per-capture AUC means under highway/hold (`results.json`) run from 0.25 (correlated_1) to 0.80 (reverse_light_on_1) inside one attack family. The coolant maximum of 1.00 comes from 4 large-window cells, where its 26 s capture yields only a handful of windows.

### Q1: null band from length-matched benign crops (`results_null.csv`)

Design: each of the 13 attack captures gets a crop of exactly its own span (grid `ceil(T_end)`) from a dyno benign capture. Sources are `basic_long`, `basic_short`, `benign_anomaly`, `extended_long` (start ≥ 100 s), `extended_short` (≥ 25 s), `drive_radio_infotainment`, `exercise_all_bits` (≥ 150 s), `winter` and `reverse`; idle and highway captures are excluded. The crop start is seeded uniform, time is re-zeroed, the hold carries the bus state into the crop, and the D7 screen applies. Each crop is labelled with its attack's own injection interval, run through ORNL's AHC code with the highway reference, and aggregated exactly as Table 2. One replicate is 13 crops. Empirical p uses (1 + #null ≥ x)/(n + 1).

| Type | Null μ 5% / 50% / 95% (full grid, n=19) | Table 2 μ, p upper | Null max 95% | Table 2 max, p upper | Reduced grid (n=20): null μ 5-95%, our real μ, p upper |
|---|---|---|---|---|---|
| correlated | 0.326 / 0.491 / 0.615 | 0.353, 0.90 (p lower 0.15) | 0.830 | 0.603, 0.85 | 0.380-0.673, 0.330 (below band, p lower 0.048) |
| max_engine_coolant | 0.224 / 0.524 / 0.736 | 0.666, 0.25 | 1.000 | 1.000, 0.25 | 0.298-0.819, 0.698, 0.29 |
| max_speedometer | 0.366 / 0.514 / 0.637 | 0.495, 0.60 | 0.767 | 0.618, 0.50 | 0.385-0.665, 0.497, 0.48 |
| reverse_light_off | 0.371 / 0.444 / 0.595 | **0.612, 0.05** | 0.715 | **0.750, 0.05** | 0.354-0.626, 0.629, 0.048 |
| reverse_light_on | 0.408 / 0.498 / 0.605 | 0.596, 0.15 | 0.719 | 0.689, 0.20 | 0.384-0.628, 0.594, 0.24 |

Headline statistic, the mean over 5 types of the grid maximum: paper 0.732. Full-grid null 5% / 50% / 95% is 0.624 / 0.667 / 0.745, giving p = 0.15. On the reduced grid, our real value is 0.709 against a null 95th percentile of 0.709 (p 0.095).

Dropping replicates' `benign_anomaly` crops changes no band edge by more than 0.03 (`null_mean_p0x_no_anomaly`). The crop screen rejected 40 draws in the reduced run and 47 over the full-grid runs, mostly from `benign_anomaly` (`crop_rejections`). Without the screen, ORNL's code raises on 154 configs (D7), so an unscreened null is not aggregated in Table 2's way (one failed crop blanks its type's cell).

### Q2: pre-injection segments (`results_null.csv` columns `q2_*`, `results.json` `q2_preinj_*`)

Segments are `[0, floor(a))`, 4 s (correlated_3) to 42 s (speedometer_1). Scaled fake interval `[L·a/T, L·b/T]`. Alternative labels: second half = 1. Configs with a single label class are dropped: 581 of 2340 on the full grid (scaled) and 197 (half).

| Type | Real attacks μ (full grid) | Pre-injection, scaled: μ (cells) | Pre-injection, half: μ (cells) | Scaled μ vs Q1 full-grid null, p upper |
|---|---|---|---|---|
| correlated | 0.353 | 0.807 (15) | 0.673 (52) | 0.05 |
| max_engine_coolant | 0.666 | 0.572 (180) | 0.446 (180) | 0.45 |
| max_speedometer | 0.495 | 0.490 (56) | 0.461 (180) | 0.65 |
| reverse_light_off | 0.612 | 0.597 (180) | 0.590 (180) | 0.10 |
| reverse_light_on | 0.596 | 0.596 (180) | 0.703 (180) | 0.15 |

On the reduced grid the scaled values are 0.813 (4 cells), 0.530, 0.481, 0.647 and 0.603. Caveat: the Q1 null is matched to full attack lengths, not to these shorter segments, so the p column is only indicative. The direct comparison is with the real-attack column. For the 0xD0 types, the segment with no injection sits within 0.015 of the real attack.

### Q3: correlation detector (reduced grid, 20 null replicates, same crops)

| Type | Notebook μ (full grid) | Our real μ, reduced | Null μ 5-95% | p upper / p lower | Pre-injection scaled μ (cells) |
|---|---|---|---|---|---|
| correlated | 0.713 | **0.726** | 0.341-0.642 | **0.048** / 1.0 | 0.584 (4) |
| max_engine_coolant | 0.384 | 0.420 | 0.304-0.779 | 0.76 / 0.29 | 0.542 (16) |
| max_speedometer | 0.316 | 0.317 | 0.436-0.563 | 1.0 / **0.048** | 0.586 (10) |
| reverse_light_off | 0.588 | 0.616 | 0.436-0.613 | 0.095 / 0.95 | 0.329 (16) |
| reverse_light_on | 0.422 | 0.412 | 0.384-0.567 | 0.86 / 0.29 | 0.465 (16) |

Headline mean-of-maxima: notebook 0.670, our reduced 0.654, null 95th percentile 0.699 (p 0.29). A plausible mechanism for the correlated cell, not tested here: the 0x6E0 masquerade writes constant wheel-speed values, constant columns are dropped per window, and the Spearman p-value on a smaller intersection rises. [INFERRED]

## Observations vs predictions

| Prediction | Observed | Verdict |
|---|---|---|
| R0 primary (basic_long, hold) μ within ±0.03 for ≥ 4 of 5 | 1 of 5 (coolant +0.006) | **wrong**. The pre-registered "wrong if" fired, and it was resolved by the highway run |
| R0 primary max within ±0.05 for ≥ 3 of 5 | 1 of 5 | wrong |
| Min/max locations match for ≤ 2 of 5 | basic_long 1 of 5 max; highway 4 of 5 max (5th tied), 5 of 5 min | holds for the primary, **wrong** for the configuration that reproduces |
| Highway worse than basic_long, \|Δμ\| > 0.03 for ≥ 2 | highway exact (≤ 6e-5) | **wrong**: the paper's text was right, the reader's code-path inference was not |
| Linear within 0.02 of hold for ≥ 4 of 5 | basic_long 0 of 5; highway 2 of 5 | wrong |
| B12 0 crashes on attacks; B9 ΔAUC ≤ 0.02 | 0 crashes; ΔAUC 0 | holds |
| Full-grid run 5 to 20 min | 1.85 min | wrong (faster) |
| Q1 null μ spread ≥ 0.15 for ≥ 3 of 5, straddling 0.5 | 5 of 5 (0.20 to 0.51), all straddle | holds |
| Table 2 μ inside null 5-95% for ≥ 4 of 5 | full grid 4 of 5 (light_off above); reduced 4 of 5 (correlated below) | holds |
| Table 2 max ≤ null 95% for ≥ 3 of 5 | 4 of 5 (light_off above) | holds |
| Headline 0.73 ≤ null 95% | full grid 0.732 ≤ 0.745 (p 0.15) | holds (on the reduced grid it sits at the edge) |
| Wrong if: real μ above null 95% for ≥ 3 of 5 | 1 of 5 (light_off) | not triggered |
| Q2 pre-injection μ inside the Q1 band for ≥ 4 of 5 | 3 of 5 (correlated and light_off above) | **wrong**, in the direction of a stronger confound: the clean segments are more extreme, not less |
| Q2 \|μ_pre − 0.5\| ≥ \|μ_real − 0.5\| for ≥ 2 of 5 | correlated, speedometer, light_on (equal at 0.596) | holds |
| Q2 wrong if: pre within 0.45-0.55 for all while real is outside for ≥ 3 | pre is outside 0.45-0.55 for 4 types | not triggered |
| Correlated type loses most Q2 configs | 15 of 180 cells survive | holds |
| Q3 real μ inside its own null for ≥ 4 of 5 | 3 of 5 (correlated above, speedometer below) | **wrong** |

## Limits

- **What this shows.** ORNL's public code, fed by our stand-in, reproduces the published AHC and correlation rows exactly on ROAD's released signal files. Under that exact configuration, clean benign data and clean pre-injection data with the same label geometry give AUCs of the same size. For AHC the paper's numbers were not clearly separated from clean driving with the same labels, except for reverse_light_off against benign crops, and that case is matched by its own pre-injection segments (shorter, with no matched null). Changing driving phases are a likely cause. No test here isolated them. [INFERRED]
- **What it does not show.** It says nothing about ORNL's internal pipeline beyond this public repo (the `actt`/`detect` decode, the internal DBC), any deployed IDS, other vehicles or other datasets (the paper's SynCAN runs were not touched). The stand-in is ours. It matches every ORNL-printed shape, 12 stored (50 referee-checked) cell values and a 700-cell correlation matrix, and the R0 match is end to end, but captures and IDs ORNL never printed are checked only through that end-to-end match. This is not a statement that the detectors cannot work: Table 3's r/α tuning was not run, and neither were DBSCAN, the distribution detector or any alert threshold. The Distribution and Ganesan17 columns of Table 2 have no clean-data null here, so nothing in this lab covers them.
- **Statistical power.** 19 to 20 replicates put the floor on p at about 0.05. Every "outside the band" call sits at that floor, across 10 type-by-detector tests plus maxima, so single extremes are expected by chance. Each replicate shares 9 source captures, so the replicates are not independent of the source pool. The dyno benign pool has no reversing-heavy sessions other than `dyno_reverse` (51 s), so it does not match the regime of the reverse-light sessions. That is exactly why Q2 matters.
- **Design choices that are ours.** The crop screen (D7, decided after seeing failures) and its 0.1 s threshold, start margins, uniform source choice, the hold carried into crops, `floor(a)` pre-injection segments, the scaled and half fake intervals, the reduced grid (δ ∈ {ω/2, ω}) and NaN→0 for the correlation detector (D9, inferred from ORNL's except branch).
- **Environment.** Python 3.10, scipy 1.9.3 and scikit-learn 1.2.2, not ORNL's 3.8, 1.5.3 and 0.23.2. Exact R0 agreement bounds the effect for AHC. For the correlation detector it shows up only as D9.

- **Later sources.** The [accepted journal manuscript](https://www.osti.gov/servlets/purl/3019960) (JISA 98, 104392) prints the same AHC means, minima and maxima. In an August 2026 [GitHub reply](https://github.com/pmoriano/benchmarking-unsupervised-online-IDS-masquerade-attacks/issues/1), the repository owner said the preprocessing module "is not currently available as a separate public" repository and pointed to ROAD's translated CSVs, interpolated at 100 Hz. Our hold-last-value rule matches the printed results better than linear interpolation.

## Next question

Is the correlation detector's correlated-signal result (μ 0.726, above all 20 null replicates) a real detection? A bounded test would run ORNL's correlation detector on the 0x6E0 attacks with 0x6E0's own four signals removed from both reference and windows. If the AUC falls into the null band, the effect is the injected constant fields. Pair it with 60+ null replicates, so that p can go below 0.05, and a crop pool restricted to driving segments with matched speed profiles.
