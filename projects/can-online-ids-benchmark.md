# Online CAN Masquerade IDS Benchmark

- Repo: https://github.com/pmoriano/benchmarking-unsupervised-online-IDS-masquerade-attacks, pinned at `695a24e89dcbeee4b3eb9ef34484e4c731e4bb59` (2024-08-23, "Update README.md") [KNOWN: accessed 2026-11-21]
- DOE CODE: https://www.osti.gov/doecode/biblio/141444. The research organization is ORNL and the sponsor is the DOE LDRD Program. DOI 10.11578/dc.20240823.2, released 2024-08-23 [KNOWN: discovery/snapshots/doecode-2026-11-11.json, re-checked by the coordinator 2026-11-22]
- Paper: "Benchmarking Unsupervised Online IDS for Masquerade Attacks in CAN", https://arxiv.org/abs/2406.13778 (v1). Version 3 (2025-08-11) is retitled "Evaluating lightweight unsupervised online IDS for masquerade attacks in CAN" and lists three ORNL authors and one at AI Sweden [KNOWN]
- Data it needs: ROAD, https://zenodo.org/records/10462796 (CC BY 4.0) [KNOWN]
- License: MIT [KNOWN: LICENSE @ 695a24e]
- Status: quiet, last commit or release 2024-08-23 [KNOWN: GitHub API, 2026-12-22]. Public, not archived.

## Walkthrough
This is ORNL's code for comparing four unsupervised detectors that try to spot masquerade attacks on a car's internal network as the data streams in. [KNOWN: paper]
The problem: in a masquerade, an attacker replaces a module's messages while keeping the normal timing, so timing-based detectors miss it. ORNL's earlier timing benchmark left masquerades out of scope; our own lab measured the blind spot for two of its detectors. [KNOWN: paper; lab can-time-ids-road]
What goes in: ROAD signal time series, decoded from one vehicle's CAN traffic. The attack captures were recorded on a dynamometer; the training capture the paper names is normal road driving. [KNOWN: code, paper, ROAD paper https://arxiv.org/abs/2012.14600]
What happens: each detector slides a window over an attack capture and compares the window's signal relationships with the training capture. One compares distributions, one correlations, one DBSCAN clusters, and one (AHC) the hierarchy of signal clusters. It scores 180 window and offset settings. [KNOWN: code, reconstruction]
What comes out: AUC-ROC per attack type and setting, summarized in the paper's Table 2. [KNOWN]
Where humans act: someone downloads ROAD, supplies a preprocessing module that is not in the repo, and runs the four scripts and the metrics notebooks. [KNOWN: README, imports]
What it is not: not a deployed IDS, and it has no alert threshold. Its AUC ranks windows inside each attack capture, and no benign capture is scored. [KNOWN: helpers.py L652-L675 @ 695a24e]
Example: for a reverse-light attack, every 1-second window of the capture gets an AHC dissimilarity score against training. The AUC asks whether windows inside the injection interval score higher than windows outside it, in the same session.

## How the project is organized
Four entry scripts (`code/streaming-detector-*-ROAD.py`) share `code/helpers.py`. There are metrics notebooks and a conda `environment.yaml`, but no tests and no CI. `helpers.py` imports `signal_based_preprocess_functions`, which is not published. In 2024, sixteen development notebooks were deleted; git history keeps them at `bf3e3db`, with their printed outputs. Full reconstruction, with pinned line ranges: [deep-dives/can-online-benchmark/reconstruction.md](../deep-dives/can-online-benchmark/reconstruction.md).

## What we measured
We ran ORNL's detector code unchanged, with our own stand-in for the missing module, on ROAD's released files. The lab is [atlas/labs/can-online-benchmark-road](../atlas/labs/can-online-benchmark-road/README.md); the referee's verdicts are in [the verification log](../verification/log.md).
- **The published numbers reproduce, with one training capture.** Trained on `highway_street_driving_long`, the capture the paper names, every printed AHC value in Table 2 matches. `dyno_drive_basic_long`, the capture the code path suggests, misses by up to 0.34.
- **Clean data scores like the attacks.** Length-matched benign crops, labelled with each attack's own interval, give AUC bands that straddle 0.5 and contain Table 2's means for 4 of 5 attack types. The headline mean of per-attack maxima, 0.732, has an empirical p of 0.15.
- **The one outlier is explained by its own session.** For the three 0xD0 attacks, the pre-injection parts of the attack sessions land within 0.015 of the real AUCs, including reverse_light_off. [INFERRED: the session, not the injection, lifts that type]
- **A lead, not a finding.** The correlation detector beats its null on the correlated-signal attack (p = 0.048), one of ten tests at a floor of about 0.05.

## Related projects
| Project | Relation | Tag |
|---|---|---|
| [Time-Based CAN IDS Benchmark](can-time-ids-benchmark.md) | Earlier benchmark with some of the same authors; timing detectors that miss masquerades | [KNOWN: paper cites it] |
| [Signal Clustering Similarity CAN Masquerade Detector](can-signal-clustering-masquerade.md) | Whole-capture predecessor of the AHC detector | [KNOWN: paper, artifact study] |
| ROAD dataset (lead `road-can-dataset` in [leads](../discovery/leads.csv)) | Required input data | [KNOWN: README] |

## Known / Inferred / Unknown
- Known: as cited above and in the reconstruction and lab.
- Inferred: the deleted notebooks and an exact end-to-end match identify the preprocessing as an ID filter plus zero-order hold.
- Unknown: ORNL's internal decode pipeline and DBC; why the code path and the paper name different training captures; the rationale for the 0.005 s tolerance; DBSCAN, distribution-detector and r/α-tuning behaviour on these controls (not run).

## Sources
https://github.com/pmoriano/benchmarking-unsupervised-online-IDS-masquerade-attacks, https://www.osti.gov/doecode/biblio/141444, https://arxiv.org/abs/2406.13778, https://zenodo.org/records/10462796 (all accessed 2026-11-21 or 2026-11-22)
