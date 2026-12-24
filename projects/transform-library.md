# TRANSFORM (TRANsient Simulation Framework of Reconfigurable Models)

- Repo: https://github.com/ORNL-Modelica/TRANSFORM-Library, which GitHub now redirects to https://github.com/WyrdLab/TRANSFORM-Library [KNOWN: GitHub API, 2026-12-22]. The old org's profile says "Moved to github.com/WyrdLab". [KNOWN: https://github.com/ORNL-Modelica] WyrdLab's own profile describes open tools for engineering and simulation and doesn't mention ORNL, so its tie to ORNL is [UNKNOWN]. The project qualifies via DOE CODE code-5745 and the UT-Battelle copyright. [KNOWN]
- Official record: DOE CODE https://www.osti.gov/doecode/biblio/5745 (2017-09-26, ORNL, USDOE); the README's citation gives doi 10.11578/dc.20171025.2022 [KNOWN: catalog row; README "Citation"]
- Docs: README, the in-library `UsersGuide` package, and a separate training repo, TRANSFORM-Training [KNOWN]
- License: Apache-2.0, copyright 2017 UT-Battelle [KNOWN: README "License"]
- Status: active, last commit 2026-12-21, latest release v1.3.0 (2026-11-18) [KNOWN: git log and GitHub API, 2026-12-22]

