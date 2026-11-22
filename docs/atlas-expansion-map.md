# Atlas expansion map

A wayfinder map, charted 2026-11-21. It plans how Atlas grows; it does not replace the [canonical handoff](portfolio-expansion-2026-11-10/verification.md), which links here. Tickets are the sections under "Tickets". A ticket is open until it has a Resolution line, and claimed when it names an owner session.

## Destination

A settled, repeatable research loop, run with the existing `/ornl-research` workflow and tools, that produces two things over time: a broad, sourced view of the whole lab (every directorate and research area represented by its public projects, wherever on the web they live), and extremely deep studies of the most unusual projects and the ones most useful for cybersecurity and software engineering. The map is done when the next several rounds can simply be run, with nothing left to decide.

Status, 2026-11-21: all tickets resolved; the way is clear. Work continues as rounds in the T6 queue.

## Notes

- Owner decisions, 2026-11-21: breadth across the whole lab plus selective extreme depth; reuse the existing workflow, agents and research library, adding tools only where judgment says it is clearly better; the plan lives in this repo file, not GitHub issues (the repo is public).
- "Lesser-known" means ORNL work scattered across the open web that nobody has pulled together: standalone ornl.gov sites, OSTI and DOE CODE records, closed-source tools described only in papers, tech-transfer listings, datasets, partner pages, as well as low-visibility repos in the catalog snapshots.
- RULES.md, GOAL.md and docs/research-team.md still govern every round. GOAL.md's "exceptional over volume" applies to the depth tier; the breadth tier exists so the overall view can be wide.
- Sessions resolving a grilling ticket use the grilling and domain-modeling skills. Research tickets are resolved by a fresh agent that writes its findings to the linked file.
- No new scripts before a ticket shows the existing ones are the bottleneck.

## Decisions so far

