# Searched but not found

| date | project | query | where | note |
|---|---|---|---|---|
| 2026-10-24 | mantid | "Mantid" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no software record (earlier team finding, re-run batch 5) (discovery pass) |
| 2026-10-24 | xolotl | "Xolotl" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no software record (earlier team finding, re-run batch 5) (discovery pass) [superseded 2026-12-22: DOE CODE record 63304 exists, https://www.osti.gov/doecode/biblio/63304] |
| 2026-10-24 | hecbench | "HeCBench" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no hits (discovery pass) |
| 2026-10-24 | iris | "IRIS" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no relevant hits; name collides with unrelated records (discovery pass) |
| 2026-10-24 | flowcept | "Flowcept" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | only hit was an unrelated ORNL record (REDI) [UNRELATED] (discovery pass) |
| 2026-10-24 | stellarator-tools | "Stellarator", "PARVMEC" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no hits (discovery pass) |
| 2026-10-24 | snapred | "SNAPRed" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no hits (discovery pass) |
| 2026-10-24 | olcf-user-docs | "OLCF User Documentation" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no record; docs, not code (discovery pass) |
| 2026-10-24 | gedi-tutorials | "GEDI tutorials" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no relevant hits (discovery pass) |
| 2026-10-24 | adamantine | "adamantine" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no software record; a non-software search found journal article OSTI 2472702 naming ORNL (discovery pass) |
| 2026-10-24 | oncat | "ONCat" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no hits (discovery pass) |
| 2026-10-24 | post-processing-agent | "post processing agent" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no hits (discovery pass) |
| 2026-10-24 | live-data-server | "live data server" | OSTI records API (osti.gov/api/v1/records, product_type=Software) | no hits (discovery pass) |
| 2026-10-24 | situ | "Situ" sorted newest | OSTI records API (all types) | no newer Situ record; hits are unrelated in-situ papers [UNRELATED] (discovery pass) |
| 2026-10-24 | shift-exnihilo | "Shift" "Monte Carlo" "radiation transport" | OSTI records API (all types) | nothing naming the Radiation Transport Group (discovery pass) |
| 2026-10-24 | roof-savings-calculator | "Roof Savings Calculator" | OSTI records API (all types) | no software record newer than 2013-14; possible lead OSTI 1651267 (2019 ORNL cool-roof tool comparison), not yet read (discovery pass) |
| 2026-10-24 | cyberwheel | "Automating Cyber Defense Using Reinforcement Learning" | OSTI records API | only FY2025 report 3025007/3027393; no FY2023/FY2024 LDRD report hit giving start year (connections pass) |
| 2026-10-24 | cyberwheel | ORNL fork of FIREWHEEL | github.com/ORNL, Cyberwheel repo | no fork found; modifications appear to be model components only (connections pass) |
| 2026-10-24 | cyberwheel | predecessor ORNL cyber RL project | OSTI records API "credited developer A reinforcement learning cyber" | no pre-2024 ORNL cyber-RL predecessor found (connections pass) |
| 2026-10-24 | roof-savings-calculator | https://www.roofcalc.com/ | direct fetch | HTTP 404 'Site Not Configured'; rsc.ornl.gov shows only the generic ornl.gov home page (discovery pass) |
| 2026-10-24 | shift-exnihilo | current name of Radiation Transport Group | ornl.gov / web search | no current group page found; 2015 JCP paper OSTI 1237627 names the group (discovery pass) |
| 2026-10-24 | landscan | LandScan HD / USA per-dataset resolution | landscan.ornl.gov (home page + public app text); /about, /viewer and dataset sub-URLs gave 403 | no per-dataset resolution stated (discovery pass) |
| 2026-10-24 | landscan | LandScan USA day vs night method detail | landscan.ornl.gov public text | only 'day-night (diurnal) population dynamics' stated; detailed wording is for Mosaic (discovery pass) |
| 2026-10-24 | exaca | ExaCA → Finch dependency | LLNL/ExaCA build files, DOE CODE 68592 | no dependency; only a README mention of Finch (connections pass, map) |
| 2026-10-24 | mantid / xolotl / flowcept | project name | OSTI records API (product_type=Software) | no matching software record for any of the three (connections pass, map) |
| 2026-10-24 | real-twin | "CARLA" | Real-Twin README + pyproject.toml | not mentioned; only SUMO/VISSIM/AIMSUN (connections pass, map) |
| 2026-10-24 | shift-exnihilo / vera | Shift or CTF in VERA | https://www.ornl.gov/onramp/casl (WebFetch; curl blocked by Cloudflare) | page is only a 2015 CASL ALCC request stub (J. Turner); no Shift/CTF content (connections pass) |
| 2026-10-24 | real-twin | contributors | GitHub contributors API ORNL-Real-Sim/Real-Twin | returned empty (connections pass, map) |
| 2026-10-24 | shift-exnihilo | current name of ORNL Radiation Transport Group | ornl.gov (per discovery notes batch 05) | no current group page found; 2016 name only (connections pass, map pass 7) |
| 2026-10-24 | landscan | per-dataset resolution of LandScan HD / USA | landscan.ornl.gov public pages (per discovery notes batch 05) | no per-dataset figure; sub-URLs 403/timeout (connections pass, map pass 7) |
| 2026-10-24 | live-data-server | dependency file listing Mantid or post-processing-agent | live-data-server brief (repo README, src/) | none; both ties only INFERRED (connections pass, map pass 8) |
| 2026-10-24 | post-processing-agent | upload call to live-data-server | post-processing-agent brief (code not re-checked) | not found/not checked; link 107 stays INFERRED (connections pass, map pass 8) |
| 2026-10-24 | vera | Shift or CTF named as VERA component | OSTI 1237627 description, OSTI 1546053 description | only a VERA benchmark-suite mention for Shift; no component statement (fact-check sweep 2) |
| 2026-10-24 | energyplus | "flagship" or "main" wording, or a lead-lab statement | EnergyPlus README, OSTI 1395245 | not found; NREL/NLR lead stays INFERRED (fact-check sweep 2) |
| 2026-10-24 | scale | SCALE 6.3 validation overview volume | OSTI records API "SCALE 6.3 Validation" | no overview record; fifth-volume count stays INFERRED (fact-check pass) |
| 2026-10-24 | gitr | "GITR" | OSTI records API (product_type=Software) | no DOE CODE record (fact-check pass) |
| 2026-10-24 | cyberwheel | PI designation for LDRD 11049 | OSTI 3025007 p. 13 (project 11049 section) | not found; only a three-name team line (reading pass, deep dive) |
| 2026-10-24 | cyberwheel | owning division or group name | ORNL/cyberwheel README, DOE CODE code-134699, OSTI 2478356 | not found in those sources at that time; 2026-11-04 ORNL research directory lists Cyberwheel under Cybersecurity Research associated with National Security Sciences (ledger Z01). Administrative ownership remains unknown. |
| 2026-10-24 | cyberwheel | "deployed" or "production" wording | README, v1.1.0/v2.0 release notes, DOE CODE code-134699, OSTI 3025007 p. 13 | not found; "deployable in live networks" appears only as a goal (reading pass, deep dive) |
| 2026-10-24 | cyberwheel | commits after 2025-08-26 | GitHub commits API, ORNL/cyberwheel | none (reading pass, deep dive) |
| 2026-10-24 | cyberwheel | LDRD 11049 or contract number on the DOE CODE / CSET records | OSTI records API code-134699, 2478356 | no project number on either (fact-check pass) |
| 2026-10-24 | cyberwheel | what exactly was modified in Firewheel | OSTI 3025007 p. 13 | report says only "modified version" (fact-check pass) |
| 2026-10-24 | cyberwheel | "Cyberwheel" in the abstracts of papers citing DOI 10.1145/3675741.3675752 | Semantic Scholar citations API (33 citing) | 29 of 33 abstracts don't name it; full texts not read (reading pass, deep dive) |
| 2026-10-24 | cyberwheel | author lists for 3 citing papers that use Cyberwheel | Semantic Scholar paper API | empty responses (likely rate limit); outside-ORNL authorship UNKNOWN (reading pass) |
- 2026-10-24 | landscan | award year for R&D 100 | landscan.ornl.gov page bundle | not stated
- 2026-10-24 | landscan | /licensing page direct fetch | curl and WebFetch both 403 | used site bundle text instead
- 2026-10-24 | autobem | abstract or AutoBEM mention for data-center paper | OSTI 3384902 | no description in record
- 2026-10-24 | autobem | any AutoBEM software release after 2023 | DOE CODE 115947, Constellation | none found
| 2026-10-24 | cyberwheel | PyPI package / conda-forge feedstock / Spack package.py | pypi.org JSON, github.com/conda-forge, spack-packages builtin | all 404; GitHub dependents "0 Repositories" (connections pass, signals) |
| 2026-10-24 | hydragnn | conda-forge feedstock / Spack package (hydragnn, py_hydragnn) | github.com/conda-forge, spack-packages builtin | 404; GitHub dependents only PyPI mirror repos (connections pass, signals) |
| 2026-10-24 | datafed | conda-forge feedstock / Spack package (datafed, py_datafed); PyPI pydatafed, datafed-cli | github.com/conda-forge, spack-packages builtin, pypi.org | 404 (only `datafed` on PyPI exists); GitHub dependents "0 Repositories" (connections pass, signals) |
| 2026-10-24 | cyberwheel, hydragnn, datafed | GitHub code search for imports | github.com/search?type=code | not reachable: requires login (connections pass, signals) |
| 2026-10-24 | cyberwheel | pypistats recent downloads | pypistats.org API | 404, no package (connections pass, signals) |
| 2026-10-24 | flowcept | "datafed", "globus", "hydragnn", "mantid" | ORNL/flowcept repo (code, docs, examples; shallow clone grep) | no mentions; links 18 and 19 stay UNKNOWN (connections pass, map pass 12) |
| 2026-10-24 | flowcept | conda-forge feedstock / Spack py_flowcept | github.com/conda-forge, spack-packages builtin | 404 (connections pass, map pass 12) |
| 2026-10-24 | flowcept | owning ORNL group | LICENSE, README, LDRD report 11521 | no group named; [UNKNOWN] (connections pass, map pass 12) |
| 2026-10-24 | discovery pass | signals pilot | Wayback CDX API (web.archive.org/cdx) for the three repo URLs | Timed out or returned nothing, so the availability API was used instead. Earliest-capture dates are bounds only |
| 2026-10-24 | discovery pass | cyberwheel | Job postings naming Cyberwheel | No hits |
| 2026-10-24 | discovery pass | datafed | Job postings naming DataFed | No hits |
| 2026-10-24 | discovery pass | hydragnn | Job postings naming HydraGNN on jobs.ornl.gov directly | Official posting not found (a social-media mention was out of scope under rule 16 and has been removed) |
| 2026-10-24 | iris | Spack package `iris`; PyPI iris-runtime, iris-ornl | spack-packages builtin, pypi.org | 404; conda-forge iris-feedstock is SciTools Iris (UNRELATED) (connections pass, map pass 13) |
| 2026-10-24 | iris | "hecbench", "tasmanian", "frontier", "olcf", "ExCL" | ORNL/iris README, docs, apps READMEs (shallow clone grep) | no mentions; HeCBench link 20 stays UNKNOWN (connections pass, map pass 13) |
| 2026-10-24 | iris | funding/acknowledgement statement | ORNL/iris README | none found (connections pass, map pass 13) |
| 2026-10-24 | iris | GitHub dependents | github.com/ORNL/iris/network/dependents | "0 Repositories" (connections pass, map pass 13) |
| 2026-10-24 | oncat | Release notes | public pages (oncat.ornl.gov overview) | release notes not linked from public pages; the overview shows a "Release Notes" label but no followable link was used (reading pass; guessed path withdrawn by editorial decision, rule 16) |
| 2026-10-24 | discovery pass | laris | GitHub repo search "laris" (all orgs and org:ORNL), plus OSTI software records | Only OSTI 2000309, a conference paper. No public code |
| 2026-10-24 | discovery pass | iris-gnn | GitHub search "iris-gnn", plus OSTI | Only OSTI 2538031, a conference paper. No public code |
| 2026-10-24 | discovery pass | fftx-iris | GitHub search "fftx iris", plus OSTI | Only OSTI 2439840, a conference paper. No public code |
| 2026-10-24 | adamantine | Spack package / conda-forge feedstock / PyPI | spack-packages builtin, github.com/conda-forge, pypi.org | all 404; GitHub dependents "0 Repositories" (connections pass, map pass 14) |
| 2026-10-24 | adamantine | "ORNL", "Oak Ridge", "Myna", "ExaCA", "Finch" | adamantine README | none (connections pass, map pass 14) |
| 2026-10-24 | adamantine | specific EERE office (AMO/AMMTO) or MDF tie | OSTI 2472702 | only "EERE" generic (connections pass, map pass 14) |
| 2026-10-24 | tasmanian | conda-forge feedstock; GitHub dependents | github.com/conda-forge; github.com/ORNL/TASMANIAN/network/dependents | 404; "0 Repositories" (connections pass, map pass 14) |
| 2026-10-24 | tasmanian | "iris", "hecbench", "qiree" | TASMANIAN README | none; IRIS tie stays UNKNOWN (connections pass, map pass 14) |
| 2026-10-24 | tasmanian | OpenAlex citing count | api.openalex.org search "TASMANIAN sparse grid" | 888 noisy hits, not usable as a count (connections pass, map pass 14) |
| 2026-10-24 | oncat | ONCat tie to Mantid / data-workflow / live-data-server | projects/oncat.md, map sources | not sourced; UNKNOWN (connections pass, map pass 14) |
| 2026-10-24 | hydragnn / datafed | Flowcept tie (links 18, 19) | signals/hydragnn.md, signals/datafed.md | none (connections pass, map pass 14) |
| 2026-10-24 | xolotl | DOE CODE / OSTI software record | per reading-pass brief and editorial note | none; research org UNKNOWN (connections pass, map pass 15) [editor 2026-10-24: superseded, the fact-check found OSTI 1513390 (ORNL paper calling Xolotl "our cluster dynamics model")] |
| 2026-10-24 | xolotl | conda-forge feedstock; PyPI; GitHub dependents | github.com/conda-forge, pypi.org, dependents page | 404 / 404 / "0 Repositories" (connections pass, map pass 15) |
| 2026-10-24 | xolotl | "tasmanian" | whole Xolotl repo (shallow clone grep) | none; marked UNRELATED (connections pass, map pass 15) |
| 2026-10-24 | qiree | PyPI / Spack / conda-forge package; GitHub dependents | pypi.org, spack-packages builtin, github.com/conda-forge, dependents page | 404 x3; "0 Repositories" (connections pass, map pass 16) |
| 2026-10-24 | qiree | LICENSE-APACHE, LICENSE-MIT named in COPYRIGHT | ORNL-QCI/qiree main branch | missing (404; fact-check confirmed) (connections pass, map pass 16) |
| 2026-10-24 | xacc | Spack package | spack-packages builtin xacc | 404 (connections pass, map pass 16) |
| 2026-10-24 | exago | "sundials", "gridkit" | ORNL/ExaGO top-level CMakeLists.txt | none (connections pass, map pass 16) |
| 2026-10-24 | cabana | ExaCA or adamantine reference | Cabana README | none (connections pass, map pass 16) |
| 2026-10-24 | hecbench | OSTI / DOE CODE software record | OSTI records API (product_type Software) per the discovery and reading passes | none (connections pass, map pass 17) |
| 2026-10-24 | hecbench | "ExCL", "Experimental Computing", "acknowledg" | ORNL/HeCBench README (current master) | none; link 11 ExCL part now UNKNOWN (connections pass, map pass 17) |
| 2026-10-24 | hecbench | "iris", "tasmanian" | ORNL/HeCBench README | none; link 20 stays UNKNOWN, TASMANIAN UNRELATED (connections pass, map pass 17) |
| 2026-10-24 | hecbench | GitHub dependents; package registries | dependents page; n/a | "0 Repositories"; no packages (connections pass, map pass 17) |
| 2026-10-24 | hecbench | "frontier" | ORNL/HeCBench README | not named (connections pass, map pass 17) |
| 2026-10-24 | xacc | named successor ("successor", "deprecated", "moved", "no longer") | eclipse-xacc/xacc README, NOTICE; OSTI 1339995 | none; link 163 UNKNOWN (connections pass, map pass 18) |
| 2026-10-24 | xacc | conda-forge feedstock; GitHub dependents | github.com/conda-forge; dependents page | 404; "0 Repositories" (connections pass, map pass 18) |
| 2026-10-24 | tnqvm | LICENSE file; OSTI record | ORNL-QCI/tnqvm master; not searched on OSTI | LICENSE 404; GitHub API license null; kept as outside node (connections pass, map pass 18) |
| 2026-10-24 | zambeze | docs site reachable | https://docs.zambeze.org (linked from README and repo homepage) | no HTTP response at access time; docs read from repo `docs/source` instead (reading pass) |
| 2026-10-24 | exago / gridkit | "gridkit" in ExaGO CMake and Spack package; "exago" in GridKit CMake; Spack gridkit | GitHub raw files; spack-packages builtin | none; no direct dependency (connections pass, map pass 19) |
| 2026-10-24 | exago | PyPI / conda-forge package; GitHub dependents | pypi.org; github.com/conda-forge; dependents page | 404 / 404 / "0 Repositories" (connections pass, map pass 19) |
| 2026-10-24 | cabana | conda-forge feedstock; GitHub dependents; ORNL-relevant PyPI package | github.com/conda-forge; dependents page; pypi.org | 404; "0 Repositories"; PyPI name taken by unrelated project (connections pass, map pass 19) |
| 2026-10-24 | zambeze | ZambezeInterceptor class in current Flowcept | ORNL/flowcept src | not found (renamed MQTTBrokerInterceptor) (connections pass, map pass 19) |
| 2026-10-24 | zambeze | conda-forge feedstock | github.com/conda-forge | 404 (connections pass, map pass 19) |
| 2026-10-24 | matris | Spack / conda-forge / ORNL PyPI package; GitHub dependents | registries; dependents page | 404 / 404 / PyPI name is unrelated / "0 Repositories" (connections pass, map pass 19) |
| 2026-10-24 | exago | ReSolve reference in ExaGO top-level build files | ORNL/ExaGO CMakeLists.txt, cmake/ | no match (reading pass, batch 10) |
| 2026-10-24 | gridkit | ORNL GridKit on PyPI / conda-forge / Spack; GridKit software paper | registries; api.openalex.org | 404 / PyPI name is unrelated; no paper found (connections usage pass) |
| 2026-10-24 | exatn | PyPI / conda-forge / Spack; GitHub dependents count | registries; network/dependents | 404; no count shown (connections usage pass) |
| 2026-10-24 | adamantine | PyPI / conda-forge / Spack (refresh) | registries | 404 (connections usage pass) |
| 2026-10-24 | myna | conda-forge / Spack; pypistats; binding of PyPI `myna` 0.1 to repo | registries; pypistats | 404 / 404 / no metadata links it (connections usage pass) |
| 2026-10-24 | thermochimica | PyPI / conda-forge / Spack | registries | 404 (connections usage pass) |
| 2026-10-24 | gitr | PyPI / conda-forge / Spack; pypistats | registries | 404 (connections usage pass) |
| 2026-10-24 | mantid | ORNL-relevant PyPI package; conda-forge feedstock; Spack; GitHub dependents count | registries; network/dependents | PyPI name unrelated / 404 / 404 / no count shown (connections usage pass) |
| 2026-10-24 | oncat | conda-forge / Spack for pyoncat; ONCat software paper | registries; api.openalex.org | 404; none found (connections usage pass) |
| 2026-10-24 | exago / tnqvm | ExaGO in ReSolve-related build; XACC tpls for shared CppMicroServices | ExaGO CMakeLists.txt; eclipse/xacc contents API | no ReSolve in ExaGO CMake; XACC tpls listing returned nothing, tie not added (connections pass 20) |
| 2026-10-24 | live-data-server | OSTI records naming "live data server" (sponsor fields) | osti.gov API | 0 matching records (signals history pass) |
| 2026-10-24 | post-processing-agent | OSTI records naming "post processing agent" | osti.gov API | 0 matching records (signals history pass) |
| 2026-10-24 | data-workflow | OSTI software record for the neutrons data_workflow repo | osti.gov API | only other-lab namesakes found (signals history pass) |
| 2026-10-24 | stellarator-tools | a primary source naming ORNL (copyright, research org, repo owner) | repo LICENSE and README; PARVMEC, LIBSTELL, SIESTA LICENSE and README; GitHub org profile (no name or description); OSTI API q=V3FIT, "SIESTA stellarator", Stellarator-Tools, ORNL-Fusion | none: licenses say "Copyright (c) 2020 ORNL-Fusion" (a GitHub org name), org profile is blank, no OSTI record names the suite (reading pass, batch 10b) |
| 2026-10-24 | pyxodr3d | a primary source naming ORNL | repo README, LICENSE, NOTICE; OSTI API q=pyxodr3d | none: NOTICE assigns copyright to an individual, no ORNL wording, no OSTI hits; NOTICE also still has an unfilled placeholder for the original libopendrive copyright (reading pass, batch 10b) |
| 2026-10-24 | exaca | ExaCA naming 3DThesis or AdditiveFOAM | LLNL/ExaCA README and docs (fresh clone) | not found; only Finch named (connections pass 21) |
| 2026-10-24 | autobem | PyPI / conda-forge / Spack package; public repo | registries; catalog | 404; no repo (connections usage pass) |
| 2026-10-24 | data-workflow | PyPI / conda-forge / Spack; software paper | registries; api.openalex.org | 404; none found (connections usage pass) |
| 2026-10-24 | daymet | `daymet` on PyPI / conda-forge / Spack | registries | 404 (connections usage pass) |
| 2026-10-24 | e3sm-elm | `e3sm` on PyPI / conda-forge / Spack; GitHub dependents count | registries; network/dependents | 404; no count shown (connections usage pass) |
| 2026-10-24 | energyplus | official PyPI package; conda-forge feedstock; GitHub dependents count | registries; network/dependents | only unofficial PyPI packages; 404; no count shown (connections usage pass) |
| 2026-10-24 | fixs | PyPI / conda-forge / Spack | registries | 404 (connections usage pass) |
| 2026-10-24 | gauntlet | ORNL Gauntlet on PyPI / conda-forge / Spack | registries | PyPI name unrelated; 404 / 404 (connections usage pass) |
| 2026-10-24 | live-data-server | PyPI / conda-forge / Spack; paper | registries; api.openalex.org | 404; none found (connections usage pass) |
| 2026-10-24 | olcf-test-harness | PyPI / conda-forge / Spack; GitHub dependents count | registries; network/dependents | 404; no count shown (connections usage pass) |
| 2026-10-24 | post-processing-agent | PyPI / conda-forge / Spack; paper | registries; api.openalex.org | 404 (PyPI `postprocessing` unrelated); none found (connections usage pass) |
| 2026-10-24 | real-twin | conda-forge / Spack | registries | 404 (connections usage pass) |
| 2026-10-24 | landscan | PyPI / conda-forge / Spack; public code repo | registries; catalog | 404; no repo (connections usage pass) |
| 2026-10-24 | korc / gitr | shared contributor accounts | contributors API | none (connections pass 22) |
| 2026-10-24 | pyrs | code or file-format tie to AdditiveFOAM, 3DThesis or Finch | PyRS pyproject and brief | none found (connections pass 22) |
| 2026-10-24 | korc | KORC in builtin Spack | spack-packages builtin | not checked as builtin; repo ships its own spackpack/package.py (connections pass 22) |
| 2026-10-24 | scale | ORNL SCALE on PyPI / conda-forge; public repo | registries; ornl.gov/scale | PyPI name unrelated; 404; none (licensed) (connections usage pass) |
| 2026-10-24 | shift-exnihilo | PyPI `shift` / `exnihilo`; public repo | registries | PyPI `shift` unrelated; `exnihilo` 404; none (connections usage pass) |
| 2026-10-24 | vera | ORNL VERA on PyPI; public repo | registries; vera.ornl.gov | PyPI name unrelated; none (connections usage pass) |
| 2026-10-24 | situ | ORNL Situ on PyPI; repo; records after 2018 | registries; api.openalex.org | PyPI name unrelated; none; none found (connections usage pass) |
| 2026-10-24 | tesvis-modis | `tesvis` / `modistools` on PyPI; conda-forge | registries | 404 (connections usage pass) |
| 2026-10-24 | roof-savings-calculator | PyPI / conda-forge package | registries | 404 (connections usage pass) |
| 2026-10-24 | situ / fasguard | what FASGuard is | OpenAlex record title only | not determined (connections pass 23) |
| 2026-10-24 | post-processing-agent / live-data-server | plot upload call from the agent; client named in live_data_server README | fresh clone of neutrons/post_processing_agent; live_data_server README | none found (connections pass 24) |
| 2026-10-24 | pyrs | PyRS paper; ORNL PyRS on PyPI | api.openalex.org; pypi.org | none found; PyPI `pyrs` unrelated (connections pass 24) |
| 2026-10-24 | snapred | SNAPRed on PyPI | pypi.org | 404 (connections pass 24) |
| 2026-10-24 | snapred / pyrs | whether SNAPRed or PyRS run inside autoreduction | post_processing_agent processors (fresh clone); data-workflow settings.py queue names | not found; no SNAPRed or PyRS queue or processor named (connections pass 25) |
| 2026-10-24 | stc | public STC source repo | data-workflow glossary and docs links | none linked (connections pass 25) |
| 2026-10-24 | olcf-test-harness | public page stating another computing center runs the harness | OpenAlex full-text search "OLCF Test Harness" (11 works); repo README and docs | none found; 3 non-ORNL papers mention it as related work only (connections pass 26) |
| 2026-10-24 | olcf-test-harness | PyPI / conda-forge package; GitHub dependents | registries; network/dependents | 404 / 404 / "0 Repositories" (connections pass 26) |
| 2026-10-24 | olcf-test-harness / hecbench | either README naming the other | both READMEs (grep) | none (connections pass 26) |
| 2026-10-24 | 3dthesis / adamantine / myna | Spack builtin package | spack-packages builtin | 404 (connections pass 28) |
| 2026-10-24 | finch | journal paper for Finch | api.openalex.org | none found; only the Zenodo 0.1.0 record (connections pass 28) |
| 2026-10-24 | thermochimica | mention in AM repos (Finch, 3DThesis, AdditiveFOAM, Myna, ExaCA, adamantine) | fresh clones, grep | none (connections pass 28) |
| 2026-10-24 | exaca / stork | Stork named in ExaCA README or CMake; Stork README naming ExaCA | LLNL/ExaCA; ORNL/Stork README | none; consumer stays INFERRED (connections pass 28) |
| 2026-10-24 | resolve | ReSolve software paper | api.openalex.org search | none found (connections pass 29) |
| 2026-10-24 | exago / gridkit | resolve or gridkit in Spack exago recipe | spack-packages builtin exago | none (connections pass 29) |
| 2026-10-24 | hydrofleetintel | shared grid solver libraries (PETSc, Ipopt, HiOp, SUNDIALS) | hfi_env.yml, package.json | none (connections pass 29) |
| 2026-10-24 | real-twin | grid solver or grid repo named in its files | ORNL-Real-Sim/Real-Twin | none; marked UNRELATED to grid (connections pass 29) |
| 2026-10-24 | hiop | stated role of the ORNL/hiop copy | GitHub API ORNL/hiop | not stated (connections pass 29) |
| 2026-10-24 | olcf-user-docs | license file; CI or publish workflow | GitHub API license field; repo tree (.github/) | none (reading pass) |
| 2026-10-24 | gedi-tutorials | OSTI software record; Zenodo DOI | OSTI API "GEDI tutorials"; citation.md | none; DOI is a placeholder `zenodo.xxx` (reading pass) |
| 2026-10-24 | mind-the-gap | paper describing the algorithm; PyPI release | OSTI API "mind the gap building footprint" | only code-152916; PyPI not checked (reading pass) |
| 2026-10-24 | hydrofleetintel | tests, CI, releases, CONTRIBUTING | repo tree, GitHub releases | none (reading pass) |
| 2026-10-24 | akatosh, can-d, cincinnatus, heartbeat-malware, cpad, hyperion, wufi-ornl, urban-net-toolkit | public repo | GitHub repository search by name plus github.com/ORNL repo list (179 names) | none for any of the 8 (discovery pass) |
| 2026-10-24 | cincinnatus | public page or paper naming it | web search; OpenAlex; OSTI 1562290 links field | none; 2018 CCS memory-forensics poster not bound to the name (discovery pass) |
| 2026-10-24 | cpad | ornl.gov or docs page | web search; OSTI 1396084 links field | none beyond OSTI software and patent 1632617 (discovery pass) |
| 2026-10-24 | all 8 stubs | links in OSTI records | OSTI API links field | no outside docs or repo link found in the records checked (discovery pass) |
| 2026-10-24 | django-remote-submission | code or dependency link to data-workflow, post-processing-agent or live-data-server | repo files and SNS deep-dive map | none found (connections pass) |
| 2026-10-28 | olm | papers or outside users | OSTI API "ORIGEN Library Manager" | only code-122128 (reading pass) |
| 2026-10-28 | olm | macOS CI job | .github/workflows/test.yml | Ubuntu only (reading pass) |
| 2026-10-28 | nuclear scan | ORNL repos with reactor, nuclear or fuel in name or description | GitHub search org:ORNL, org:ORNL-CEES; ORNL org repo list | none beyond thermochimica, Profugus, DataTransferKit, MOOSE_Python_Binder (empty repo, LICENSE only) (discovery pass) |
| 2026-10-28 | nuclear scan | GitHub orgs ornl-nuclear, ORNL-NE, ornlneams, ORNL-RNSD | GitHub orgs API | not found (discovery pass) |
| 2026-10-28 | nuclear scan | public repo for a molten salt modeling capability in VERA | web search | none found (discovery pass) |
| 2026-10-28 | thermochimica | MSTDB test data file LiBeUPuThF_T1.dat | repo data/ folder | not in public repo (reading pass) |
| 2026-10-28 | thermochimica | data/C-O.dat used by example inputs | repo data/ folder | missing; CO.dat exists (reading pass) |
| 2026-10-28 | cyber repos | ORNL cyber code besides Cyberwheel | github.com/ORNL org list (179 repos) + GitHub search "Oak Ridge National Laboratory" cyber | none; ESP32-Traffic-Classifier is empty (discovery pass) |
| 2026-10-29 | reactor connections | ornl.gov/scale/how-order-scale (SCALE ordering page) | curl and WebFetch | redirects to ORNL home page; not re-read (connections pass) |
| 2026-10-29 | reactor connections | vera.ornl.gov/vera-license | curl | blocked by site firewall; used RSICC CCC-855 instead (connections pass) |
| 2026-10-29 | reactor connections | public source tying an ORNL code to OpenMC | GitHub READMEs of catalog nuclear codes, catalog briefs | none found (connections pass) |
| 2026-10-29 | reactor connections | NEAMS named as sponsor for Thermochimica, OLM, SCALE, VERA | OSTI records 3374533, code-122128, code-5745 | none found (connections pass) |
| 2026-10-29 | reactor connections | public source tying a cataloged code to MSRE models | discovery scan, repo READMEs | none found (connections pass) |
| 2026-10-29 | reactor connections | Spack, conda-forge, PyPI packages for thermochimica, gitr, korc, profugus; conda-forge and Spack for scale-olm | registries | 404 (connections pass) |
| 2026-10-29 | reactor connections | OpenAlex citing-author splits for OLM, TRANSFORM, Profugus, KORC | api.openalex.org | daily budget exhausted; not run (connections pass) |
| 2026-11-11 | dedfoam | "DEDFoam", "DEDFOAM" | OSTI records API | only DOE CODE code-186894; no paper or report about the code (discovery pass) |
| 2026-11-11 | dedfoam | dedfoam package | PyPI, conda-forge, Spack builtin | 404 (discovery pass) |
| 2026-11-11 | dedfoam | mention of DEDFoam | ORNL/AdditiveFOAM all branches, ORNL-MDF/Myna HEAD | none (discovery pass) |
| 2026-11-11 | dedfoam | files byte-identical to any AdditiveFOAM version | blob-hash comparison, DEDFoam HEAD vs 127 AdditiveFOAM commits | none (discovery pass) |
| 2026-11-11 | dedfoam | public CI; hosted docs site | repo tree, GitHub homepage field | none (discovery pass) |
| 2026-11-11 | chathpc | "ChatHPC", "ChatHPC-app", "ChatHPC Kokkos" | OSTI records API, product_type Software | no DOE CODE software record; papers and reports only (discovery pass). Corrected 2026-12-22: that API missed it. DOE CODE itself has record 160289 |
| 2026-11-11 | chathpc | chathpc-app, chathpc packages | PyPI, conda-forge, Spack builtin | 404 (discovery pass) |
| 2026-11-11 | chathpc | public data or code for non-Kokkos assistants (ChatADIOS2, ChatMAGMA, ChatIRIS, ChatTAU) | github.com/ORNL repos linked from ornl.github.io/ChatHPC | none public; docs link only code.ornl.gov, not followed (discovery pass) |
| 2026-11-11 | chathpc | 2024 NCCS "chatHPC" paper listed on the ChatHPC project page | ornl.github.io/ChatHPC publications | not listed (discovery pass) |
| 2026-11-11 | matey | matey package | PyPI (name taken by unrelated tool), conda-forge, Spack builtin | no MATEY package (discovery pass) |
| 2026-11-11 | matey | CI workflows; unit tests | repo tree (.github, tests/) | none; tests/ holds only .gitkeep (discovery pass) |
| 2026-11-11 | matey | mention of MATEY | ORNL/HydraGNN HEAD | none (discovery pass) |
| 2026-11-11 | matey | reference to other ORNL foundation models (e.g. ORBIT) | MATEY repo grep | none (discovery pass) |
| 2026-11-11 | matey | published pretrained weights | repo tree and README | none found; Zenodo not searched for weights (discovery pass) |
| 2026-11-11 | adios2 | "ADIOS2", "ADIOS", "Adaptable Input Output System" | OSTI records API (product_type=Software) | no ADIOS2 DOE CODE record; only code-3272 (Sandia ADIOS 1 VTK reader) (discovery pass) [superseded 2026-12-22: the DOE CODE search returns record 75331, https://www.osti.gov/doecode/biblio/75331; this API misses it] |
| 2026-11-11 | adios2 | csmd.ornl.gov/software/adios2 (linked from ADIOS2 docs) | curl | no response; used Wayback capture 20241024062808 instead (discovery pass) |
| 2026-11-11 | adios2 | PyPI download counts | pypistats.org/api/packages/adios2/recent | HTTP 429 three times; not retrieved (discovery pass) |
| 2026-11-11 | adios2 | "adios2" / "adios" in flowcept, xolotl, Cabana, GITR, KORC, adamantine, Finch, DataFed, zambeze, mantid, iris, TASMANIAN | GitHub code search (default branches) | 0 hits; only HydraGNN and E3SM matched (discovery pass) |
| 2026-11-11 | celeritas | "celeritas" | PyPI | name taken by an unrelated music-engine package (namesake) (discovery pass) |
| 2026-11-11 | celeritas | conda-forge package; Spack reverse dependencies | api.anaconda.org; spack-packages builtin grep | none (discovery pass) |
| 2026-11-11 | celeritas | "celeritas" in Profugus and HeCBench | GitHub code search | 0 hits; no public Profugus link (discovery pass) |
| 2026-11-11 | celeritas | "good first issue" label | GitHub labels API | no such label (discovery pass) |


## 2026-11-11: bounded historical-link check during library setup

The independent referee followed the previously documented Cyberwheel emulator README URL, `https://github.com/ORNL/cyberwheel/blob/main/emulator/README.md`, and received HTTP 404. This establishes only that the exact historical path was unavailable in this check. It does not establish that emulation code is absent. The public repository and v2.0 release page were available. No replacement paths on ORNL hosts were guessed or probed. The new Cyberwheel card relies on the release/repository and report instead; prior reconstruction remains historical.
| 2026-11-15 | ORNL SBOM / software supply-chain tool | `site:ornl.gov software bill of materials OR "supply chain" cybersecurity tool` | web search | No ornl.gov results; hits were LLNL EyeON, INL SBOM survey, DHS Protobom |
| 2026-11-15 | ORNL open-source cyber tool on GitHub (off-catalog) | `site:ornl.gov news cybersecurity "open source" tool released github ORNL researchers` | web search | Only licensed or already-cataloged tools surfaced; open-source mentions were NREL and Sandia |
| 2026-11-15 | ORNL ICS/PLC firmware binary-analysis tool | `"Oak Ridge National Laboratory" firmware binary analysis tool industrial control systems` | web search | Only AVUD (smart meters) surfaced; ICSREF is NYU, not ORNL |
| 2026-11-15 | ORNL post-quantum cryptography software | `"Oak Ridge" ORNL quantum key distribution grid OR "post-quantum" OR "quantum network" software tool news 2025` | web search | QKD testbed work only (atlas already covers); no PQC software |
| 2026-11-15 | ORNL software assurance / formal verification tool | `"Oak Ridge National Laboratory" software assurance static analysis tool formal verification news` | web search | Only AVUD and an SQA assessment report; Sandia-led formal-methods news |
| 2026-11-15 | ORNL HPC CI / research software engineering tooling | `site:ornl.gov research software engineering continuous integration HPC tool OLCF` | web search | OLCF DevOps CI/D (2014) and ECP CI roles only; OLCF Test Harness already in catalog |
| 2026-11-15 | Lantern release or docs | `ORNL CAISER Lantern tool AI security` | web search, CAISER page | Named only; no public release page |
| 2026-11-15 | CANShield code | arXiv 2205.01306 page; ORNL research highlight | arXiv, ornl.gov | No repository linked on either page [superseded 2026-12-22: footnote 1 of the paper PDF links https://github.com/shahriar0651/CANShield] |
| 2026-11-15 | Cybersecurity Research factsheet | https://www.ornl.gov/file/cybersecurity-research-factsheet/display (search result) | ornl.gov | HTTP 404 |
| 2026-11-15 | Systems Vulnerability factsheet | https://www.ornl.gov/file/systems-vulnerability/display (search result) | ornl.gov | HTTP 404 |
| 2026-11-15 | CRID division fact sheet (WestWorld) | ornl.gov/sites/default/files/2023-03/2022-G00224_NSSD CRID Fact Sheet PDF (search result) | ornl.gov | HTTP 404; WestWorld unverified |
| 2026-11-15 | SDS group highlights | https://ornl.gov/group/sds/highlights (search result) | ornl.gov | HTTP 404 |
| 2026-11-15 | CCSD projects listing | https://www.ornl.gov/directorate/ccsd/projects?page=1 (search result) | ornl.gov | HTTP 404 |
| 2026-11-15 | UnifyFS CSMD project page | https://csmd.ornl.gov/node/376 (search result) | ornl.gov | DNS lookup failed; not retried, no alternative host tried |
| 2026-11-15 | ORNL fact-sheet index | https://www.ornl.gov/content/fact-sheets (search result) | ornl.gov | Served news headlines, not a fact-sheet list |
| 2026-11-15 | Software Development Environment and Testing unit | https://www.ornl.gov/directorate/software-development-environment-and-testing (search result) | ornl.gov | Rendered the ORNL homepage; no unit content |
| 2026-11-15 | polyconv | `polyconv`; `polyglot files` | GitHub repository search | No ORNL or paper-linked repo. Dataset and code for OSTI 2573646 not found |
| 2026-11-15 | stripped-bof-llm | `"stack buffer overflow" ghidra llm` | GitHub repository search | No result; OSTI 17427531 abstract names no repository |
| 2026-11-15 | ot-llm-pentest | `"operational technology" pentest llm` | GitHub repository search | No result; OSTI 3367033 and 3827147 name no repository |
| 2026-11-15 | (topic) anomaly detection | `site_ownership_code=ORNL&all_fields=anomaly detection` | DOE CODE search API | 0 hits. The all_fields search appears strict on multi-word terms, so this isn't evidence of absence |
| 2026-11-15 | (topic) SCADA | `site_ownership_code=ORNL&all_fields=SCADA` | DOE CODE search API | 0 hits |
| 2026-11-15 | (topic) fuzzing | `site_ownership_code=ORNL&all_fields=fuzzing` | DOE CODE search API | 0 hits |
| 2026-11-15 | (topic) ORNL cs.CR papers | `all:"Oak Ridge" AND cat:cs.CR` | arXiv export API | Only 5 hits; arXiv doesn't index affiliation, so this surface underreports ORNL work |
| 2026-11-15 | gopcap | repo metadata for ornl-sava/gopcap (DOE CODE 10430) | GitHub API | Repo now redirects to a non-ORNL owner (bytzster/gopcap); rejected as a candidate |
| 2026-11-15 | openshmem-analyzer | landing_page http://www.openshmem.org/site/OSA (from DOE CODE 57248) | openshmem.org via WebFetch | Connection refused (ECONNREFUSED on 443); not retried, no alternative path tried |
| 2026-11-15 | sollve-vv | repository_link https://bitbucket.org/crpl_cisc/sollve_vv (from DOE CODE 45626) | bitbucket.org | HTTP 404; the repository has moved or been removed |
| 2026-11-15 | pcircle | repository_link https://github.com/olcf/pcircle (from DOE CODE 10422) | GitHub API | 301 to repository 29977592, now fwang2/pcircle (personal account); no longer under olcf |
| 2026-11-15 | swtools | download or repository link on https://www.olcf.ornl.gov/center-projects/swtools (DOE CODE 57062 landing_page) | olcf.ornl.gov | Page refers to a "Download and Installation page" but the fetched content shows no link; no path guessed |
| 2026-11-15 | cert-validation-libs | README contents at https://gitlab.osti.gov/osti-public/certification-validation-libraries | gitlab.osti.gov via WebFetch | Page loaded publicly, but the README body didn't render (page still loading); not fetched by other paths |
| 2026-11-15 | (DOE CODE gap) restricted records | `official_use_only` non-empty or `is_limited=true` across all 563 `site_ownership_code=ORNL` records | DOE CODE search API | 0 records flagged; nothing skipped for access limits |
| 2026-11-15 | (DOE CODE gap) new cyber tools | keyword scan (cyber, security, intrusion, malware, attack, vulnerab, packet, forensic, firmware, privacy, pcap and others) over the 111 gap records | DOE CODE search API results, local diff | No new cyber candidates; all 13 hits were round-1 leads or rejections, or false positives |
| 2026-11-15 | ORNL cyber records on Zenodo | `q="Oak Ridge National Laboratory" AND (cybersecurity OR intrusion OR malware OR "cyber attack" OR spoofing)`, size 25 | Zenodo REST API | 5 hits; only ROAD is ORNL cyber (the rest are ORNL vapor-intrusion EPA tables and one non-ORNL OT record). `creators.affiliation:` field syntax returned 0, and size=40 errored; use `metadata.creators.affiliations.name` and size up to 25 |
| 2026-11-15 | ORNL cyber software on Zenodo | `q=metadata.creators.affiliations.name:"Oak Ridge National Laboratory" AND resource_type.type:software AND (security OR anomaly OR network)` | Zenodo REST API | 13 hits; only PRESTO (already in catalog) is security-related |
| 2026-11-15 | ORNL cyber datasets on Kaggle | `kaggle dataset ORNL "Oak Ridge" cyber OR intrusion OR malware OR grid attack` | web search | No Kaggle listing by ORNL; only the UAH-hosted MSU/ORNL sets and non-ORNL Kaggle mirrors |
| 2026-11-15 | ORNL cyber datasets on IEEE DataPort | `IEEE DataPort dataset "Oak Ridge National Laboratory" cyber attack` | web search, then fetch of DataPort 10.21227/2rma-ns54 | Only a third-party subscription repackage of the MSU/ORNL power-system data; no ORNL-owned DataPort record |
| 2026-11-15 | ORNL cyber data on figshare / Mendeley Data | `figshare OR "Mendeley Data" ORNL cybersecurity dataset "Oak Ridge National Laboratory" malware OR network traffic OR CAN` | web search | No figshare or Mendeley record; led to the Sandia RAIICE catalog (OAKBAT) |
| 2026-11-15 | ORNL papers with security artifact badges | `"Oak Ridge National Laboratory" artifact evaluation ACSAC OR NDSS OR USENIX Security artifact available badge` | web search | Only generic AE pages; affiliation is not indexed on secartifacts.github.io, so this surface needs per-paper title checks |
| 2026-11-15 | ORNL cyber datasets on OLCF DOI service | `doi.ccs.ornl.gov dataset cybersecurity OR intrusion OR "power grid" attack OR malware` | web search | No doi.ccs.ornl.gov hits; OAKBAT and the driver dataset were found by other routes. The service was not browsed (no path guessing) |
| 2026-11-15 | DARPA program with ORNL cyber performer | `DARPA program performer "Oak Ridge National Laboratory" cyber OR software security OR binary analysis award` | web search | None; results were GrammaTech, Georgia Tech, Vencore, ReversingLabs |
| 2026-11-15 | CISA tool built with ORNL | `CISA "Oak Ridge National Laboratory" developed tool OR dataset cybersecurity partnership ORNL` | web search | None; CISA Thorium is Sandia/LLNL |
| 2026-11-15 | DOT/NHTSA/Joint Office ORNL vehicle or charging cyber tool | `"Oak Ridge National Laboratory" vehicle cybersecurity tool NHTSA OR "Joint Office" OR DOT electric vehicle charging cybersecurity software` | web search | None; only the existing VAAF lead; EV-charging tools were INL and NREL |
| 2026-11-15 | SBIR/STTR naming an ORNL-licensed cyber tool | `SBIR award "Oak Ridge National Laboratory" cybersecurity license ORNL technology phase I tool` | web search, inknowvation.com | Only the Gray Analytics MDA STTR (out of scope); no SBIR tied to an ORNL-licensed cyber tool |
| 2026-11-15 | ORNL CEDS peer-review projects 2022-2024 | `energy.gov ceser "Oak Ridge National Laboratory" CEDS peer review 2022 OR 2023 OR 2024 presentation` | web search | Only the 2014 and 2020 reviews surfaced |
| 2026-11-15 | ORNL CEDS 2014 tools | https://www.energy.gov/sites/default/files/2017/02/f34/ORNL_CEDS_Peer_Review_2014.pdf | energy.gov PDF (read locally) | Core and Frontier, CURENT, RTDS-based testing framework, GridSQuaRe (QKD vs NISTIR-7628): plans and testbeds, no tool artifacts; not recorded |
| 2026-11-15 | CyManII ORNL tool | `CyManII "Oak Ridge National Laboratory" cybersecurity manufacturing tool ORNL` | web search | ORNL named only as a partner lab (MDF, secure communications); no named ORNL tool |
| 2026-11-15 | Innovation Crossroads startup built on ORNL cyber IP | `Innovation Crossroads ORNL cohort cybersecurity startup`; `Sentinel Devices industrial cybersecurity Innovation Crossroads Oak Ridge` | web search, UTRF page | Only Sentinel Devices, whose IP is UT's (rejected) |
| 2026-11-15 | USB-ARM (R&K Cyber Solutions licence) | https://www.ornl.gov/division/news/rk-cyber-solutions-licenses-ornl-usb-arm-technology (search result) | ornl.gov | HTTP 404; USB-ARM unverified |
| 2026-11-15 | ORNL security-defense technology listing page 8 | https://ornl.gov/technology-transfer/security-defense?page=8 (search result) | ornl.gov | HTTP 404; the current listing is reached via ornl.gov/technology-transfer/ then Security and Defense |
| 2026-11-15 | Glass Onion firmware-emulation tool | `"Glass Onion" ORNL firmware emulation Oak Ridge`; https://www.ornl.gov/group/cps (search result) | web search, ornl.gov | Named only in the systems-vulnerability factsheet snippet (that PDF is 404 per round 1). ornl.gov/group/cps is 404, and OSTI 2480163 is an unrelated Sandia report. Snippet-only, not recorded |
| 2026-11-15 | Full ORNL Security and Defense technology portfolio | https://www.ornl.gov/technologies/?q_filter%5Bmarket_category%5D%5B0%5D=240 (linked "View All") | ornl.gov | 153 results over about 16 pages; only page 1 was read within the fetch budget. Pagination links are shown on the page, so paging is allowed in a later bounded pass |
| 2026-11-21 | systemd-snapshot | LICENSE file in default-branch tree (`gh api repos/ORNL/Systemd_Snapshot/git/trees/1772980a...?recursive=1`) | GitHub API | No LICENSE file; GitHub license null. DOE CODE 126373 states GPL-3.0. Conflict unresolved |
| 2026-11-21 | route-sanitizer | source code in https://github.com/jmcarter9t/route-sanitizer | GitHub API (`repos/...`, README) | Repo is 5 KB, with no detected language and only a README; the algorithm code isn't public there. No other location searched |
| 2026-11-21 | velocity | image selection and ordering logic on https://olcf.github.io/velocity/reference/build.html | WebFetch | The page states selection and ordering happen before Setup but doesn't describe them |
| 2026-11-21 | pkpass | license terms (GitHub NOASSERTION, DOE CODE "Other") | GitHub API repo metadata | LICENSE text not fetched, to stay near the bound; terms UNKNOWN |
| 2026-11-21 | (5 records) research org in DOE CODE snapshot | `research_organizations` for 126373, 183272, 156362, 149859, 70226 | local snapshot doecode-2026-11-11.json | Empty, `affiliation: unverified_search_hit`. Attribution rests on repo-side evidence instead |
| 2026-11-21 | presto | UT-Battelle copyright line | `gh api repos/ORNL/PRESTO/contents/LICENSE` | LICENSE copyright names an individual author, not UT-Battelle; ORNL attribution rests on the main ORNL org and the `ornl_presto` package |
| 2026-11-22 | fresco, bardi, pathrephan | Project names and pathology report NLP | Atlas SQLite library, catalog and leads before the health AI pilot | Search returned planning references for FrESCO and PathRepHAN. No catalog or lead row matched any of the three names. |
| 2026-11-22 | bardi | BARDI and ORNL division attribution | DOE CODE, ORNL and NCI public pages, GitHub | DOE CODE confirms ORNL and NCI confirms the MOSSAIC tie. The reviewed sources do not name BARDI's ORNL division. |
| 2026-11-22 | pathrephan | Source files from the original PathRepHAN project link | ORNL GitLab link cited by the original JAMIA paper | The public page showed project metadata and no source listing in the fetched view. The CBIIT companion repository supplied inspectable code for the PubMed demonstration. |
| 2026-12-20 | semantic-stealth, compounded-size-reduction-robustness, rogue-ai-monitoring, streamtoxwatch, federated-tinyml-ids | Names in this repository and cyber-learning-atlas | ripgrep over catalog, leads, atlas guide, cards and cyber-learning-atlas | No matches before this round. |
| 2026-12-20 | semantic-stealth, compounded-size-reduction-robustness | Public code | ORNL publication pages and OSTI records | No code or repository link shown. GitHub itself was not searched. |
| 2026-12-20 | federated-tinyml-ids | CAISER named as the home of the work | OSTI 3002487, ORNL journal listing, ORNL CAISER page | Neither paper record names CAISER; the CAISER page names no paper. |
| 2026-12-22 | hips-clip-attack, adversarial-3d-patches, mia-distribution-shift, llm-adversarial-engines, adversarial-binaries-survey, llm-fingerprinting, living-off-the-llm, compound-data-poisoning | Public code | GitHub repository search by keywords; the papers' own text | No matching repository and no code link in the papers. |
| 2026-12-22 | adversarial-ai-reality-chapter | Free full text | ORNL publication page, Crossref | Only the abstract was read. |
| 2026-12-22 | llm-fingerprinting, living-off-the-llm | CAISER named | Full text of both papers | Neither names CAISER. |
