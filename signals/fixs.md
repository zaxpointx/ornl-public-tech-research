<!-- history section (discovery pass) goes above -->

## History, build targets, funding (discovery pass) (accessed 2026-10-24)

### What the outside tells us that the inside doesn't
- It's small but speeding up. 77 commits in 2023, 35 in 2024, 244 in 2025 and 886 so far in 2026. [KNOWN: git log] Read: the project is in a heavy build phase right now, heading toward a 1.0. [INFERRED, medium]
- The version tags back that up: alpha and beta tags for v0.9.0 both landed on 2026-10-12. [KNOWN: git, as seen 2026-10-24] Both tags were later moved, and v0.9.0 itself came out on 2026-11-03, followed by v0.9.1 and v0.10.0 pre-releases in December. [KNOWN: GitHub releases, 2026-12-22]
- The DOE CODE record (code-110562, 2023-07-27) still points to an older GitHub home, Real-Sim-XIL/FIXS. [KNOWN: OSTI API] Read: the repo moved to the ORNL-Real-Sim account later. [INFERRED, high]
- Funding is DOE's Vehicle Technologies Office, under EERE's transportation side. [KNOWN: OSTI sponsor field] That matches its sister project Real-Twin. [KNOWN: OSTI code-147051]
- One author has 53% of commits, out of 16 emails. [KNOWN: git log] Merged by name, two people have about 82% across all branches. [KNOWN: git log, 2026-12-22]

### Signal ledger
| Signal | Value | Source | Tag |
|---|---|---|---|
| History | First commit 2023-07-26, last 2026-09-27. 1,242 commits on default branch. Side branches run to 2026-10-23 | git | [KNOWN] |
| Commits per year | 77, 35, 244, 886 (2023 to 2026, default branch). All branches: 115, 70, 382, 1,106 | git log | [KNOWN] |
| Active author emails per year | 5, 3, 9, 8. 16 emails. Top three 53%, 14%, 14% | git log | [KNOWN] |
| Tags | 9 on 2026-10-24, latest v0.9.0-alpha and -beta 2026-10-12 (since moved to November). Latest full release on 2026-12-22: v0.9.0, 2026-11-03 | git; GitHub releases | [KNOWN] |
| Funding | code-110562: EERE Vehicle Technologies Office | OSTI API | [KNOWN] |
| Old repo link | github.com/Real-Sim-XIL/FIXS in DOE CODE | OSTI API | [KNOWN] |

## Who actually uses it
Accessed 2026-10-24 (ET). Artifacts only (RULES 16): public registry, GitHub and OpenAlex reads; institution counts only, no individuals profiled. Downloads are not users.

**Outside vs inside:** FIXS is a young, actively developed ORNL co-simulation interface. Nearly all its indexed citations (2 in October, 7 of 8 in December) come from ORNL authors, and there's no package or dependent, so visible use is the ORNL team's own vehicle-in-the-loop work.

| Signal | Finding | Tag | Source |
|---|---|---|---|
| Registries | No `fixs` on PyPI, conda-forge or Spack (404) | [KNOWN] | registries |
| GitHub "used by" | "0 Repositories"; 19 stars, 4 forks, last push 2026-10-23 UTC | [KNOWN] | https://github.com/ORNL-Real-Sim/FIXS/network/dependents ; GitHub API |
| Citations | DOE CODE DOI 10.11578/dc.20230727.1 "Real-Sim Flexible Interface for X-in-the-loop Simulation (FIXS)": 2 citing works, both with an ORNL author. On 2026-12-22 OpenAlex lists 8, 7 with an ORNL author; most share co-authors at the University of Georgia, UT Dallas or Alabama | [KNOWN] | api.openalex.org |
| Namesakes | "FIXS X-in-the-loop" search hits on coronal loops and hysteresis loops are unrelated | [UNRELATED] | api.openalex.org |

Reasoning: inside-only use so far [INFERRED, medium confidence].