- [T3. What does a breadth entry contain?](#t3-what-does-a-breadth-entry-contain): a leads.csv row plus a short `documented` card, so the library can answer questions about it.
- [T1. How much of the lab does Atlas cover today?](#t1-how-much-of-the-lab-does-atlas-cover-today): computing, neutrons, cyber, grid and manufacturing are covered; physical sciences, biology/health, non-cyber national security and isotopes are blank.
- [T2. How big and how in-lane is each known backlog?](#t2-how-big-and-how-in-lane-is-each-known-backlog): about 55 open leads plus roughly 270 in-lane snapshot records never looked at; the 15 GitHub records are the cheapest place to start.
- [T5. What is the whole-lab view, physically?](#t5-what-is-the-whole-lab-view-physically): LAB-TREE.md, extended with a directorate layer and off-catalog leads.
- [T6. Which backlog goes first, and in what order after?](#t6-which-backlog-goes-first-and-in-what-order-after): alternate breadth and depth, starting with the 15 GitHub records, then the windowed CAN detector, then health AI, then the top deep lead.
- [T7. Can a card point at a lead instead of a catalog project?](#t7-can-a-card-point-at-a-lead-instead-of-a-catalog-project): yes, through a separate optional `lead_ids` field; leads stay out of the catalog.
- [T4. What earns an extreme deep dive?](#t4-what-earns-an-extreme-deep-dive): both a mechanism not seen elsewhere in Atlas and enough public code or paper detail to take it apart.

## Tickets

### T1. How much of the lab does Atlas cover today?
- Type: research (AFK). Blocked by: none. Owner: research agent, 2026-11-21.
- Question: Measured against ORNL's public organization (directorates, divisions, user facilities and major programs as ornl.gov presents them), which parts of the lab have no or thin coverage across the catalog, leads, LAB-TREE.md, the atlas registry and the deep dives? Which public surfaces would represent each gap best?
- Findings: [docs/wayfinder-research/t1-lab-coverage.md](wayfinder-research/t1-lab-coverage.md)
- Resolution (research agent, 2026-11-21): computing/OLCF, neutrons, cyber (CRID), grid, additive, fission and buildings are well covered. Largest gaps: the Physical Sciences Directorate (Physics, Chemical Sciences, MST, CNMS) has no catalog row or lead; biology and health (Biosciences and the CSED health AI work such as pathology-report NLP) have none; national security outside cyber (nuclear risk, defense manufacturing, geospatial, including 19 untriaged `gshs-ornl` repos); isotopes and newer facilities, which probably have little public code. 42 of 76 catalog rows have an unknown org unit. Division names come partly from search snippets and are tagged inferred; ornl.gov publishes no single org chart.

### T2. How big and how in-lane is each known backlog?
- Type: research (AFK). Blocked by: none. Owner: research agent, 2026-11-21.
- Question: For each backlog already recorded locally (the open candidate leads, the 15 untriaged snapshot GitHub records, the 111-record DOE CODE gap, the 71 no-repo ORNL DOE CODE records, the remaining Security and Defense technology listings, and any others the handoff or scout reports name), how many items are there, how many look cyber or SWE, how many look unusual, and roughly what would it cost to triage each? Answer only from local files plus a count of the public listing pages; do not triage the items.
- Findings: [docs/wayfinder-research/t2-backlogs.md](wayfinder-research/t2-backlogs.md)
- Resolution (research agent, 2026-11-21): 55 open leads (15 deep, 39 lead, 1 pool), all in lane. The 15 untriaged snapshot GitHub records are the cheapest runnable in-lane pile (about 30 to 45 fetches). The largest unread piles are local snapshots: 487 DOE CODE records and 614 GitHub repos outside the catalog and leads, with roughly 188 and 81 in lane by keyword (±25%). The Security and Defense listing is 13 pages (141 unread), not about 16. The 111-record gap and the 71 no-repo set can't be rebuilt locally, because the raw pull was never saved. Lane and "unusual" figures are keyword inferences only.

### T3. What does a breadth entry contain?
- Type: grilling (HITL). Blocked by: none.
- Question: When a project is added for the whole-lab view but not studied deeply, is a leads.csv row (mechanism, surface, lanes, attribution, sources) enough, or does it also get a short brief or a card, so the overall view reads well and the library can answer questions about it?
- Resolution (owner, 2026-11-21): a leads.csv row plus a short card at evidence level `documented` (problem, mechanism, sources, unknowns; no adaptation beyond an inferred line). No short brief unless the project is promoted. Consequence: the card validator only accepts catalog ids today, which raised T7.

### T4. What earns an extreme deep dive?
- Type: grilling (HITL). Blocked by: none.
- Question: What concrete test separates "very unusual" and "very useful for cyber/SWE" from merely interesting, how is a breadth entry promoted into a deep round, and how many deep rounds run between breadth rounds?
- Resolution (owner, 2026-11-21): a deep dive needs both (a) a mechanism not already seen elsewhere in Atlas, unusual in itself or unusually useful for cybersecurity or software engineering, and (b) enough public code, or paper detail for a rebuild, to take it apart. A breadth entry meeting both is marked `tier_guess=deep` in leads.csv and becomes eligible for the queue. Cadence between breadth and deep rounds moves to T6.

### T5. What is the whole-lab view, physically?
- Type: grilling (HITL). Blocked by: T1, T3.
- Question: Does LAB-TREE.md (organized by research area) become the overall view, extended with directorate structure and off-catalog projects, or does the overall view need a different entry point?
- Resolution (owner, 2026-11-21): LAB-TREE.md stays the overall view. It gains a directorate and division layer from T1's sources, fills division names for catalog rows where a public source supports them, and lists off-catalog leads under their branch. No new entry point.

### T6. Which backlog goes first, and in what order after?
- Type: grilling (HITL). Blocked by: T1, T2, T4.
- Question: Given the coverage gaps and backlog sizes, what is the ordered queue of the next several rounds (breadth and depth), with each round's question and stop bound?
- Resolution (owner, 2026-11-21): alternate breadth and depth. Each round runs through `/ornl-research` under docs/research-team.md and appends its own plan and result to the handoff.
  1. Triage (breadth): the 15 untriaged snapshot ORNL GitHub records in the lanes. Lead rows plus `documented` lead cards; mark any that pass the T4 test as `tier_guess=deep`. Bound: one scout, about 45 fetches, then a referee.
  2. Deep dive: ORNL's windowed CAN follow-up (DOE CODE 141444, pinned `695a24e`) on ROAD with the two length controls from the last round.
  3. Discover (breadth): the blank branches from T1, health AI first (Biosciences and CSED health, e.g. pathology-report NLP), then Physical Sciences, from the local DOE CODE snapshot and division pages; LAB-TREE.md gains those branches.
  4. Deep dive: the strongest T4 pick among the open deep-tier leads at that time.
  After round 4, repeat the alternation from the T2 backlog table; LAB-TREE.md's directorate layer is built during rounds 1 and 3.

### T7. Can a card point at a lead instead of a catalog project?
- Type: grilling (HITL). Blocked by: none.
- Question: `scripts/research_library.py` rejects cards whose `project_ids` are not catalog ids, and most off-catalog finds will never meet RULES 13 promotion. Should cards accept lead ids (a small validator and packet change), or must every carded project be promoted to the catalog first?
- Lean: accept lead ids, keeping lead and catalog clearly labelled in the packet, since promotion is meant to stay strict.
- Resolution (owner, 2026-11-21): accept lead ids. Done as a small change: cards take an optional `lead_ids` list of unpromoted leads, kept separate from catalog `project_ids`; contract in docs/research-library.md, tests in tests/test_research_library.py.

## Not yet specified

- Whether keyword search in the research library stays useful at several hundred leads, or needs tags or facets. Revisit once breadth entries pile up.
- Whether breadth entries get their own referee pass or a lighter spot check.
- How the plan-usage budget limits round cadence.
- When a breadth entry should also enter the catalog (RULES 13) versus staying a lead.

## Out of scope

- New tooling, schedulers or automation before a ticket shows a need: the existing workflow covers discover, read, rebuild and experiment.
- GitHub issues as the tracker, pushes, publication and any outreach to ORNL.