## Walkthrough
TRANSFORM is a library of building blocks (pipes, pumps, heat exchangers, reactor cores, control systems) for simulating how a whole power plant behaves over time. [KNOWN: README; package names]
The problem: when a pump trips or power changes, heat and fluid move through a plant in seconds to hours, and designers need to know whether temperatures stay safe. Building that model from scratch for each new reactor design is slow. [INFERRED: standard background for system thermal-hydraulics]
What goes in: a plant model assembled from TRANSFORM components, plus their settings (sizes, materials, the fluid, such as water, molten salt, sodium or CO2). [KNOWN: `Media`, `Fluid`, `HeatExchangers` packages and the example folders]
What happens: Modelica, an equation-based modeling language, turns the connected components into one big set of equations, and a tool solves them through time. [KNOWN: README says it's Modelica based; Modelica definition is standard]
What comes out: temperatures, pressures, flows and power over time. [INFERRED]
Where humans act: an engineer builds the model and judges the transient. [INFERRED]
What it is not: not a neutron transport or fuel chemistry code. The `Nuclear` package has reactor kinetics (simple equations for how power rises and falls), not full core physics. [KNOWN: `Nuclear/ReactorKinetics`; INFERRED scope]
Example: the `Examples/MoltenSaltReactor` models simulate a molten-salt plant; a user could cut pump flow and watch the core outlet temperature rise. (The folder exists; the scenario is illustrative.)
The catch: until late 2026 the README named only Dymola, a paid commercial Modelica tool. Now it says to open the library in "a compatible Modelica IDE (e.g., Dymola, OpenModelica, etc.)" and that its tests run in both. OpenModelica is free. [KNOWN: README, 2026-12-22] Not every example works there yet: the changelog names some that don't finish or don't run in OpenModelica. [KNOWN: CHANGELOG.md, 1.2.0]

## What it is (plain English, 2-4 sentences)
An open Modelica library for modeling thermal-hydraulic energy systems and other multi-physics systems. [KNOWN: README] It ships ready-made examples for pressurized water reactors, small modular reactors, molten salt and sodium fast reactors, supercritical CO2 cycles, and a test facility called CIET. [KNOWN: `TRANSFORM/Examples/` folder names, fresh clone 2026-10-29]

## How it works (plain English, no jargon without definition)
1. Pick components from packages such as `Fluid`, `HeatExchangers`, `HeatAndMassTransfer`, `Electrical`, `Controls` and `Nuclear`. [KNOWN]
2. Choose a medium (fluid properties) from `Media`. [KNOWN]
3. Connect them graphically or in code into a plant model. [INFERRED: how Modelica tools work]
4. Simulate in Dymola or OpenModelica. [KNOWN: README, 2026-12-22]
5. Check the library itself with the regression tests, which now live in a separate repo, TRANSFORM-UnitTests. (In October 2026 they were `runAll_*.mos` scripts in this repo.) [KNOWN: README, 2026-12-22]

## How the project is organized
- Layout: `TRANSFORM/` with about 18 packages (Blocks, Controls, Electrical, Examples, Fluid, HeatAndMassTransfer, HeatExchangers, Math, Media, Nuclear, PeriodicTable, UsersGuide, Utilities and more), plus `LICENSE.txt`, `README.md`, a changelog, a contributing guide and a `plugin/` folder of skills for AI coding agents. [KNOWN: repo tree, 2026-12-22]
- `Nuclear/` subpackages: ClosureRelations, CoreSubchannels, DoseCalculations, FuelModels, PowerProfiles, ReactorKinetics. [KNOWN]
- Language and tools: Modelica, run in Dymola or OpenModelica. [KNOWN: README] Sibling repos in the same org include TRANSFORM-Training, TRANSFORM-Julia and ModelicaPy. [KNOWN: catalog row]
- Contributors: 17 distinct author names on the default branch (18 across all branches; 20 if name+email pairs are counted separately). [KNOWN: git shortlog on a fresh clone, 2026-10-29]
- Releases: 7 GitHub releases: four betas (2018-2019), then v1.1.0, v1.2.0 and v1.3.0 in November 2026. There is also a v1.0 tag. [KNOWN: GitHub API releases endpoint and git tags, 2026-12-22]
- Tests: regression tests in the TRANSFORM-UnitTests repo, run in Dymola and OpenModelica. [KNOWN: README] No CI workflow files in this repo; `.github/` holds only issue and pull request templates. [KNOWN: repo tree, 2026-12-22]
- Why Modelica: UNKNOWN.

## Timeline
| Date | Event | Source | Tag |
|---|---|---|---|
| 2017-07-26 | repo created | GitHub API (catalog) | [KNOWN] |
| 2017-09-26 | DOE CODE record code-5745 | DOE CODE | [KNOWN] |
| 2018-2020 | busiest years, 373, 187 and 169 commits | git log, author dates | [KNOWN] |
| 2022-2025 | slow, 8 to 16 commits a year | git log | [KNOWN] |
| 2026 | a burst: 425 commits so far, nearly all from 2026-10-30 on | git log, fresh clone 2026-12-22 | [KNOWN] |
| 2026-11 | v1.1.0, v1.2.0 and v1.3.0 released | GitHub API | [KNOWN] |
| 2026-12-21 | latest commit on the default branch | git log, fresh clone 2026-12-22 | [KNOWN] |

## Who uses it / why it matters
UNKNOWN from sources read. Molten salt use was seen only in a search summary. [INFERRED, not fetched] It matters because the advanced reactor designs ORNL works on need fast plant-level transient models before anything gets built. [INFERRED]

## Related projects
Filled by the connections pass, matching connections/map.md.
| Related item | Relationship | Source | Tag |
|---|---|---|---|
| Dymola | one of two tested tools (outside, commercial); map link 215 | https://github.com/WyrdLab/TRANSFORM-Library README | [KNOWN] |
| OpenModelica | the other tested tool (outside, free); some examples don't run in it; map link 215 | README; CHANGELOG.md | [KNOWN] |
| DOE CODE code-5745 | ORNL research org, USDOE sponsor; map link 215 | https://www.osti.gov/api/v1/records/code-5745 ; https://www.osti.gov/doecode/biblio/5745 | [KNOWN] |

## What stands out
For years the code was open but the practical door was a paid tool. The late-2026 releases change that: the README now says the tests also run in OpenModelica, which is free. Whether it runs on a Mac is [UNKNOWN]; nothing here was run, and no Mac test result was found.

## Ten questions (GOAL.md)
1. Problem and audience: plant-level transient thermal-hydraulics, for reactor and energy-system engineers. [KNOWN/INFERRED]
2. Place in the tree: nuclear energy systems modeling; the owning division is UNKNOWN.
3. Who pays: USDOE per DOE CODE, program UNKNOWN.
4. Code: Modelica in about 18 packages. [KNOWN]
5. Alive: yes, slow from 2022 to 2025, then very busy since late October 2026. [KNOWN: git log, 2026-12-22]
6. Outside users: UNKNOWN.
7. Connections: Dymola and OpenModelica (tools that run it), and the sibling training and Julia repos. [KNOWN]
8. What it teaches: a library can be open source while the tool that runs it is commercial, and free-tool support can come years later. [INFERRED from this case]
9. Student path: read the Examples folders to learn plant layouts. Running them needs Dymola or the free OpenModelica. [KNOWN: README] We haven't tried either.
10. Still unknown: users, funding program, WyrdLab's tie to ORNL, and whether it runs on a Mac.

## Known / Inferred / Unknown
- KNOWN: license, DOE CODE record, packages, examples, Dymola and OpenModelica testing (per the README) and history.
- INFERRED: outputs and significance.
- UNKNOWN: Mac behavior, users and funding program.

## Verification notes
Filled by the fact-check pass.

## Sources (URL, title, accessed date, what it supports)
- https://github.com/ORNL-Modelica/TRANSFORM-Library, repo, cloned 2026-10-29, supports README, layout and history (re-cloned from the WyrdLab address 2026-12-22 for the README, changelog, releases and dates)
- https://www.osti.gov/doecode/biblio/5745, DOE CODE record, accessed 2026-10-28 (discovery pass), supports ORNL, USDOE and the date

## Quality gate
- [x] Every load-bearing claim has a source and a tag
- [x] Facts are kept apart from interpretation
- [x] ORNL relationship is not overstated, and maturity verbs match the source
- [x] Walkthrough, flow, timeline and unknowns are present
- [x] Ten questions answered or marked UNKNOWN
- [x] No copied text beyond short cited quotes; people by role only
- [ ] Two fact-check sweeps done
- [ ] INDEX, catalog, LAB-TREE and connections map updated

## Fact-check notes (2026-10-29)
First-pass fact check against a fresh clone (commit history read 2026-10-29), the GitHub API, and the DOE CODE page for code-5745.
- Verified: Apache-2.0 and the 2017 UT-Battelle copyright (README); README "Requirements" names Dymola only; `runAll_*.mos` test scripts; DOE CODE record (release date 2017-09-26, ORNL research org, USDOE sponsor, DOI 10.11578/dc.20171025.2022); repo created 2017-07-26; last push 2026-10-14 UTC; package list and `Nuclear/` subpackages; example folders; `.github/` holds only issue templates; yearly commit counts 2018-2020 (373, 187, 169) and 2022-2026 (8 to 29), by author date, default branch.
- Commit count spot check (Rule 17): default branch 915 commits, all branches 960, fresh clone 2026-10-29. Yearly counts use author dates.
- Corrected: contributor count now says which way it is counted; added the 2026-09-30 last commit date next to the push date (they differ); filled an empty source tag on the examples list; noted 4 GitHub releases.
- OpenModelica stays UNKNOWN. The only mention in the repo is a link to OpenModelica's general Modelica course list inside `UsersGuide/Resources.mo`; that is not a statement of support.
- Side note: DOE CODE points its license link to `LICENSE.md`, while the repo file is `LICENSE.txt`. The license text itself matches (Apache-2.0).
- Nothing restricted or non-public found.

### Second pass (2026-10-29)
Skeptical reread; first-pass fixes confirmed in place and reading cleanly.
- License Apache-2.0: re-checked through the GitHub API license field, not just the README. Verified.
- DOI 10.11578/dc.20171025.2022: resolves through doi.org. Verified.
- "4 GitHub releases": cross-checked against the clone's tags (v0.1-beta to v0.4-beta, plus a `Before_MSL_4.0` tag). Verified.
- Dymola as the only stated requirement, and OpenModelica UNKNOWN: README re-read. Verified.
- Timeline: first commit 2017-08-14 comes after the repo's 2017-07-26 creation date; consistent. Last commit 2026-09-30 (author and committer). Verified.
- No corrections in this pass.
