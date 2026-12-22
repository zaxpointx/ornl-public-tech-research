# T1. How much of the lab does Atlas cover today?

Research ticket T1 of [the atlas expansion map](../atlas-expansion-map.md). Written 2026-11-21 by a research agent. Findings only; no other file was changed.

## Answer in brief

Measured against the organization ornl.gov shows on 2026-11-21 (8 directorates, about 25 named divisions, 9 user facilities listed on the user-facilities page plus several more facilities listed on directorate pages, and 10 major projects), Atlas covers the computing, neutron, cyber, grid, additive manufacturing, fission and buildings areas well. It has nothing, or almost nothing, on the biology half of BESSD, the Physical Sciences Directorate (Physics, Chemical Sciences, Materials Science and Technology, and CNMS as a facility), the Isotope Science and Enrichment Directorate, the nuclear-risk and defense-manufacturing missions of NSSD, the health-sciences section of CSED, and most of the facilities that aren't SNS, HFIR, OLCF or MDF. Coverage also follows GitHub orgs rather than divisions: 42 of 76 catalog rows have a bare `[UNKNOWN]` org unit, and 5 more say `[UNKNOWN]` with a hint [KNOWN: counted from `discovery/catalog.csv`, 2026-11-21]. So even the "good" areas are mostly placed by domain, not by a named division [INFERRED].

## Method and limits

- The org list comes from 24 ornl.gov fetches, all reached from the homepage navigation or links shown on fetched pages, plus two web searches. No paths were guessed. One division page (Nuclear Energy and Fuel Cycle Division, reached from a search result) redirected to an ORNL sign-in page; the redirect was **not followed** and that page is unread [KNOWN: 302 to `wp-login.php`, 2026-11-21].
- ornl.gov does not publish one org chart. Directorate pages are inconsistent: some list divisions (CCSD, ESTD, BESSD, PSD, NScD), some list only missions, programs or focus areas (NSSD, FFESD, ISED). Where a page names no divisions, the table says so, and division names from search snippets are tagged [INFERRED] (RULES 8: a snippet is not final evidence).
- Local coverage was mapped by reading `discovery/catalog.csv` (76 rows), `discovery/leads.csv` (68 rows), `LAB-TREE.md`, `atlas/registry/*.json` (19 projects, 4 facilities, 6 roles, 13 software, 76 sources), and `deep-dives/`, using keyword passes checked by hand, after `python3 scripts/research_library.py build`. Keyword hits in the two 2026-11-11 snapshots (`discovery/snapshots/doecode-2026-11-11.json`, 544 records; `software-2026-11-11.json`, 1,177 rows for 741 different repos) are regex upper bounds, not triaged counts [INFERRED: regex counts include false positives]. Repo counts per GitHub org below count each repo once (corrected 2026-12-22; eight of them had counted repeat rows).
- Coverage levels: **good** means at least one brief or deep dive plus several items placed in the unit; **thin** means one to a few items, or items only in the registry or leads, or placement inferred only; **none** means nothing local names or plausibly sits in the unit.

## ORNL's public organization (as ornl.gov presents it)

All accessed 2026-11-21.

