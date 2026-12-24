
## History, build targets, funding (discovery pass) (accessed 2026-10-24)

### What the outside tells us that the inside doesn't
- This is the oldest codebase in batch 06. The first commit is 2012-08-31, and there have been commits every year since, from 35 in 2016 to 328 in 2020. [KNOWN: git log] Read: long-running funded work, not a one-off. [INFERRED, high]
- One person has about half the commits. The top three emails each have about 23 to 25%, but two of them belong to the same person. The next person has 25%, and 2 to 8 author emails are active in any given year. [KNOWN: git log, 2026-12-22] Read: a small team with a clear lead developer. [INFERRED, medium]
- The money comes from both fusion and fission programs. Among 108 OSTI records matching "xolotl", Advanced Scientific Computing Research is named on 35, Fusion Energy Sciences on 32, Nuclear Energy on 31 and NNSA on 23. [KNOWN: OSTI API, 2026-12-22; the first pass saw only 40 records and ranked Nuclear Energy first] Read: it started as fusion plasma-surface work and grew into fission fuel, which matches the README's two domains. [INFERRED, medium; the keyword hits may include other uses of the word]
- CI runs on macos-latest and ubuntu-latest only, and no named supercomputer appears in the code (hip in 4 files, cuda in 3). [KNOWN]

### Signal ledger
| Signal | Value | Source | Tag |
|---|---|---|---|
| History | First commit 2012-08-31, last 2026-10-21. 2,292 commits across all branches, 2,097 on default | git | [KNOWN] |
| Commits per year | 9, 210, 270, 36, 35, 72, 216, 205, 328, 260, 173, 162, 153, 77, 86 (2012 to 2026) | git log --all | [KNOWN] |
| Active author emails per year | 2, 5, 5, 3, 3, 4, 3, 5, 5, 6, 8, 5, 4, 2, 5. 30 emails in total, about 21 people. Top three emails 25%, 25%, 23%; two are the same person | git log | [KNOWN] |
| Tags | 29, the last three v3.2.3 2025-12-15, v3.3.0 2026-03-03, v3.4.0 2026-09-03 | git | [KNOWN] |
| Funding | OSTI 1513390 (ASCR). Keyword hits: ASCR 35, FES 32, NE 31, NNSA 23 of 108. DOE CODE record 63304 lists no sponsor | OSTI API; DOE CODE, 2026-12-22 | [KNOWN] for 1513390. The mix is [INFERRED] |
| Wayback | Nearest captures 2018-06-17, 2022-03-07 and 2026-03-05 | availability API | [KNOWN], but only bounds the dates |
| Note | GitHub history starts in 2012, which fits the 2012 LICENSE date. That eases the reading-pass open question about earlier history living elsewhere | git | [INFERRED, medium] |

## Who actually uses it
Accessed 2026-10-24 (ET). Artifacts only (RULES 16). Detail in connections/map.md links 136-140.

**Outside vs inside:** The inside models plasma-facing divertor materials and fission fuel. Outside, the six copyright holders, the Spack package and fission-gas papers with INL, LANL and U. Florida show a multi-lab fusion/fission materials community, broader than ORNL alone; there is no PyPI or conda presence and 0 GitHub dependents.

| Signal | Finding | Tag | Source |
|---|---|---|---|
| Spack | `xolotl` package.py exists (3.1.0; depends on "petsc ~fortran +kokkos") | [KNOWN] | spack-packages builtin xolotl |
| conda-forge / PyPI | None (404) | [KNOWN] | github.com/conda-forge; pypi.org |
| GitHub "used by" | "0 Repositories" | [KNOWN] | https://github.com/ORNL-Fusion/xolotl/network/dependents |
| Copyright holders | UT-Battelle, U. Tennessee, UChicago Argonne, U. Florida, Penn State, U. Michigan | [KNOWN] | LICENSE |
| Citations | OpenAlex "xolotl cluster dynamics": 65 hits, incl. a 2022 UO2 fission-gas paper (INL, LANL, ORNL, U. Florida; 33 cites) and a 2023 outside-university paper on accelerating cluster dynamics for fission gas | [KNOWN] list; whether each uses Xolotl [INFERRED] from titles/abstracts | api.openalex.org |
| Downloads | Not applicable (no package registry with stats) | [KNOWN] | n/a |

Reasoning: source-built HPC code with Spack packaging and multi-institution authorship suggests users are DOE fusion/fission materials teams and partner universities [INFERRED, medium confidence].
