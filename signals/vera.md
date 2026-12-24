# Signals: vera


## History, build targets, funding (discovery pass) (accessed 2026-10-24)

### What the outside tells us that the inside doesn't
- VERA outlived the program that built it. CASL was the DOE hub that made it. A full rerun on 2026-12-22 found 417 ORNL OSTI records mentioning both VERA and CASL. They peaked at 64 in 2017 and 57 in 2020, then fell to 36 in 2022, 11 in 2025 and 6 in 2026. [KNOWN, rough] Read: the CASL-branded wave is winding down, but the reactor work keeps going. For example, 2025 and 2026 reports on boiling-water-reactor modeling in MPACT, VERA's core solver (OSTI 3002716, 3027390). [KNOWN for the reports; the trend is INFERRED, medium]
- The named funder is mostly Nuclear Energy (106 of 417 records, 17 of them naming its NEAMS modeling program), plus 45 Office of Science records and a few NRC ones. Most just say "USDOE". [KNOWN: OSTI API, 2026-12-22]
- The VERA Infrastructure software record (OSTI 1546053) is from 2018-12-18 and lists "USDOE". [KNOWN]
- No Wayback check this round. The archive's API kept failing. [UNKNOWN]
- Source: OSTI API (osti.gov/api/v1), ORNL-filtered by research_org. Word searches can pull namesakes, so counts are rough. We found no public code, so there are no commit or build-target signals. [UNKNOWN: whether any exists]

### Signal ledger
| Signal | Value | Source | Tag |
|---|---|---|---|
| Infrastructure record | OSTI 1546053, 2018-12-18, USDOE | OSTI API | [KNOWN] |
| VERA plus CASL records per year | 2016:37, 2017:64, 2018:33, 2019:41, 2020:57, 2021:26, 2022:36, 2023:31, 2024:20, 2025:11, 2026:6 | OSTI API, all pages, 2026-12-22 | [KNOWN], rough |
| Sponsors | USDOE 286, NE 106 (17 naming NEAMS), SC 45, NRC 2 | OSTI API, 417 records, 2026-12-22 | [KNOWN] |
| Recent work | BWR decusping reports 2025-02, 2026-03 | OSTI 3002716, 3027390 | [KNOWN] |
| Wayback | Not checked | | [UNKNOWN] |

## Who actually uses it
Accessed 2026-10-24 (ET). Artifacts only (RULES 16): public registry and OpenAlex reads; institution counts only, no individuals profiled. Downloads are not users. VERA has no public repo or package.

**Outside vs inside:** About two thirds of the papers citing VERA's core-simulator methodology paper have no ORNL author, which fits its multi-partner origin, but there's no public code trace at all.

| Signal | Finding | Tag | Source |
|---|---|---|---|
| Registries | PyPI `vera` 0.3.2 is a CLI for "VERA documents", a namesake | [UNRELATED] | https://pypi.org/pypi/vera/json |
| Public repo / dependents | None found; the site links a license page, not a repo or download | [UNKNOWN] whether any exists | https://vera.ornl.gov/ |
| Citations | "VERA Core Simulator Methodology for Pressurized Water Reactor Cycle Depletion" (Nucl. Sci. Eng. 2017, 10.13182/nse16-39): 93 citing, 30 with ORNL author. Recent ORNL VERA-MPACT reports (e.g. OSTI 3002716, 2025) have 0 to 4 cites | [KNOWN] | api.openalex.org |

Reasoning: an industry and lab tool known mainly through papers [INFERRED, low confidence].
