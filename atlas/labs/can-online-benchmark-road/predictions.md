# Predictions (write-once)

Written 2026-11-22T02:37Z (UTC), before this lab's venv existed and before any lab script was written or run. The ROAD extraction and the prior lab's parse cache already exist on disk from earlier rounds (I did not create them); the reader's scratchpad checks in `deep-dives/can-online-benchmark/reconstruction.md` §2.3 are the only prior contact with this pipeline, and I have read their results. This file is never edited after creation. Its SHA-256 goes into `raw/predictions.sha256` as the lab's first command. Later design changes go in the README under "Deviations".

What runs: ORNL's own `code/helpers.py` at `695a24e` (MIT), imported unchanged from `.cache/src/bench-online-695a24e/code`, fed by a stand-in `signal_based_preprocess_functions.py` that is **ours, not ORNL's** (reader rule B2/B3/B4). Choices follow the reader's B1-B14 defaults unless stated.

## R0: Table 2 AHC rows (full 180-cell grid, 100 Hz)

- Primary (training `dyno_drive_basic_long`, zero-order hold): per-attack grid mean μ within ±0.03 of the paper (0.35, 0.66, 0.49, 0.61, 0.59) for **at least 4 of 5** attacks; per-attack max within ±0.05 for at least 3 of 5. The min/max grid locations will match for at most 2 of 5 (argmax over a flat 180-cell surface is fragile).
- Sensitivity, training `highway_street_driving_long`: worse than primary, with |Δμ| > 0.03 for at least 2 of 5 attacks. This would support the reader's inference that the published numbers came from basic_long, against the paper text.
- Sensitivity, linear interpolation at 100 Hz (basic_long training), if run: |Δμ| ≤ 0.02 vs ZOH for at least 4 of 5, because the 8 surviving IDs already arrive near 100 Hz.
- B12: zero configs crash on the 13 real attack captures. B9: rerunning a config at `PYTHONHASHSEED=1` moves its AUC by ≤ 0.02.
- Wall time for one full-grid AHC run with ≤ 8 workers: 5 to 20 min.

Wrong if: the primary matches μ within ±0.03 for 2 or fewer attacks (then the stand-in, the training capture or the environment is not what produced Table 2, and Q1/Q2 comparisons are against our numbers, not the paper's).

## Q1: null band from length-matched clean benign crops (reduced grid, δ ∈ {ω/2, ω})

Design: per attack capture, length-matched crops from the 12 `ambient/metadata.json` keys only, re-zeroed, excluding the training capture, the idle capture and road (`highway_*`) captures, with crop starts after bus startup; each crop labelled with its attack's own `injection_interval`; identical AHC pipeline and Table-2 aggregation per attack type; at least 15 replicates.

- The windowed design does **not** escape the problem in a new form: the null per-attack μ distribution is wide, with a 5th-95th percentile spread of at least 0.15 for at least 3 of 5 attack types, and it ranges below and above 0.5.
- Table 2's μ for **at least 4 of 5** attacks lies inside the null 5th-95th percentile band (paper μ compared with the null on the reduced grid; our own reduced-grid real-attack μ compared too).
- Table 2's per-attack maxima: **at least 3 of 5** lie at or below the null 95th percentile of the grid maximum. (Reduced-grid maxima are biased low against the paper's 180-cell maxima; I report this as a stated limit and, if budget allows, add a few full-grid null replicates.)
- The paper's headline AHC "mean of per-attack maxima" 0.73 lies inside the null distribution of that statistic (at or below its 95th percentile).

Wrong if: our real-attack reduced-grid μ is above the null 95th percentile for at least 3 of 5 attack types (then the windowed AHC does separate injected windows from label geometry plus driving drift).

## Q2: pre-injection control (fake interval scaled to the segment)

Design: each attack capture cropped to `[0, a)`; fake interval `[a·a/T, a·b/T]` with T the capture length; same pipeline; configs with fewer than 2 windows of either label dropped and counted.

- Pre-injection per-attack μ lies inside the Q1 null band for at least 4 of 5 attack types, and for at least 2 of 5 types |μ_pre − 0.5| is at least as large as |μ_real − 0.5| on the same grid. That is, segments with no injection at all produce AUCs as far from chance as the attacks.
- The correlated type loses most configs (correlated_3 pre-injection ≈ 4.3 s), so its Q2 value rests on few windows.

Wrong if: pre-injection μ stays within 0.45-0.55 for all 5 types while real-attack μ is outside 0.45-0.55 for at least 3 types.

## Q3 (if budget remains): one other detector

Correlation detector ("Matrix Correlation Correlation", Spearman p on the intersection), same R0 and Q1 null on the reduced grid. Prediction: the same verdict as AHC, i.e. its real-attack μ lies inside its own null 5th-95th band for at least 4 of 5 types.
