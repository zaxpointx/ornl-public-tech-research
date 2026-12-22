Short brief: DOE CODE record with public code. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-12-22.
Second fact-check: 2026-12-22. License, status and results filled in from the repository, dataset and paper.

# CAN intermittent fault detection benchmark

- DOE CODE: https://www.osti.gov/doecode/biblio/145906, DOI 10.11578/dc.20241022.1 [1]
- The record links a public repository under an individual's account; reached through the record.
- License: MIT for the code [KNOWN: 1, GitHub API]; CC BY 4.0 for the dataset [KNOWN: 3]
- Status: quiet: 43 commits, 2024-10-22 to 2025-01-21. [KNOWN: GitHub API, 2026-12-22]
- ORNL relationship (RULES 13): KNOWN: OSTI research org ORNL, sponsor DOE's Laboratory Directed Research and Development (LDRD) program [1].
- Years visible in public sources: 2024 to 2025

## Walkthrough (plain language)
- **What it is:** Code and data comparing machine-learning and deep-learning models for catching intermittent faults in vehicle CAN data in a streaming setting. [KNOWN: 1]
- **The problem:** Faults that come and go are hard to catch, and the same signals matter for safety and security. [KNOWN: 1]
- **What goes in:** Labeled CAN time series. [KNOWN: 1]
- **What happens:** Eight models (three classic, five deep learning) are compared using time-series cross-validation. [KNOWN: repository README]
- **What comes out:** Benchmark results. In the authors' preprint, a sliding window gave higher median precision-recall scores than a training set that keeps growing, especially for deep models. [KNOWN: 2, not independently checked]
- **Where humans act:** Researchers pick the models. [INFERRED]
- **What it is not:** Not an intrusion detector, though the methods overlap. [INFERRED]
- **Example:** The team disconnected a power wire, or unplugged spark plug power, on a real vehicle and labeled when each fault was on. [KNOWN: 3]
- **Unknown:** Whether anyone outside the team has reproduced the results.

## How it works
1. Supervised classification with time-series cross-validation. [KNOWN: 1]

## Outside-in signals
- The dataset page credits ORNL's LDRD program in part [KNOWN: 3], meaning ORNL spent some of its own discretionary research money on CAN analytics. [INFERRED]

## What stands out (interpretation)
A good template for a student ML project: a fixed dataset, several models, honest validation.

## Related
- [ROAD dataset](road-can-dataset.md). [INFERRED: same data domain]

## Known / Inferred / Unknown
- KNOWN: Purpose, sponsor, license, main result as reported by the authors.
- INFERRED: Overlap with security.
- UNKNOWN: Independent reproduction.

## Sources (accessed 2026-11-21 unless noted)
1. https://www.osti.gov/doecode/biblio/145906 (DOE CODE record and OSTI API); supports: description, sponsor, date, license
2. https://arxiv.org/abs/2506.12183 (authors' preprint, 2025-06-13; accessed 2026-12-22); supports: results
3. https://zenodo.org/records/12807317 (dataset; accessed 2026-12-22 via the Zenodo API); supports: how faults were made, dataset license, funding, link to the preprint

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22 and its fixes are in the text above. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