- Directorates [KNOWN: https://www.ornl.gov/directorates/]: BESSD, ESTD, FFESD, ISED, PSD, NSSD, NScD, CCSD.
- User facilities [KNOWN: https://www.ornl.gov/user-facilities/]: scientific: CNMS, HFIR, OLCF, SNS; applied energy: BTRIC, CFTF, MDF, NTRC, GRID-C.
- Major projects [KNOWN: https://www.ornl.gov/major-projects/]: U.S. ITER, Second Target Station, Proton Power Upgrade, Discovery (supercomputer), Stable Isotope Production and Research Center, American Science Cloud, MPEX, LEGEND-1000, Radioisotope Processing Facility, Domestic Uranium Enrichment Centrifuge Experiment.
- Homepage research areas [KNOWN: https://www.ornl.gov/]: biotechnology, materials, neutrons, manufacturing, AI (the menu says "Super Intelligence"), autonomous science, quantum, isotopes, fission, fusion, buildings, grid, regional resilience, transportation, plus four strategy areas.

## Coverage table

| Directorate | Org unit | Source URL (accessed 2026-11-21) | Local items covering it (ids) | Coverage | Best public surfaces to fill it |
|---|---|---|---|---|---|
| CCSD | National Center for Computational Sciences (sections: Advanced Technologies, HPC Operations, HPC Systems, Science Engagement) and OLCF | https://www.ornl.gov/national-center-for-computational-sciences/ ; https://www.olcf.ornl.gov/ | catalog: olcf-test-harness, olcf-user-docs, datafed, celeritas, adios2; leads: swtools, pcircle, spectral-burst-buffer, checkmk-ornl; registry: facility-olcf-frontier, project-software-deployment, role-wes-nccs; deep dive: olcf-test-harness | good | `olcf` GitHub org (133 repos in snapshot) and `ORNL-TechInt` (20, untriaged); DOE CODE ORNL records; NCCS publications page |
| CCSD | Computer Science and Mathematics Division (sections: Advanced Computing Systems Research, Data and AI Systems, Mathematics in Computation) | https://www.ornl.gov/computer-science-and-mathematics-division/ | catalog names CSMD only for datafed, adios2 [KNOWN]; likely CSMD but org_unit UNKNOWN: iris, matris, tasmanian, resolve, hecbench, chathpc, flowcept, zambeze [INFERRED]; registry INTERSECT projects; lab: flowcept-failure-study | good by content, thin by attribution | CSMD projects and publications pages (https://www.ornl.gov/csmd-projects/), OSTI research-org records to bind tools to sections |
| CCSD | Computational Sciences and Engineering Division: Advanced Computing in Health Sciences section | https://www.ornl.gov/computational-sciences-and-engineering-division/ ; https://www.ornl.gov/advanced-computing-in-health-sciences-section/ (section page not fetched) | none. DOE CODE snapshot holds about 10 health hits, e.g. FrESCO, PathRepHAN, multi-task CNN for pathology reports [KNOWN names; ORNL tie per the snapshot's research-organization field] | none | DOE CODE snapshot (already local), CSED projects page (https://www.ornl.gov/csed-projects/), OSTI |
| CCSD | CSED: Quantum Information Science section | same CSED page | catalog: xacc, tnqvm, exatn, qiree (ORNL-QCI org; division tie UNKNOWN) | thin (placement inferred only) | CSED projects page; ORNL-QCI org (57 repos in snapshot) |
| CCSD | CSED: Advanced Computing Methods for Engineered Systems / Physical Sciences sections | same CSED page | none named; some catalog rows (autobem, cabana, matey) could sit here [INFERRED, unverified] | none | CSED projects and publications pages; OSTI |
| CCSD | Quantum Science Center (DOE NQISRC) | https://www.ornl.gov/ccsd/ (links https://www.qscience.org) | none name QSC; registry project-quantum-networking, project-itaqpro are adjacent | none | qscience.org; OSTI with QSC as sponsor or org |
| CCSD / lab | Genesis Mission, American Science Cloud, Discovery | https://www.ornl.gov/the-genesis-mission/ ; https://amsc.energy.gov/ ; https://www.olcf.ornl.gov/olcf-resources/compute-systems/discovery/ | registry src-ornl-american-science-cloud; nothing on Discovery | thin | ornl.gov Genesis page; amsc.energy.gov; OLCF Discovery page |
| NSSD | Cyber Resilience and Intelligence Division (sections Adversary Intelligence Systems, Resilient Complex Systems) and the Securing Critical Assets mission | https://www.ornl.gov/securing-critical-assets/ ; fact sheet https://www.ornl.gov/wp-content/uploads/2026/05/NSSD-CRID-Fact-Sheet.pdf | catalog: cyberwheel, akatosh, can-d, heartbeat-malware, hyperion, situ, cpad, cincinnatus, tasqc, can-time-ids-benchmark, can-signal-clustering-masquerade; about 45 open leads (e.g. road-can-dataset, photon, lantern, cyber-grid-guard, stucco, d2u-user-emulator, sansr); deep dives: cyberwheel, can-time-ids, can-signal-clustering | good | Already well mined: remaining Security and Defense tech-transfer listings, DOE CODE gap records, `ornl-sava` org (11 repos) |
| NSSD | CAISER (Center for AI Security Research) | https://www.ornl.gov/center-for-artificial-intelligence-security-research/ (named on NSSD pages; not fetched this ticket) | leads: photon, lantern; registry: project-ai-security, src-caiser | thin | CAISER page (already a scout surface); OSTI |
| NSSD | Delivering Global Insights mission (geospatial; division appears as "GSED" on a fact-sheet link; expansion UNKNOWN; search snippets give "Geospatial Science and Human Security Division" [INFERRED]) | https://www.ornl.gov/delivering-global-insights/ | catalog: landscan, urban-net-toolkit, vivaldi, mind-the-gap, gauntlet (division placement UNKNOWN) | thin | `gshs-ornl` GitHub org (10 repos in snapshot, untriaged); the six NSSD capability fact sheets linked on that page (HPC and edge computing, imagery science, geospatial AI, critical infrastructure modeling, population dynamics, autonomous systems); https://www.ornl.gov/landscan-2/ |
| NSSD | Reducing Nuclear Risk mission (uranium science, nonproliferation; division name UNKNOWN) | https://www.ornl.gov/reducing-nuclear-risk/ | none | none | OSTI records with ORNL research org on safeguards and nuclear forensics (public methods only; RULES 16 applies strongly: study published tools, never facility or system details); DOE CODE (about 9 regex hits) |
| NSSD | Innovating Defense Manufacturing mission | https://www.ornl.gov/innovating-defense-manufacturing/ (linked on NSSD pages; not fetched) | none | none | that page; likely low yield for public code [INFERRED] |
| ESTD | Buildings and Transportation Science Division; BTRIC; NTRC | https://www.ornl.gov/estd/ ; https://www.ornl.gov/btric/ ; https://www.ornl.gov/ntrc/ | catalog: energyplus, autobem, stor4build, wufi-ornl, roof-savings-calculator, real-twin, fixs; CAN leads cite NTRC data (canshield) | good for buildings, thin for transportation | `ORNL-BTRIC` org (12 repos, untriaged); DOE CODE (about 69 vehicle/transport hits, the largest untriaged pool); NTRC page |
| ESTD | Electrification and Energy Infrastructures Division; GRID-C | https://www.ornl.gov/electrification-and-energy-infrastructures/ ; https://www.ornl.gov/gridc/ | catalog: gridkit, exago, resolve, hydragnn, urban-net-toolkit; registry: project-agile-grid-lab, project-wildfire-grid; many grid-cyber leads (ai-phyx, si-grid, cyber-grid-guard, grid-color-steganography, seqcess); deep dive: grid-tools | good | GRID-C page for named testbeds; CESER and OE program pages |
| ESTD | Manufacturing Science Division; MDF | https://www.ornl.gov/manufacturing-science/ ; https://www.ornl.gov/mdf/ | catalog: myna, 3dthesis, finch, additivefoam, adamantine, dedfoam; registry: role-data-science-advanced-manufacturing; deep dive: additive-manufacturing | good | `ORNL-MDF` org (13 repos) |
| ESTD | Carbon Fiber Technology Facility | https://www.ornl.gov/cftf/ | none | none | CFTF page; OSTI; probably little public code (0 snapshot hits) [INFERRED] |
| ESTD | Battery Manufacturing Facility | https://www.ornl.gov/bmf/ | none (lead oakbat is a GNSS test battery, not batteries) | none | BMF page; DOE CODE (about 5 hits, e.g. MATBOX, SolidPAC) |
| ESTD | Technical Testing and Analysis Center | https://www.ornl.gov/ttac/ | none | none | TTAC page only; may be mostly sponsor-facing [INFERRED] |
| ESTD | AI in energy, Next-Generation Data Centers | https://www.ornl.gov/ai-in-energy-science/ ; https://www.ornl.gov/nextgendatacenters/ | none | none | those two pages (data-center work is in the infra lane) |
| BESSD | Biosciences Division; Center for Bioenergy Innovation; Advanced Plant Phenotyping Laboratory; Alternative Feedstocks | https://www.ornl.gov/biological-and-environmental-systems-sciences-directorate/ ; https://cbi.ornl.gov/ | registry: project-polymer-enzymes, role-microbial-synthetic-biologist | none in catalog, thin in registry | DOE CODE snapshot (about 40 genomics or bio hits, e.g. GTNet, CoMet, diBELLA 2D, leaf segmentation); cbi.ornl.gov; OSTI |
| BESSD | Center for Molecular Biophysics; Center for Structural Molecular Biology | https://www.ornl.gov/center-for-molecular-biophysics/ ; https://www.ornl.gov/center-for-structural-molecular-biology/ | none | none | those center pages; DOE CODE (about 9 hits); CSMB ties to SNS and HFIR instruments |
| BESSD | Environmental Sciences Division; ORNL DAAC; Aquatic Ecology Laboratory | https://www.ornl.gov/environmental-sciences-division/ | catalog: daymet, tesvis-modis, gedi-tutorials, e3sm-elm | good for DAAC data services, thin for the rest | `ornldaac` org (42 repos) and `ornlcda` (17, owner UNKNOWN) in snapshot; ARM data (named in ornl.gov news); DOE CODE ecology hits |
| BESSD | Water Power program | https://www.ornl.gov/waterpower/ | catalog: hydrofleetintel | thin | waterpower page; DOE CODE (about 41 hydro or water hits) |
| BESSD | Center for Radiation Protection Knowledge | https://www.ornl.gov/center-for-radiation-protection-knowledge/ | none | none | center page; OSTI (dose-coefficient tools) |
| FFESD | Fission focus area and programs SCALE, VERA, NCSP, GAIN, DNCSH (division pages unread; search snippets name a Nuclear Energy and Fuel Cycle Division [INFERRED]) | https://www.ornl.gov/fusion-and-fission-energy-and-science-directorate/ | catalog: scale, olm, vera, shift-exnihilo, profugus, transform-library, molten-salt-database, thermochimica; lead or-sage; deep dive: nuclear-reactor-software | good | already covered; DNCSH page for the remaining program |
| FFESD | Fusion focus area (search snippets name a Fusion Energy Division [INFERRED]); MPEX; U.S. ITER; INFUSE | https://www.ornl.gov/fusion/ ; https://mpex.ornl.gov/ ; https://usiter.ornl.gov/ | catalog: xolotl, gitr, korc, far3d (all pool tier) | thin (codes only; nothing on MPEX, ITER or programs) | `ORNL-Fusion` org (92 repos in snapshot, mostly untriaged); DOE CODE (about 47 hits) |
| ISED | Radioisotope science, stable isotope science (SIPRC), isotope facilities, Radiochemical Engineering Development Center | https://www.ornl.gov/isotope-science-and-enrichment-directorate/ | registry: project-nuclear-batteries, src-isotopes-overview | thin (registry only) | ISED pages; OSTI; DOE CODE (1 hit, pyDecay). Public code likely sparse [INFERRED] |
| PSD | Physics Division (incl. LEGEND-1000) | https://www.ornl.gov/physics-division/ ; https://www.ornl.gov/project/legend-1000 | none | none | Physics Division page; OSTI (nuclear data, neutrino); DOE CODE (about 4 hits, e.g. Emu) |
| PSD | Chemical Sciences Division; Autonomous Chemistry Laboratory | https://www.ornl.gov/chemical-sciences-division/ ; https://www.ornl.gov/capabilities/autonomous-chemistry-laboratory/ | registry: project-autonomous-chemistry, facility-autonomous-chemistry-lab, project-autonomous-science | thin (registry only, no catalog or brief) | DOE CODE (about 29 chemistry hits); OSTI |
| PSD | Center for Nanophase Materials Sciences (user facility) | https://www.ornl.gov/center-for-nanophase-materials-sciences/ | registry: project-automated-microscopy, role-quantum-optics-bioimaging | thin | pycroscopy (in DOE CODE snapshot); DOE CODE (about 14 microscopy or nano hits) |
| PSD | Materials Science and Technology Division; LAMDA; Translational Research Capability; Ultra-Trace Forensic Science Center | https://www.ornl.gov/materials-science-and-technology-division/ | none (catalog "materials" rows are additive manufacturing under MDF) | none | division page; DOE CODE (about 20 materials hits) |
| NScD | Neutron Scattering Division; SNS; HFIR | https://www.ornl.gov/nscd-neutron-sciences-divisions/ ; https://neutrons-user-facilities.ornl.gov/ | catalog: mantid, snapred, pyrs, oncat, post-processing-agent, live-data-server, data-workflow, django-remote-submission; registry: project-neutron-imaging, facility-hfir-venus; deep dive: sns-neutron-pipeline | good | `neutrons` org (78 repos) and `mcvine` (32) remain largely untriaged |
| NScD | Research Accelerator Division; Neutron Technologies Division; Research Reactors Division; Second Target Station; Proton Power Upgrade | same divisions page | lead etherip (EPICS driver, "Part of ORNL-EPICS") only | thin to none | DOE CODE (about 27 accelerator or EPICS hits); STS and PPU pages |
| Lab-wide | Autonomous science / INTERSECT | https://www.ornl.gov/autonomous-science/ | registry: 5 INTERSECT and autonomous projects plus SDK sources; flowcept, zambeze | good (registry) | already covered |

## Biggest gaps, ranked by size and in-lane value

1. **PSD has nothing in the catalog.** Physics, Chemical Sciences, MSTD and CNMS together have no catalog row, brief or lead; only three registry entries touch it. The DOE CODE snapshot already holds about 60 regex hits for chemistry, microscopy and materials [INFERRED upper bound].
2. **BESSD biology and the health-sciences section.** Biosciences, CBI, CMB and CSMB, plus CSED's health section, have no catalog rows, while the local DOE CODE snapshot holds about 50 bio and health hits. Health AI (pathology-report NLP) is the in-lane slice: AI and software engineering.
3. **NSSD outside cyber.** The nuclear-risk and defense-manufacturing missions have nothing, and geospatial is thin even though a `gshs-ornl` org with 10 repos sits untriaged in the snapshot. The geospatial and autonomous-systems fact sheets are the best entry points for in-lane work (AI, edge computing).
4. **ISED and the newer facilities.** Isotopes, CFTF, BMF, TTAC, GRID-C, STS, PPU, MPEX, U.S. ITER and Discovery are absent or registry-only. Most are probably low-code [INFERRED]; a breadth entry may just be a sourced lead row.
5. **Attribution, not content, is the weakness inside "good" areas.** 47 of 76 catalog rows have org unit UNKNOWN (5 of them with a hint), and CSED is never named. The division and section projects pages (CSMD, CSED, NCCS) are the cheapest way to bind existing rows to divisions for a directorate-structured tree (ticket T5).

## Uncertainties

- [UNKNOWN] The full current division list for NSSD, FFESD and ISED. Their landing pages show missions or programs, not divisions. The CRID name is KNOWN from its fact sheet; GSED's expansion, a nonproliferation division name, the Fusion Energy Division and the Nuclear Energy and Fuel Cycle Division come only from search snippets or a sign-in-gated page and stay INFERRED. A later round could read the remainder of the long directorate pages (each fetch covered only the first 100,000 of about 235,000 characters) or the linked fact sheets.
- [UNKNOWN] Whether section-level pages (for example CSED's health section, CSMD's Data and AI Systems) list projects. They were not fetched, to stay within budget.
- [INFERRED] Snapshot keyword counts are regex upper bounds and include false positives; T2 owns real backlog sizing.
- [INFERRED] Placing UNKNOWN-org catalog rows (for example iris and tasmanian in CSMD, xacc in CSED's QIS section) is reasoning from domain and GitHub org, not from a source.
- Not done: no ornl.gov path was guessed, the sign-in redirect was not followed, and no staff pages were read.

## Sources (all accessed 2026-11-21)

- https://www.ornl.gov/ (navigation: directorates, user facilities, major projects, research areas)
- https://www.ornl.gov/directorates/
- https://www.ornl.gov/user-facilities/
- https://www.ornl.gov/major-projects/
- https://www.ornl.gov/ccsd/
- https://www.ornl.gov/computer-science-and-mathematics-division/
- https://www.ornl.gov/computational-sciences-and-engineering-division/
- https://www.ornl.gov/national-center-for-computational-sciences/
- https://www.ornl.gov/national-security-sciences-directorate/
- https://www.ornl.gov/national-security/
- https://www.ornl.gov/securing-critical-assets/
- https://www.ornl.gov/delivering-global-insights/
- https://www.ornl.gov/reducing-nuclear-risk/
- https://www.ornl.gov/wp-content/uploads/2026/05/NSSD-CRID-Fact-Sheet.pdf (CRID name and its two research sections)
- https://www.ornl.gov/estd/
- https://www.ornl.gov/biological-and-environmental-systems-sciences-directorate/
- https://www.ornl.gov/fusion-and-fission-energy-and-science-directorate/
- https://www.ornl.gov/fusion/
- https://www.ornl.gov/isotope-science-and-enrichment-directorate/
- https://www.ornl.gov/physical-sciences-directorate/
- https://www.ornl.gov/neutron-sciences-directorate/
- https://www.ornl.gov/nscd-neutron-sciences-divisions/
- https://ornl.gov/organization (from a search result; turned out to be a publication page, not an org chart)
- https://www.ornl.gov/nuclear-energy-and-fuel-cycle-division/ (from a search result; redirected to sign-in, not followed)
- Web searches (snippets only, not final evidence): NSSD division names; FFESD division names.
- Local: `discovery/catalog.csv`, `discovery/leads.csv`, `LAB-TREE.md`, `atlas/registry/*.json`, `deep-dives/`, `discovery/snapshots/doecode-2026-11-11.json`, `discovery/snapshots/software-2026-11-11.json`, `discovery/scouting/*.md`.
