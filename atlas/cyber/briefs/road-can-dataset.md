Short brief: public dataset. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-11-21.
Second fact-check: 2026-12-22. Contents re-checked against the PLOS ONE paper and DataCite; lab link and vehicle note corrected. Zenodo's API refused the request (403), so download counts were not refreshed.

# ROAD (Real ORNL Automotive Dynamometer) CAN intrusion dataset

- Dataset: https://zenodo.org/records/10462796 [1]
- Paper: https://doi.org/10.1371/journal.pone.0296879 (PLOS ONE, 2024-01-22) [3]; preprint: https://arxiv.org/abs/2012.14600 [2]
- License: CC BY 4.0 [KNOWN: Zenodo API, 1; DataCite, 4]
- Status: quiet (this record was registered 2024-01-05; no newer version found, 2026-12-22). [KNOWN: 4] Still in use: Zenodo showed 7,279 downloads (3,255 unique) on 2026-11-21. [KNOWN: Zenodo API]
- ORNL relationship (RULES 13): KNOWN: the Zenodo record's title names ORNL and its first creator is listed under Oak Ridge National Laboratory [1].
- Years visible in public sources: 2020 (v1) to 2024 (record update and journal paper)

## Walkthrough (plain language)
- **What it is:** More than 3.5 hours of real CAN traffic from one vehicle, including labeled attacks, published so researchers can test CAN intrusion detectors on real data. The attacks were run on a dynamometer; the normal driving was recorded both on a dynamometer and on roads. [KNOWN: 1, 3]
- **The problem:** Many CAN IDS studies used synthetic or private data, so results couldn't be compared. [KNOWN: 2]
- **What goes in:** n/a (it is data). It holds ambient driving plus fuzzing, fabrication, advanced attacks and simulated masquerade attacks: 33 attack captures (about 30 minutes) and 12 ambient captures (about 3 hours). [KNOWN: 4]
- **What happens:** Provided as raw CAN logs and, for 17 of the 33 attack captures and all ambient ones, as decoded signal time series. [KNOWN: 4]
- **What comes out:** A benchmark anyone can download. [KNOWN: 1]
- **Where humans act:** Researchers train and test detectors. [KNOWN]
- **What it is not:** Not code. [KNOWN]
- **Example:** Train a timing-based detector on ambient captures and check whether it flags the fabrication captures. (Illustrative.)
- **Unknown:** The vehicle model. The authors say their organization won't let them disclose it, give only a mid-2010s model year, and obfuscated the data to keep it anonymous. [KNOWN: 3]

## How it works
1. Download, unzip, and parse candump logs or signal CSV files. [INFERRED from 1]

## Outside-in signals
- Thousands of downloads make this the most-used public ORNL cyber artifact we found, by raw counts. [KNOWN: numbers; INFERRED: ranking, since most artifacts have no comparable counter]
- This repository has a [lab that reproduces a timing-based CAN IDS on ROAD](../../labs/can-time-ids-road/README.md).

## What stands out (interpretation)
This is the dataset to start with for any CAN project on a laptop.

## Related
- [CAN-D](../../../projects/can-d.md): the algorithm used to make the decoded signal series. [KNOWN: 4]

## Known / Inferred / Unknown
- KNOWN: Contents, license, downloads.
- INFERRED: Ranking.
- UNKNOWN: Vehicle identity (withheld on purpose).

## Sources (accessed 2026-11-21 unless noted)
1. https://zenodo.org/records/10462796 (Zenodo record via API); supports: contents, license, stats
2. https://arxiv.org/abs/2012.14600 (arXiv preprint); supports: abstract, version history (abstract read 2026-12-22)
3. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0296879 (PLOS ONE paper, same team; accessed 2026-12-22); supports: collection method, vehicle anonymity
4. https://api.datacite.org/dois/10.5281/zenodo.10462796 (DataCite copy of the Zenodo metadata; accessed 2026-12-22); supports: license, dates, capture counts, CAN-D use

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22; the line at the top says what could not be reopened. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
