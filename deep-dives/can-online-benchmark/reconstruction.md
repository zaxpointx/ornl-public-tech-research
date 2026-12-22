# ORNL online CAN masquerade benchmark: code reconstruction

Reader pass, 2026-11-21. Code reconstruction of ORNL's public online benchmark, which runs four sliding-window detectors on ROAD masquerade captures. AHC is covered first. The clone was read only: nothing in it was installed, imported or run. The reader's own checks ran in scripts kept in the session scratchpad, against the prior lab's parse cache of ROAD's released files. Those checks are labelled "reader check" and are not ORNL code.

Prior round, reused here rather than repeated: [artifact study](../can-signal-clustering/artifact-study.md) (the 2022 closed whole-capture detector, choices A1 to A10) and the [rebuild lab](../../atlas/labs/can-signal-clustering-rebuild/README.md) (ROAD parse cache, the duplicate check, clusim/scipy pins, the `Signal_k` to DBC mapping).

## Pin and sources

| Item | Value | Tag |
|---|---|---|
| Repo | `pmoriano/benchmarking-unsupervised-online-IDS-masquerade-attacks`, clone at `.cache/src/bench-online-695a24e/`, HEAD `695a24e89dcbeee4b3eb9ef34484e4c731e4bb59` (committed 2024-08-23T15:08:47-04:00, "Update README.md"), working tree clean | [KNOWN: `git log`, `git status`, 2026-11-21] |
| Blob hashes at HEAD | `code/helpers.py` `0a7d6f50…` (sha256 `43c29fd3…71ca`), `code/streaming-detector-AHC-ROAD.py` `06d26392…` (sha256 `a9e5e9db…667e`), `environment.yaml` `724e00d4…` | [KNOWN: `git rev-parse HEAD:<path>`, `shasum -a 256`] |
| License | MIT, "Copyright (c) 2024 Pablo Moriano" (`LICENSE:L1-L3`) | [KNOWN] |
| DOE CODE | 141444, released 2024-08-23, DOI 10.11578/dc.20240823.2, MIT, research org ORNL, sponsor "USDOE Laboratory Directed Research and Development (LDRD) Program"; description: "Source code to replicate the results of the paper: Benchmarking Unsupervised Online IDS for Masquerade Attacks in CAN" | [KNOWN: `discovery/snapshots/doecode-2026-11-11.json`, record 141444] |
| Upstream origin | Merge commits name `code.ornl.gov:cognitive-cyber-ldrd/ids-benchmark` (`bf3e3db`, `b8c8096`). 24 commits, 2023-08-08 to 2024-08-23, from two ORNL-addressed authors, one with 22 of them. | [KNOWN: `git log`]. Authorship proves participation, not ownership. |
| Paper | arXiv:2406.13778. v1 (2024-06-19), "Benchmarking Unsupervised Online IDS for Masquerade Attacks in CAN". v3 (2025-08-11), retitled "Evaluating lightweight unsupervised online IDS for masquerade attacks in CAN", J. Information Security and Applications 98, 104392 (2026), DOI 10.1016/j.jisa.2026.104392. The repo README cites v1. | [KNOWN: https://arxiv.org/abs/2406.13778, accessed 2026-11-21] |
| Deleted history used as evidence | Commit `25ab550` ("Delete unnecessary files", 2024-08-23) removed 16 development notebooks that still carry their executed outputs. They are cited at its parent `bf3e3db`: `git show bf3e3db:"notebooks/<name>.ipynb"`. They were parsed as JSON by a scratchpad script; nothing was executed. | [KNOWN] |

Citation form: `code/<file>.py#Lx-Ly` at `695a24e`. Notebook outputs are cited as `<notebook> cell N` at `695a24e` (current notebooks) or at `bf3e3db` (deleted ones). Paper: "v1 §/Table" and "v3 §/Table".

## Bottom line

1. **The missing module can be stood in for faithfully, and this is a measured result, not a hope.** The deleted notebooks print what `capture_to_mv_signal_timeseries` returned on ORNL's machine. One commented cell also shows its ID filter. That filter is: keep an ID if its median inter-frame gap is below `1/min_hz + 0.005` s and its payload is not constant, then zero-order-hold every signal onto `arange(0, ceil(T_end), 1/f)`. Applied to ROAD's *released* `signal_extractions` CSVs, this rule reproduces every ORNL-printed shape and count I found: 8 of 8, across two captures and two rates, plus 20 of 20 printed cell values (§2.3). [INFERRED, strongly supported]
2. **At the paper's 100 Hz the detectors see only 8 IDs, 47 signals.** After the whole-capture constant filter that is 25 to 34 signals per attack capture (35 and 36 for the two training candidates). The coolant attack's target ID 0x4E7 (10 Hz) is not in the input at all. 0xD0 and 0x6E0 are. [INFERRED from the rule plus the printed (3400, 47) and (125100, 47) shapes]
3. **There is no alert rule or threshold.** Each window gets a score. The paper's metric is AUC-ROC *within each attack capture*: windows overlapping the injection interval count as positives, and the same capture's windows before and after injection count as negatives. AUCs are averaged per attack type over the window × offset grid. No benign capture is ever tested. [KNOWN: `code/helpers.py#L652-L675`, metrics notebook cell 72]
4. **What this means for the round's question.** The whole-capture length confound cannot occur as such, because every window is compared with one fixed reference at a fixed window length. The paper's AUC, however, is a contrast between driving phases inside one short dyno capture. A detector that reacts to the driving regime (accelerate, coast, roll to a stop) rather than to the injected frames can score far from 0.5 either way. AHC's correlated-signal mean of 0.35 is a below-chance example. [INFERRED] The controls in §4 are built to measure that.
5. **The paper and code disagree in three places that matter.** (a) Training capture: both paper versions name `ambient-highway-street-driving-long`. The code takes `training_captures[-1]` of an unsorted `os.listdir`, and ORNL's own notebooks show that resolving to `dyno_drive_basic_long`. (b) Resampling: the paper says linear interpolation, and the printed values show zero-order hold. Those are choices B5 and B3 below. (c) Training clustering: both paper versions say it is computed once, but the code re-clusters the training side for every window (`code/helpers.py#L619`).

## 1. Architecture and data flow

### 1.1 Entry points and shared skeleton

- Four scripts, run as `python streaming-detector-<M>-ROAD.py <M> ROAD` (`README.md:L35-L40`). Each takes `method` and `dataset` from `sys.argv` (`code/streaming-detector-AHC-ROAD.py#L11-L12`). All logic is in `code/helpers.py`, imported with `from helpers import *` (`#L1`). [KNOWN]
- **Hard-coded host paths, so the scripts cannot run as shipped:**
  - `sys.path.insert(0, "/home/cloud/Projects/CAN/detect/")` followed by `import signal_based_preprocess_functions` (`code/helpers.py#L19-L20`).
  - Capture names come from `os.listdir("/home/cloud/Projects/CAN/actt/data-cancaptures/")`. Training keeps names containing `road_ambient_dyno` or `road_ambient_highway`. Testing keeps `road_attack_` names without `accelerator` (`#L22-L30`).
  - Metadata comes from `/home/cloud/Projects/CAN/actt/data/capture_metadata.json` (`#L33-L42`).
  - DBC is `~/Projects/CAN/actt/metadata/dbcs/heuristic_labeled/anonymized_020822_030640.dbc` (`#L44-L49`).
  - Results go to `/home/cloud/ceph-robust/CAN/signal-ids-benchmark/data/results_<key>_<method>_<dataset>.json` (`#L674`).

  [KNOWN] `actt` and `detect` are ORNL-internal code that is not public. [INFERRED from the paths and the deleted notebooks' imports `CAN_objects.capture.MappedCapture` and `init_cancapture_from_canlog` (`bf3e3db`, `20. Streaming-detector-AHC-ROAD.ipynb` cell 2)]
- **Capture names and metadata keys.** Raw capture directories are named like `road_attack_max_speedometer_attack_1_masquerade_060215_054000`. The metadata key is recovered as `name[12:-14]`, which strips `road_attack_` and a 14-character `_YYMMDD_HHMMSS` suffix (`code/helpers.py#L660`). Example names are printed in `bf3e3db` `20. …AHC-ROAD.ipynb` cell 8. [KNOWN] The three correlated captures are listed there as `correlated_masquerade_N_<ts>`, which `[12:-14]` would not map. The final result files do carry `correlated_signal_attack_N_masquerade` keys (metrics notebook cell 72 output), so the run machine must have used `road_attack_`-style names for them. [INFERRED]
- **Parallelism.** One `multiprocessing.Process` per testing capture, all started at once and then joined (`code/streaming-detector-AHC-ROAD.py#L79-L92`). Each process loops over the full window grid and writes one JSON (`code/helpers.py#L652-L675`). [KNOWN]

### 1.2 Shared preprocessing inside helpers.py (after the missing module)

1. `from_capture_to_time_series(cap, dbc, freq)` calls `signal_based_preprocess_functions.capture_to_mv_signal_timeseries(cap, dbc, min_hz_msgs=freq)` and returns `(signal_multivar_ts, timepts, aid_signal_tups)` (`code/helpers.py#L52-L56`). [KNOWN]
2. `process_multivariate_signals` (`#L59-L89`):
   - Builds a DataFrame with one column per tuple, named `f"{tup[0]}_{tup[1]}"` (`#L63`).
   - Drops columns that are constant over the **whole capture**, `df.loc[:, (df != df.iloc[0]).any()]` (`#L67`).
   - Applies min-max normalisation using the whole capture's min and max (`#L75`).
   - Cuts row windows `[i, i+w)` with stride `offset` while `i + w < n`, then always appends a tail `[i, n)` (`#L78-L87`). [KNOWN]
   - Pearson correlation is invariant to a per-column affine map, so the min-max step has no effect on any of the four detectors. All of them use only correlation matrices. [INFERRED, standard algebra] Because the min and max come from the full capture, the step is also not causal. That is harmless for the same reason.
3. `compute_correlation_matrices` drops columns constant **within each window** and computes `df.corr(method="pearson")` (`#L92-L105`). [KNOWN] The element set therefore varies from window to window.
4. `create_time_intervals(timepts[-1], w/freq, offset/freq)` builds the same windows in **seconds**, with the same loop shape (`#L185-L198`). The labels use these second-based intervals, and the windows themselves are row-based partitions, so the two agree only if the grid starts at 0 with spacing exactly 1/freq. [KNOWN code; the alignment requirement is INFERRED] The interval loop stops at `(n-1)/f` while the partition loop stops at `n`, so the partition list can be one longer, and the last interval may label a slightly different tail. That is harmless because the loop runs over intervals (`#L599`). [INFERRED]

### 1.3 AHC detector (paper name "Moriano22")

| Stage | What the code does | Citation | Tag |
|---|---|---|---|
| Sampling rate | `freq = 100`, passed as `min_hz_msgs` | `code/streaming-detector-AHC-ROAD.py#L31`, `#L80` | [KNOWN] |
| Training reference | One capture, `training_captures[-1]` of an unsorted `os.listdir`. One window spanning the whole capture (`window = n`, `offset = n`), giving one correlation matrix and its column set `signals_training` | `streaming-detector-AHC-ROAD.py#L19`, `#L31`; `code/helpers.py#L148-L164` | [KNOWN] |
| Which capture that is | ORNL's dev notebooks, on the same hard-coded directory, print `road_ambient_dyno_drive_basic_long_050305_002000` for index −1 (`bf3e3db` `20. …AHC-ROAD.ipynb` cell 12). At freq=100 the training array is `(125100, 47)`, which is 1251 s, the length of basic_long, not the 3765 s highway capture (`bf3e3db` `18. …correlation-ROAD-quick.ipynb` cell 14; `20. …AHC-ROAD-quick.ipynb` cell 13). The paper says "the longest benign capture in the ROAD dataset (i.e., ambient-highway-street-driving-long)" (v3 §4.4; same in v1 §IV-E). | as cited | Code path: [INFERRED, moderately strong]. Paper text: [KNOWN]. They conflict, see B5 |
| Window grid | `window` in `np.arange(50, 450, 50)` (8 values), `offset` in `np.arange(10, window+10, 10)`, so 180 (ω, δ) configs per capture. At 100 Hz that is 0.5 to 4.0 s windows with 0.1 s to ω strides | `code/helpers.py#L663-L664` | [KNOWN]; matches v1 §V-A and v3 §5.1 [KNOWN; same team, so not independent] |
| Per-config preprocessing | `compute_correlation_distribution_testing` reruns the missing module and computes every window's correlation matrix *before* the timer starts | `#L586`, `#L168-L181` | [KNOWN]. The module is called 180 times per capture, so a stand-in should memoise |
| Streaming comparison, per window | If the window's matrix is non-empty: take `list(set(signals_training) ∩ set(window cols))`, slice **both** the training and window correlation matrices to it, and run `scipy ward()` on each | `#L612-L619`, `#L559-L571`, `#L539-L556` | [KNOWN] |
| Linkage input | `ward(corr_matrix)` on the square correlation DataFrame. scipy treats a 2-D array as observation rows with Euclidean distance; the `2(1−r)` matrix (`#L377-L390`) is used only by DBSCAN | `#L547-L548` | [KNOWN code]; the scipy convention is as recorded in the artifact study's A4 |
| Training dendrogram | **Re-built for every window** on that window's intersection. It is not one fixed dendrogram. (The artifact study used to say "a single training dendrogram"; corrected there 2026-12-22.) | `#L619` | [KNOWN] |
| Similarity | `Clustering().from_scipy_linkage(Z, dist_rescaled=True)` for both, then `sim.element_sim(c1, c2, r=-5, alpha=0.9)` | `#L575-L580`, `#L621` | [KNOWN]; v3 §4.3.5 gives r = −5.0, α = 0.9 [KNOWN; same team] |
| Score | `1 − element_sim` (the variable is named `similarity` but holds a dissimilarity). An empty window matrix (every column constant in the window) scores 0 | `#L621`, `#L633-L642` | [KNOWN] |
| Label | 1 if the window `[s, e]` (seconds) satisfies `(e > a and s < a)`, `(s > a and e < b)` or `(s < b and e > b)`, where `[a, b]` is `injection_interval`; otherwise 0. This is any overlap with strict inequalities, so a window starting exactly at `a` and ending by `b` is labelled 0 (float coincidence only) | `#L624-L631` | [KNOWN code]; the edge case is [INFERRED] |
| Alert rule / threshold | **None in the shipped code.** `predict_proba` is stored raw. The deleted dev notebook used `similarity <= 0.9` as a positive at 10 Hz with a different normalisation (`sklearn.preprocessing.normalize`, row-wise, which does change Pearson); the shipped code does not use it | `#L669-L671`; `bf3e3db` `20. …AHC-ROAD.ipynb` cells 17, 22 | [KNOWN] |
| Timing (TTW) | Wall time of the per-window comparison loop divided by the window count. Correlation computation and preprocessing are excluded | `#L597`, `#L644-L646` | [KNOWN] |
| Output | `{"<w>-<o>": {"ground_truth": [...], "predict_proba": [...], "ttw": s}}` per capture | `#L669-L675` | [KNOWN] |
| Failure handling | No try/except in AHC. If an intersection has 1 element, `ward` raises and that capture's process dies without writing a JSON. All 13 result files exist on ORNL's side (cell 72 output), so this did not happen on their data | `#L599-L642` | Crash path [INFERRED from scipy's requirement of at least 2 observations]; the 13 files are [KNOWN] |
| Nondeterminism | `list(set(...))` order depends on `PYTHONHASHSEED` for strings. Ward tie-breaking can depend on input order | `#L617` | [INFERRED]; size of the effect [UNKNOWN] |

**Metrics** (`notebooks/Compute-performance-metrics-ROAD-average.ipynb` cell 72 at `695a24e`):

1. For each result file and each `"w-o"` key, compute `roc_auc_score(ground_truth, predict_proba)`.
2. Pivot into a heatmap with offset as rows and window as columns.
3. Group files by substring: `correlated`, `max_engine`, `speedometer`, `reverse_light_off`, `reverse_light_on`.
4. Average the heatmaps element-wise within each group (cell 75 onward).
5. Report `nanmean`, `nanstd`, `nanmedian`, min and max over the averaged heatmap's cells, with `stack().idxmin()` giving the location as **(offset, window)**. [KNOWN]

`average_precision_score` is imported and never used. [KNOWN]

### 1.4 The other three detectors (for completeness; run only if time allows)

| Detector (paper name) | Reference | Per-window score | Empty or error | Citation |
|---|---|---|---|---|
| Distribution ("Matrix Correlation Distribution") | Upper triangle of the training capture's full correlation matrix, all training columns, **no intersection** (the intersection code is commented out) | `1 − mannwhitneyu(train, window)[1]`, with the default `alternative`; under the pinned scipy 1.5.3 that is the legacy halved p-value | none | `code/helpers.py#L128-L144`, `#L218-L244` |
| Correlation ("Matrix Correlation Correlation") | Training correlation matrix | Spearman p-value (`scipy.stats.mstats.spearmanr`) between the upper triangles on the intersection; a higher p (less rank agreement) is more anomalous | any exception → 0 | `#L298-L339` |
| DBSCAN ("Ganesan17") | **None.** No training data is used | DBSCAN(eps=1, min_samples=1) on the precomputed `2(1−r)` distances (clamped at 0). For each cluster of 2 or more, the max \|r − mean\|/std. Then `norm.cdf(mean of the cluster maxima)` | empty window or no usable cluster → 0 | `#L394-L509` |

Because AUC is rank-based, the Distribution detector's sidedness (halved vs two-sided p) changes its AUC only through ties at the cap p = 1. This makes the artifact study's A7 sidedness hazard irrelevant here. [INFERRED]

## 2. The missing module `signal_based_preprocess_functions`

### 2.1 Call sites (all three go through one wrapper)

| Site | Call | Who calls it | Citation |
|---|---|---|---|
| Import | `sys.path.insert(0, "/home/cloud/Projects/CAN/detect/")`, `import signal_based_preprocess_functions` | module import | `code/helpers.py#L19-L20` |
| Wrapper | `capture_to_mv_signal_timeseries(cap, ground_truth_dbc_path, min_hz_msgs=freq)` | `from_capture_to_time_series` | `#L52-L56` |
| Training (distribution) | wrapper with freq=100 | `compute_correlation_distribution_training` | `#L130` |
| Training (correlation, AHC) | wrapper with freq=100 | `compute_correlation_training` | `#L150` |
| Testing (all four) | wrapper with freq=100, once per (ω, δ) | `compute_correlation_distribution_testing` | `#L170` |

Only one function, `capture_to_mv_signal_timeseries`, is used. [KNOWN] `cap` is a capture-name string, the directory name under `actt/data-cancaptures/`. Inside the module it was loaded from `data-cancaptures/<tag>/capture.pkl` and mapped through the DBC with `MappedCapture.init_from_dbc` (`bf3e3db` `17. …distribution-ROAD-quick.ipynb` cell 13, commented). [INFERRED from that commented cell]

### 2.2 Contract the stand-in must meet

| Return | Shape and type | Used by | Evidence |
|---|---|---|---|
| `signal_multivar_ts` | `ndarray (n_t, n_sig)`. ORNL's printed arrays are integer-valued; float is fine | `#L63` column by column | printed arrays, `bf3e3db` `20. …AHC-ROAD.ipynb` cells 13-14 [KNOWN] |
| `timepts` | 1-D, length `n_t`, `timepts[0] = 0`, spacing exactly `1/f`; `timepts[-1]` is taken as "total length" | `#L587`, `#L590` | `np.diff(timepts)` prints all 0.1 at 10 Hz (cell 16); `timepts[-1]/60 = 20.848…` (cell 15) [KNOWN] |
| `aid_signal_tups` | list of tuples, `tup[0]` = arbitration ID (decimal int), `tup[1]` = 0-based signal index within the ID, optional `tup[2]` = signal name | column names `f"{aid}_{i}"` (`#L63`) | column names `14_0 … 1788_10` (cell 17); tuple `(aid, i, s.name)` in the commented filter (`17. …quick` cell 14) [KNOWN] |
| ID selection | `np.median(np.diff(times)) < 1/min_hz_msgs + .005` **and** `len(nonconst_bits) > 0` | determines the columns | commented code: "`max_t_delta = 1/min_hz_msgs +.005`" and "`if np.median(np.diff(mp.times)) < max_t_delta and len(mp.nonconst_bits) > 0`" (`bf3e3db` `17. …distribution-ROAD-quick.ipynb` cell 14) | [KNOWN that this code existed in a notebook]; that the module used it is [INFERRED, verified by the counts in §2.3] |
| Resampling | zero-order hold (last frame at or before t); the first grid point takes the first frame's value | values | §2.3 [INFERRED, verified] |
| Grid extent | `arange(0, ceil(T_end), 1/f)` with `T_end` = last frame time in the capture; values held forward past the last frame | `n_t` | §2.3 [INFERRED, verified] |
| Signal ordering | IDs ascending, signals by index (as printed) | cosmetic; set order is used downstream anyway | cell 17 [KNOWN printed order] |

### 2.3 Reader check: the inferred rule reproduces ORNL's printed outputs from ROAD's released files

Method: read the prior lab's parse cache `.cache/data/road/work-clusim/<file>.npz`, built by `atlas/labs/can-signal-clustering-rebuild/prep.py` from `road/signal_extractions/`. Apply the §2.2 rule (non-constant taken as any decoded signal of the ID varying over the capture), zero-order hold, and the grid `arange(0, ceil(max last time), 1/f)`. Scratchpad script, `python3 -I`, read only, 2026-11-21.

| Quantity ORNL printed | ORNL value (source at `bf3e3db`) | Stand-in rule on ROAD | Match |
|---|---|---|---|
| Training array, 10 Hz | `(12510, 337)` (`20. …AHC-ROAD.ipynb` cell 13; `17. …distribution-ROAD.ipynb`) | `(12510, 337)` from 52 IDs | yes |
| Non-constant after the whole-capture filter, 10 Hz | `[12510 rows x 211 columns]` (`20. …AHC-ROAD.ipynb` cell 17) | 211 | yes |
| Training array, 100 Hz | `(125100, 47)` (`18. …correlation-ROAD-quick.ipynb` cell 14; `20. …AHC-ROAD-quick.ipynb` cell 13) | `(125100, 47)` from 8 IDs | yes |
| correlated_signal_attack_1, 10 Hz | `(340, 344)` (`19. Streaming-detector-DBSCAN-ROAD.ipynb` cell 14) | `(340, 344)` | yes |
| … non-constant | `(157, 157)` distance matrix (same notebook, cell 21) | 157 | yes |
| correlated_signal_attack_1, 100 Hz | `(3400, 47)` (`19. …DBSCAN-ROAD-quick.ipynb` cell 14) | `(3400, 47)` | yes |
| … non-constant | `(32, 32)` (same notebook, cell 21) | 32 | yes |
| Total length, correlated_1 | 33.9 at 10 Hz (`20. …AHC-ROAD.ipynb` cell 22); 33.99 at 100 Hz (`20. …AHC-ROAD-quick.ipynb` cell 22) | 33.9, 33.99 (ROAD `elapsed_sec` 33.10, so ceil is 34) | yes |
| Total length, correlated_3, 10 Hz | 16.9 (`18. …correlation-ROAD-FF.ipynb`) | 16.9 | yes |
| Rows 0-4 and 12505-12509, IDs 14 and 51, 10 Hz | e.g. row 0 `14: 148, 1, 15026`, `51: 0, −6, 0, 3, 2, 0, 125`; row 12507 `14_2 = 15011`, `51_1 = −19` (cell 17) | zero-order hold of ROAD frames reproduces all 20 checked cells. Nearest-neighbour fails 9 of the 10 end rows; linear interpolation fails row 3 (`51_1` would be about −16.8, ORNL −19) | hold: yes |

Other rate rules tried (mean rate, `n ≥ f·D`, maximum gap) give 290, 291, 383, 184 or 414 signals at 10 Hz, and none of them also gives 47 at 100 Hz. Only ORNL's commented rule matches both. [Reader check]

So for these captures ORNL's internal decode (actt + "heuristic_labeled" DBC) and ROAD's released CAN-D extraction carry the same IDs, signal counts and values. Outside these 2 files, 14 IDs and 20 cells this is [UNKNOWN]: values were not compared for other IDs or captures, only counts.

**Decision.** Use a **small new stand-in** that reads the prior lab's parse cache (the npz files). Do **not** reuse `prep.py`'s downstream preprocessing (`scs.py`): it uses linear 10 Hz interpolation over the span `[max first, min last]` and no rate filter, which differs from ORNL's on rate, interpolation, span and ID set. The parse step itself (`scs.parse_csv`: time-sorted frames per ID, all-NaN columns dropped, 1-based `Signal_j` kept in `c_<id>`) is the right raw input. The prior lab verified that every ID's non-NaN column count equals its DBC `SG_` count, so nothing is lost. The stand-in should:

- be about 60 lines, named `signal_based_preprocess_functions.py`, and sit in the lab directory;
- expose `capture_to_mv_signal_timeseries(cap, dbc_path, min_hz_msgs=10)`, ignoring `dbc_path`;
- memoise on `(cap, f)` and return copies;
- support crop specifications (§4).

[INFERRED: reader's recommendation]

### 2.4 What the paper says about preprocessing (vs the code)

- **Translation.** "the ROAD dataset ... already translated CAN time series from log files" (v3 §4.4). v3 §4.2.1 lists "LibreCAN, CAN-D, or CANMatch" as options without saying which was used. [KNOWN: arXiv HTML v3, accessed 2026-11-21] The code decoded raw captures with an internal DBC instead (§2.1). The values match ROAD's files where checked (§2.3).
- **Resampling.** v1 §IV-C1: "linearly interpolated them in common timesteps", "We use a common frequency of 100Hz" (v3 §4.2.1 the same). [KNOWN: arXiv HTML v1, v3, accessed 2026-11-21] The code printouts show zero-order hold at 10 Hz (§2.3). The 100 Hz hold-vs-linear question is not directly observed: no 100 Hz values were printed. [UNKNOWN; B3]
- **ID filtering.** None is described; v3 §4.4 says only "hundreds of time series coming from hundreds IDs". [KNOWN] The code keeps 8 IDs and 47 signals at 100 Hz (§2.3). The paper's description therefore overstates the input breadth at the operating rate. [INFERRED]
- **Constant removal and normalisation.** "we discard any constant time series and apply min-max normalization to the remaining time series" (v1 §IV-C1; v3 §4.2.1). [KNOWN], matching `code/helpers.py#L67`, `#L75` [KNOWN; same team]
- **Train/test split.** One benign training capture, "P1 is run only once" (v3 §4.2.2). Testing on the 13 masquerade captures (v3 §4.4, Table 1). [KNOWN] Accelerator attacks are excluded (`#L25`, `#L38`). [KNOWN]
- **Which ROAD files.** Tests: the 13 `*_masquerade` captures in `attacks/`. Training: one ambient capture (B5). Injection intervals come from `injection_interval` in the metadata. ORNL's printed interval for correlated_1 is "9.191851 30.050109" (`bf3e3db` `20. …AHC-ROAD.ipynb` cell 22), which equals ROAD `signal_extractions/attacks/metadata.json`. [KNOWN: both files, for that capture]

### 2.5 Choices the experimenter must fix (B1 to B14)

| # | Choice | Evidence | Recommended default | Sensitivity |
|---|---|---|---|---|
| B1 | Frame source | Values match ROAD `signal_extractions` exactly where checked (§2.3) | ROAD `signal_extractions` via the prior parse cache | none needed |
| B2 | ID filter | Commented ORNL code, verified by 8 counts | median Δt < 1/f + 0.005 and ID non-constant over the capture (or crop) | none |
| B3 | Resampling | Hold verified at 10 Hz; the paper says linear | zero-order hold, with backfill at t=0 | linear interpolation at 100 Hz, AHC R0 only |
| B4 | Grid | Verified lengths (12510, 125100, 340, 3400; 33.9, 33.99, 16.9) | `arange(0, ceil(T_end), 1/f)`, forward-fill after the last frame | none |
| B5 | **Training capture** | Paper: highway_street_driving_long. Code path on ORNL's host: dyno_drive_basic_long (notebook listdir[-1], row count 125100) | **Run both.** Primary `dyno_drive_basic_long` (the code path that produced the results); report which one reproduces Table 2 | `highway_street_driving_long` |
| B6 | Rate f | `freq = 100` | 100 | 10 Hz is not needed |
| B7 | Test set | 13 masquerades; accelerator excluded | the 13 keys ending `_masquerade` from `attacks/metadata.json`, read from `attacks/` | — |
| B8 | Labels | `injection_interval` | ROAD `attacks/metadata.json` | — |
| B9 | Set order / hash seed | `list(set())` (`#L617`) | `PYTHONHASHSEED=0` | one rerun at seed 1 on 2 or 3 configs to bound the effect |
| B10 | How to drive ORNL code | entry scripts hard-code paths (§1.1) | Import ORNL's `helpers.py` unchanged. Call `process_testing_capture_AHC_ROAD(...)` per (ω, δ) from a lab driver that mirrors `#L663-L671` and writes JSON in the lab | — |
| B11 | Capture naming | `name[12:-14]` slicing | the driver passes ROAD keys directly and bypasses `process_testing_captures_parallel_*` | — |
| B12 | Failure on a 1-element intersection | no guard in ORNL code | leave ORNL code unmodified; the driver catches an exception per config, records it, and continues | — |
| B13 | Signal naming | ORNL `aid_i` is 0-based | `i = j − 1` from ROAD `Signal_j`, so 0xD0 `Signal_6` (speedometer) is `208_5` | — |
| B14 | Metric aggregation | cell 72 | replicate exactly: per-capture AUC, element-wise mean per attack type, nanmean / nanstd / nanmedian / min / max over the grid, locations as (ω, δ) | also report per-capture AUC |

## 3. Paper numbers to sanity-check against

AHC = "Moriano22". AUC-ROC over the 180-cell grid of the per-attack averaged heatmap. Sources: v1 Table II (§V-B) and v3 Table 2. Both carry the same AHC rows. [KNOWN: arXiv HTML v1 and v3, accessed 2026-11-21] Both also match to every printed value, except one location (max_speedometer min: Table 2 (300, 100), notebook (300, 110)), the outputs stored at HEAD in `notebooks/Compute-performance-metrics-ROAD-average.ipynb` cells 75, 78, 81, 84, 87. [KNOWN: both; the team's own notebook, so not independent] The repo therefore does contain the computation behind the paper's table.

| Attack (captures) | μ | σ | median | min (ω, δ) | max (ω, δ) |
|---|---|---|---|---|---|
| correlated (3) | 0.35 | 0.08 | 0.34 | 0.15 (250, 110) | 0.60 (300, 180) |
| max_engine_coolant (1) | 0.66 | 0.13 | 0.67 | 0.00 (400, 380) | 1.00 (400, 400) |
| max_speedometer (3) | 0.49 | 0.03 | 0.49 | 0.42 (300, 100) [notebook: (300, 110)] | 0.62 (400, 300) |
| reverse_light_off (3) | 0.61 | 0.06 | 0.61 | 0.44 (400, 400) | 0.75 (150, 140) |
| reverse_light_on (3) | 0.59 | 0.03 | 0.59 | 0.51 (250, 190) | 0.69 (400, 290) |

- Unrounded notebook values for R0 tolerance: μ 0.35274, 0.66625, 0.49486, 0.61199, 0.59589. Medians 0.34308, 0.66667, 0.48786, 0.60868, 0.59368. [KNOWN, notebook outputs]
- Summary row: AHC mean of per-attack maxima 0.73, σ 0.16 (v3 Table 2). The other detectors score 0.67, 0.67, 0.61. [KNOWN] This "best" claim rests on a mean of **maxima over 180 grid cells**, a multiple-comparison statistic. [INFERRED] Its null distribution is what control (b) should estimate.
- Below-chance cells are common. Correlation detector on max_speedometer μ 0.32; Distribution on max_engine μ 0.36; AHC on correlated μ 0.35. Below 0.5 means windows outside the injection score as *more* anomalous. [KNOWN numbers; reading INFERRED]
- Tuning (v3 Table 3, AHC, worst (ω, δ) per attack only, grid r ∈ {−5, −3, …, 3}, α ∈ {0.1, …, 0.8}): correlated 0.15 → 0.84 (r=3, α=0.8); max_engine 0.00 → 0.10; max_speedometer 0.42 → 0.57; light_off 0.44 → 0.40; light_on 0.51 → 0.66. [KNOWN, as reported by the fetch; the per-entry signs and "%" labelling are inconsistent in the source] Not in this repo's code. [KNOWN: no r/α loop in `code/helpers.py`]
- TTW, AHC, ms per window (v3 Table 4; notebook `Compute-ttw-metrics-ROAD-average.ipynb` at HEAD): correlated 10.45, max_engine 10.17, speedometer 10.45, light_off 9.28, light_on 10.99 (notebook; v3 prints 9.27, which looks copied from light_off). [KNOWN] Measured on an AMD EPYC 7702 with Python 3.8.12 (v3 §5). [KNOWN]
- Window labelling balance: "for most of the window length and offset combinations is above 40%" positive (v3 §4.5). [KNOWN] Reader computation (my arithmetic, mirroring `#L185-L198` and the labels at `#L624-L631`): positive share 0.25 (coolant) to 0.85 (correlated_3) by capture; 0.528 over all 182,258 windows. [Reader check]

**Stand-in unit checks** (match before any AUC is computed):
- basic_long at 100 Hz gives `(125100, 47)`, 35 non-constant; at 10 Hz `(12510, 337)`, 211 non-constant.
- correlated_1 at 100 Hz gives `(3400, 47)`, 32 non-constant.
- At ω=100, δ=1 (outside the paper grid), correlated_1 gives 3301 windows, of which 3300 are labelled: 2186 positive / 1114 negative (`bf3e3db` `18. …correlation-ROAD-quick.ipynb` cell 33).

[KNOWN ORNL outputs]

## 4. The two controls in this code's framing

**What the paper's AUC compares.** Inside one attack capture, windows overlapping the injection are compared with windows before and after it. Correlated_2 and _3 inject through the end of the capture, so their negatives are pre-injection windows only. [KNOWN from `metadata.json` descriptions and the label rule] Pre-injection windows are therefore already the negatives, and the paper never scores benign captures (§1.3 Metrics).

The controls ask whether a clean capture with the same label geometry yields AUCs like Table 2. They hold everything else fixed: same training reference, same window grid, same labels, same aggregation. [INFERRED design, reader's recommendation, not ORNL's]

### (a) Pre-injection segments of the attack files

1. Crop each attack capture to `[0, a)`, where `a` is the injection start. Run the identical pipeline. The whole-capture constant filter and the ID filter are applied to the crop, as ORNL does per capture.
2. Labels: pre-injection lengths are 4.3 s (correlated_3) to 42 s (speedometer_1). Assign a **fake interval** that keeps the parent's geometry scaled to the segment: `[a·(a/T), a·(b/T)]`. Also run the simple alternative: the second half of the segment labelled 1.
3. Report the per-attack μ and max as in Table 2.
4. Second view, at fixed (ω, δ) only: AUC of *real pre-injection windows* against *benign-crop windows* (b) at the same ω, δ. This asks whether the attack sessions look anomalous before any injection.
5. Caveat: segments shorter than ω+δ give very few windows. Drop configs with fewer than 2 windows of each label and report how many were dropped.

### (b) Length-matched benign crops from ambient captures

1. For attack k with `L = ceil(elapsed_sec)` and interval `[a, b]`, draw a crop of L seconds from a benign capture. Re-zero time to 0, which matters because labels and the grid assume t from 0 (§1.2 step 4). Label it with the attack's own `[a, b]`.
2. Run the full pipeline and Table-2 aggregation per attack type. Repeat R times to get null distributions for μ and for max over the grid.
3. **Source files.** Take only the 12 keys in `signal_extractions/ambient/metadata.json`. **ROAD pitfall:** `signal_extractions/ambient/` also holds 17 CSVs byte-identical to the attack files (13 masquerades plus 4 accelerator), confirmed by SHA-256 in the prior lab (`atlas/labs/can-signal-clustering-rebuild/raw/duplicate_check.json`). A glob over `ambient/*.csv` would turn attack captures into "benign" crops. The prior parse cache already holds only the 12 true benign files plus the 13 masquerades.
4. **Exclusions** (reader's defaults):
   - The training capture of the run (B5).
   - `dyno_idle_radio_infotainment`: wheels stopped, ID 1760 constant, so only 7 IDs pass at 100 Hz (reader check).
   - The road captures `highway_*`: the attacks are all on the dyno; keep these as a sensitivity only.
   - Avoid partial-bus starts: start crops at or after 100 s in `dyno_drive_extended_long`, 25 s in `extended_short` and 150 s in `exercise_all_bits` (prior lab data checks).
   - Flag `dyno_drive_benign_anomaly`: keep it, but report with and without it.
   - Long-enough dyno sources (length 89 s or more): basic_short 445 s, benign_anomaly 456 s, extended_long 658 s, extended_short 360 s, radio_infotainment 390 s, exercise_all_bits 2173 s, plus basic_long 1251 s if it is not the training capture. Winter (48 s) and reverse (51 s) fit only the shorter attacks.

### Reading the controls

If Table-2-sized AHC values (μ 0.35 to 0.66, max 0.60 to 1.00) fall inside the crops' null band, the paper's numbers cannot be told apart from label geometry plus regime drift. If the real attacks sit outside the band in the detector's direction (AUC > 0.5) for some attack type, that type is detected under this framing.

## 5. Environment

| Package | `environment.yaml` pin | `.cache/venv-clusim` | Note |
|---|---|---|---|
| python | 3.8.12 (`#L122`) | 3.10.20 | fine |
| numpy | 1.20.3 (`#L99`) | 1.23.5 | fine |
| pandas | 1.4.1 (`#L102`) | 1.5.3 | `df.corr` and `iloc` semantics unchanged [INFERRED] |
| scipy | 1.5.3 (`#L130`) | 1.9.3 | `mannwhitneyu` default changed to two-sided (Distribution only; AUC nearly invariant, §1.4). `ward` and `mstats.spearmanr(...).pvalue` exist in both [INFERRED] |
| clusim | 0.4 (`#L162`) | 0.4 | the prior lab's D2: clusim 0.4 needs scipy ≤ 1.9-era sparse behaviour |
| python-igraph / igraph | 0.9.9 (`#L166`, `#L178`) | 0.9.9 | — |
| networkx | 2.6.3 (`#L172`) | 3.4.2 | clusim imports it; the prior lab ran fine |
| scikit-learn | 0.23.2 (`#L129`) | **missing** | **needed**: `helpers.py#L11` imports DBSCAN at module top, and the metrics need `roc_auc_score`. 0.23.2 has no cp310 wheels; use e.g. `scikit-learn==1.2.2` (compatible with numpy 1.23.5) [INFERRED] |
| tqdm | 4.62.3 (`#L144`) | **missing** | needed by `helpers.py#L7` |
| IPython | 8.0.1 (`#L49`) | **missing** | `helpers.py#L5` imports `IPython.display.display` at top. Either install `ipython`, or put a one-line `IPython/display.py` stub in a lab shim directory (recommended: offline, nothing else pulled in) |
| matplotlib, seaborn, hdbscan | pinned | absent | not needed by `helpers.py` or the AHC path |

Running ORNL's code: copy nothing into the clone and write nothing there (`PYTHONDONTWRITEBYTECODE=1`). Either import `helpers.py` from `.cache/src/bench-online-695a24e/code` with `python -I` and an explicit `sys.path` (lab shim directory first, then that `code/` directory), or copy `helpers.py` into the lab and verify blob `0a7d6f50…`. The committed `__pycache__/*.cpython-38.pyc` files are ignored by Python 3.10 because of the tag mismatch. [INFERRED] `helpers.py#L19` inserts a nonexistent path, which is harmless. The stand-in must be importable as `signal_based_preprocess_functions` before `helpers` is imported.

## 6. Compute estimate for one full AHC run on ROAD

- **Windows.** 180 configs × 13 captures gives 182,258 windows. Per capture: 4,378 (correlated_3) to 24,801 (speedometer_1). [Reader check, arithmetic only] Cost is dominated by small offsets: the number of windows scales with Σ 1/δ.
- **Comparison cost.** ORNL's TTW is about 10 ms per window on EPYC (§3), which gives about 31 CPU-minutes for the comparisons alone. Add the untimed per-window `df.corr` on 47 or fewer columns (estimate 0.5 to 2 ms each, about 2 to 6 CPU-min) and 180 preprocessing calls per capture (seconds if memoised, minutes if not). Estimate **35 to 50 CPU-minutes serial**. [INFERRED] An M4 performance core may be faster per window than EPYC. [UNKNOWN until measured]
- **Wall clock.** ORNL's design runs one process per capture, so wall time is the slowest capture: speedometer_1, about 24.8k windows × ~11 ms ≈ 5 min plus preprocessing. With 13 processes on 10 cores, expect **about 6 to 12 min wall**, under the 30-minute per-run cap. Use at most 8 workers so the caps and RSS watchdog stay meaningful. [INFERRED]
- **Memory.** 47 columns are tiny. The transient window list per config is at most about 900 DataFrames of ≤ 400 × 47 per process, i.e. tens of MB; 13 processes come to well under 8 GB. Loading the highway_long npz (training under B5's sensitivity) reads only 8 IDs. [INFERRED]
- **Controls.** A full-grid replicate costs the same as R0 (about 35 to 50 CPU-min), which the 3-hour budget cannot repeat many times. Recommend:
  - R0 on the full grid, once per training choice. The second training choice can run on a reduced grid if time is short.
  - Controls on a reduced grid: all 8 ω with δ ∈ {ω/2, ω}. That is about 6% of R0's windows, so a few CPU-minutes per replicate, allowing 10 to 20 replicates.
  - Report μ and max on the same reduced grid for the real attacks, so the comparison is like for like.

## 7. Known / inferred / unknown summary

- **KNOWN** (code at `695a24e`):
  - The AHC pipeline, grid, labels, score, TTW and output format (§1.3).
  - No threshold; within-capture AUC aggregation (cell 72).
  - Hard-coded paths; the single missing function and its call sites.
  - The env pins.
- **KNOWN** (paper and notebooks):
  - Table 2 AHC values, matching the notebook outputs exactly. TTW values.
  - Training capture as stated in the paper.
  - 100 Hz, ω 50 to 400, δ 10 to ω.
  - r = −5, α = 0.9.
  - The paper's "linear interpolation" wording.
- **INFERRED, strongly supported:**
  - The stand-in rule: ID filter, zero-order hold, ceil grid. It matches 8 of 8 printed counts and 20 of 20 checked values.
  - At 100 Hz only 8 IDs / 47 signals enter. 0x4E7 is absent, so the coolant attack is visible only through side effects.
- **INFERRED, moderate:** the result runs trained on `dyno_drive_basic_long`, not the paper's highway capture.
- **UNKNOWN:**
  - Whether 100 Hz resampling was hold or linear.
  - The exact training capture of the final runs.
  - Whether actt's decode equals ROAD's for IDs and captures not checked.
  - The final run's hash seed and `os.listdir` order.
  - Why ORNL chose the 0.005 s tolerance, the per-window training re-linkage, or AUC over a fixed operating point. No source states a rationale.

## Open questions for the experimenter

1. Does training on `dyno_drive_basic_long` or on `highway_street_driving_long` reproduce Table 2's AHC μ within ±0.03 per attack? (That tolerance is my choice; with only 13 captures, per-capture noise is large.)
2. Do hold and linear interpolation at 100 Hz change AHC μ by more than 0.02?
3. On length-matched benign crops labelled with each attack's interval, what are the null bands for per-attack μ and for the grid maximum? Do the real attacks fall outside them, and in which direction?
4. Do the pre-injection windows of attack sessions score higher than benign-crop windows at the same (ω, δ)?
5. How many configs, if any, hit a 1-element intersection (B12), and how much does `PYTHONHASHSEED` move the AUC (B9)?

## Sources

- Repo clone `.cache/src/bench-online-695a24e/` at `695a24e89dcbeee4b3eb9ef34484e4c731e4bb59`, https://github.com/pmoriano/benchmarking-unsupervised-online-IDS-masquerade-attacks (cloned earlier, read only; history read with `git log`/`git show`, 2026-11-21). Supports §1, §2.1, §2.2, §3 (notebook outputs), §5.
- Deleted notebooks at `bf3e3dbeb04b6394e7b140d5115d97ed06dda202` (parent of `25ab550`), read with `git show`. Supports §2.2, §2.3, B5.
- arXiv:2406.13778 abstract page, https://arxiv.org/abs/2406.13778, accessed 2026-11-21: versions, titles, journal reference.
- arXiv HTML v3, https://arxiv.org/html/2406.13778, accessed 2026-11-21 (two reads, offsets 0 and 100000): §4.2.1, §4.3.5, §4.4, §4.5, §5, §5.1, Tables 2 to 4, §7.
- arXiv HTML v1, https://arxiv.org/html/2406.13778v1, accessed 2026-11-21: §IV-C1, §IV-E, §V-A, Table II.
- DOE CODE 141444 via `discovery/snapshots/doecode-2026-11-11.json` (repo snapshot dated 2026-11-11).
- ROAD `signal_extractions/` (Zenodo 10462796, CC BY 4.0) on disk at `.cache/data/road/road/`, and the prior lab parse cache `.cache/data/road/work-clusim/*.npz`. Reader checks only.
- Prior round: [artifact study](../can-signal-clustering/artifact-study.md), [rebuild lab README](../../atlas/labs/can-signal-clustering-rebuild/README.md), `atlas/labs/can-signal-clustering-rebuild/raw/prep_stats.json` and `raw/duplicate_check.json`.
