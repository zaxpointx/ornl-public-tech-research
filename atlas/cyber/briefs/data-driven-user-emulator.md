Short brief: DOE CODE record, paper and patent; closed source. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-12-22.
Second fact-check: 2026-12-22. A 2021 paper, a public data release and a 2025 patent were found; the brief had said nothing existed beyond the record.

# Data Driven User Emulator

- DOE CODE: https://www.osti.gov/doecode/biblio/96071 [1]
- Paper: https://www.osti.gov/biblio/1813180 ("D2U", CSET workshop, 2021-08) [2]
- License: Closed source [KNOWN: 1]; patented, US 12,307,273 B2, granted 2025-05-20 to ORNL's operator UT-Battelle. [KNOWN: 3]
- Status: unknown (software not public; record dated 2020-09-01). The paper's public repository of training data and sample files was last updated 2021-07-29 and shows no license. [KNOWN: GitHub API, 2026-12-22]
- ORNL relationship (RULES 13): KNOWN: OSTI research org ORNL [1].
- Years visible in public sources: 2020 to 2025

## Walkthrough (plain language)
- **What it is:** Software that drives real applications the way a person would, using models learned from real user data, to generate realistic traffic for testing intrusion detection. [KNOWN: 1]
- **The problem:** Traffic that doesn't look human makes IDS tests misleading. [KNOWN: 1]
- **What goes in:** Real user behavior data. [KNOWN: 1]
- **What happens:** Data-science models choose actions that drive actual applications. [KNOWN: 1]
- **What comes out:** Realistic background traffic. [KNOWN: 1]
- **Where humans act:** Experimenters configure it. [INFERRED]
- **What it is not:** Not an attack generator. [INFERRED: the record describes only normal user behavior]
- **Example:** A model learns the order in which one person uses their applications, then writes new, similar sequences to configuration files that drive machines on a range. [KNOWN: 2]
- **Unknown:** Code, and how well it works beyond the authors' own early test, which used data from a single researcher. [KNOWN: 2]

## How it works
1. Models trained on sequences of application use generate new sequences, which custom software replays on end devices. [KNOWN: 2] That the paper and the record describe the same software is INFERRED from the shared name and overlapping credited authors.

## Outside-in signals
- The paper says it was deployed in a cyber range to test defensive tools. [KNOWN: 2] That it is the range in the 2021 cyber-range paper is INFERRED.

## What stands out (interpretation)
Background traffic is the unglamorous half of every security experiment.

## Related
- [ORCA and pcapmunger](orca.md). [INFERRED]

## Known / Inferred / Unknown
- KNOWN: Purpose, method, patent.
- INFERRED: Which range; that record and paper match.
- UNKNOWN: Code, users.

## Sources (accessed 2026-11-21 unless noted)
1. https://www.osti.gov/doecode/biblio/96071 (DOE CODE record and OSTI API); supports: description, closed source
2. https://www.osti.gov/biblio/1813180 and https://cset21.isi.edu/papers/cset21-13.pdf (D2U paper; accessed 2026-12-22); supports: method, range deployment, single-researcher data, link to the public data repository
3. https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12307273 (US patent, first page read; accessed 2026-12-22); supports: patent number, date, owner

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22 and its fixes are in the text above. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
