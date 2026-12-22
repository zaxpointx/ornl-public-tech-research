
## History, build targets, funding (discovery pass) (accessed 2026-10-24)

### What the outside tells us that the inside doesn't
- Public activity peaked in 2023 and looked slower after that. Commits per year went 832, then 499, then 158 in 2025. There are no commits on the default branch after 2025-11-19. [KNOWN: git log] The v3.0.1 tag (2026-02-10) points at that 2025-11-19 commit. [KNOWN] Read at the time: a maintenance phase. That turned out wrong. On 2026-11-03 ORNL pushed about 300 commits made since mid-2025 and released v4.0.0, which adds Q-IRIS quantum support, more Julia support and first macOS compilation support. [KNOWN: git log, CHANGELOG 4.0.0, GitHub releases, 2026-12-22] The work had been going on in a non-public copy. [INFERRED, high]
- Public CI is one ubuntu-latest job. The repo also has a `.gitlab-ci.yml` and Slurm-driven test scripts. [KNOWN] Read: a non-public pipeline exists, out of scope (rule 16).
- No named supercomputer appears in the code. It targets vendor backends instead: hip in 134 files, cuda in 70, sycl in 16. [KNOWN: grep] That's unusual among the ORNL HPC codes read here. [INFERRED] Read: it's built to be portable across machines, not tuned for one facility. [INFERRED, medium]

### Signal ledger
| Signal | Value | Source | Tag |
|---|---|---|---|
| History | As seen 2026-10-24: first commit 2020-09-14, last 2025-11-19, 1,700 commits across all branches, 1,698 on default. After the 2026-11-03 push: 2,000 on default, last commit 2026-11-03 | git, 2026-12-22 | [KNOWN] |
| Commits per year | 2020: 1, 2021: 33, 2022: 177, 2023: 832, 2024: 499, 2025: 158 (345 after the November 2026 push), 2026: 115 (all from that push) | git log --all | [KNOWN] |
| Active / new author emails per year | 2020: 1/1, 2021: 2/1, 2022: 10/9, 2023: 6/1, 2024: 7/0, 2025: 7/2. 14 emails in total. Top three emails 54%, 20% and 14%; merged by name, one person has about 59% | git log | [KNOWN] |
| Tags | v1.0.0 2022-11-09, v1.0.1 and v2.0.0 2023-06-02, v3.0.0 2025-05-30, v3.0.1 2026-02-10, v4.0.0 2026-11-03 | git for-each-ref | [KNOWN] |
| CI | GitHub Actions on ubuntu-latest, plus a non-public GitLab pipeline (out of scope) | repo files | [KNOWN] |
| Funding | OSTI 2438809 and 3018176 list USDOE generically. DOE CODE record 65921 ("IRIS", added 2021-10-20) links this repo but lists no sponsor | OSTI API; https://www.osti.gov/doecode/biblio/65921 | [KNOWN]. The program is [UNKNOWN] |
| Wayback | Nearest captures 2022-08-06 and 2025-07-19 | availability API | [KNOWN], but only bounds the dates |

## Who actually uses it
Accessed 2026-10-24 (ET). Artifacts only (RULES 16). Detail in connections/map.md links 117-121.

**Outside vs inside:** The inside targets "extremely heterogeneous" systems (CPUs, GPUs, FPGAs, DSPs, quantum via QIR-EE). Outside, IRIS has no Spack or conda-forge package and 0 dependents; its visible users are ORNL's own layers on top of it (MatRIS, LaRIS, FFTX-IRIS, IRIS-GNN) and academic partners in papers (U. Tsukuba, Carnegie Mellon).

| Signal | Finding | Tag | Source |
|---|---|---|---|
| Spack | No `iris` package.py (404) | [KNOWN] | spack-packages builtin |
| conda-forge | `iris-feedstock` is SciTools Iris (weather library) | [UNRELATED] | github.com/conda-forge/iris-feedstock |
| PyPI | `pyiris` 0.0.2 "IRIS Python API", points to a non-ORNL GitHub copy; 11 downloads last month (2026-10-24; not users) | [KNOWN]; tie to ORNL IRIS [INFERRED] | https://pypi.org/pypi/pyiris/json |
| GitHub "used by" | "0 Repositories" | [KNOWN] | https://github.com/ORNL/iris/network/dependents |
| In-house users | MatRIS ("A Math library using IRIS", catalog row) plus LaRIS, FFTX-IRIS, IRIS-GNN papers | [KNOWN] | github.com/ORNL/MatRIS; OpenAlex |
| Partners | CHARM-SYCL & IRIS (eScience 2024) with U. Tsukuba; FFTX-IRIS with Carnegie Mellon | [KNOWN] | DOI 10.1109/e-science62913.2024.10678717; 10.1145/3624062.3624242 |

Reasoning: no packaging and no dependents, but a steady paper line building on it, suggests an ORNL research runtime used mostly by its own group and a few academic partners [INFERRED, medium confidence].
