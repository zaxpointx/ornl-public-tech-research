# Atlas rebuild: plan and tracker

This is the only tracker for splitting the research into four atlases with one shared search. A new session starts here, then runs `python3 docs/atlas-rebuild/move_map.py check`.

**Where it stands (2026-12-22):** all five phases have been worked through on this computer. Two targets were missed on the first scored tests: facts 94 of 100 (target 97) and sealed questions 19 of 30 (target 26). Every fact miss is fixed. Search has been changed since, and a new sealed set scored 26 of 30. Everything is committed with signatures. Only this repo's working branch is pushed. The Cyber Atlas branch and the three new repos stay local, because they hold the private guides and need Cayden's yes.

## Goal

Ask a plain question, get a correct, sourced, useful answer. Cayden learns from it, and Claude Code uses it while building. More pages is not the goal.

## The split

| Atlas | Holds | Lives in |
|---|---|---|
| ORNL | ORNL work only, on any subject | `ornl-public-tech-research` |
| National labs | The other DOE labs, DOE-wide projects and Y-12, on any subject | `national-labs-atlas` (new) |
| Cyber | Attacks, defenses, incidents, tools, labs, and security projects made outside the labs | `cyber-learning-atlas` |
| Software engineering | Engineering practice, courses, and projects made outside the labs | `software-engineering-atlas` (new) |
| Shared search | The search tool, guide list and test questions | `atlas-search` (new) |

**How a project gets its one home.** Take the first rule that fits.

1. ORNL is the first-named maker, or it is already in an ORNL catalog: ORNL. This is narrower than [RULES 13](../RULES.md), which also accepts ORNL as a contributor.
2. The first-named maker is another DOE lab, Y-12, or a DOE-wide program: national labs.
3. It is about security: cyber.
4. Everything else: software engineering.

Guides, courses, competitions and source lists follow their topic, not their maker, except lists about the labs themselves. The Cyber Atlas `tool-*` entries count as guides, because they teach you to use the tool. Other atlases link to a project's home and never copy it. The cost is that Spack and Malcolm leave the atlases where a reader might look first, so the cyber and software engineering front pages each need a short "made at the labs" list of links.

## The move map

- [files.csv](atlas-rebuild/files.csv): every tracked file in the three repos and every changed file in the six unmerged branches, with where it goes.
- [entries.csv](atlas-rebuild/entries.csv): one row for each ORNL catalog project, Y-12 item, lead, Cyber Atlas entry, hidden-projects card and report-only project, with its home and any duplicate.
- [report-projects.csv](atlas-rebuild/report-projects.csv): projects named only inside the unmerged reports. This one is edited by hand and feeds `entries.csv`.
- [move_map.py](atlas-rebuild/move_map.py): builds the first two. `check` fails if the tables differ from the rules, or the rules lose, double-book or collide anything. `after` compares every moved file with its original and looks for every entry and pointer.

Change the rules in the script and rebuild. The checks prove nothing is unaccounted for. They can't prove a home is right, so a person still has to judge that.

## What the audit found

**Research was sitting unseen.** Six branches of the Cyber Atlas never reached its `main` and are not in its open pull request: five research reports from November 22 and a December 19 branch with 33 entries, eight project pages and a study of federal patch deadlines. The December gap report missed them. They are in the map now.

**The biggest move is private to public.** `research-guides` is a private repo holding five long guides, about 44,000 words. Three belong in the labs atlas, one in cyber and one in software engineering. Moving them into public repos publishes them, so that waited for Cayden's yes, given 2026-12-23.

**Overlaps.** The map has 757 entries, and 98 of them repeat another one, mostly projects the unmerged reports also cover. That leaves 659. ADIOS2 and the Frontier guide are in both the software engineering and ORNL atlases, and Malcolm, Thorium and Buttercup each appear on two cyber branches. The famous hacks guide also overlaps `incidents/`.

**Most links work.** On 2026-12-21, 964 links were tried from the Cyber Atlas PR 20 branch, the private guides, and the ORNL cyber and Y-12 sections. One is confirmed dead: a Y-12 job posting (410). Another 118 blocked the script, gave other errors or are local addresses, so they are unconfirmed. A second run tried 304 more from the six unmerged branches, the hidden-projects page and the 2026 field guide: 294 opened, 8 blocked the script and 2 did not answer. Earlier, a random 120 links from the rest of this repo turned up one real dead link, `ORNL/Stor4Build`.

**Bookkeeping has drifted in this repo.**
- The 24 briefs in `atlas/cyber/` are not in the main catalog. They wait on a second fact-check.
- Fifteen leads still say "candidate" although a brief exists. Matching by name and link found three more than matching by id, and reading them found two more.
- The README says 74 projects and the catalog has 77.
- Six projects are marked active with no code update in over a year.
- Six compiled Python files are committed.

## Phases

1. **Audit and move map.** Done 2026-12-21.
2. **Split, then search across all four.** Done 2026-12-22. Results are below.
3. **Fact-check what exists.** Done 2026-12-22. About 868 lines in the three smaller atlases and 4,092 in this one were checked against their sources. 389 and about 1,123 were changed. Several checkers marked unchanged lines as holding in bulk, so treat those totals as approximate.
4. **Fill gaps with deep research.** Done 2026-12-22: all 17 labs, deeper Idaho, Argonne and Brookhaven pages, an [internship plan](../lessons/internship-plan.md), a build-break-fix login lab, and 15 more attack techniques.
5. **Test with real questions, fix what fails, finish the front pages.** The scores are below.

## Scores

Fresh checkers who had not written the pages graded both tests.

- **100 random facts, 2026-12-22: 94 held up. Target 97, missed.** Three lines were wrong or overstated in substance, one had an arithmetic error, and two carried a weaker label than the evidence supports. All six are fixed, and each pattern was searched for in all four atlases. An earlier practice round scored 83. The fixes do not change the 94.
- **30 sealed questions, 2026-12-22: 19 passed. Target 26, missed.** Of the 24 the library can answer, 13 passed. All 6 it cannot answer got a warning. Two failures had the right answer without a source link, four showed the wrong part of the right page, and five missed the page.
- **30 new sealed questions, 2026-12-22, after changing the search: 26 passed. Target 26, met.** 21 of 24 answerable and 5 of 6 not covered. A different helper wrote them from the pages, and the maintainer never saw them before grading. Three of the four misses are fixed in the pages: CAN-D, bus factor and race conditions. The fourth is a question about laptops that got no warning.

What made the difference: about 6,000 everyday questions, each tied to the section that answers it, in `atlas-search/library/asks/`. Rewriting questions with a local AI model, splitting pages into smaller pieces and changing the ranking weights were each tried on practice questions. None beat it, and the first made things worse. A checker sampled 120 of the everyday questions: 96 fully answered by their section, 20 partly, 4 not.

## What phase 2 did

- Every entry and page went where the map says, and old public pages became one-line pointers. `move_map.py after` confirms each file, entry and pointer is in place.
- The Cyber Atlas work is on a new local branch, `claude/atlas-rebuild`, built from PR 20 plus the six branches that never reached `main`.
- Three new folders exist locally: `national-labs-atlas`, `software-engineering-atlas` and `atlas-search`.
- Search covers the four atlases and 48 outside guides, can filter to one atlas, and shows the evidence label, date and sources on each result.

A fresh reviewer then compared the split with the originals. It found every entry had survived, and it found these faults, all fixed:

- **Privacy.** Pages written for one reader now address any student.
- **People's names.** A cyber page had a section on six named researchers, and the case studies named executives and maintainers. The Cyber Atlas rule is roles, not names, so names are out. The section is still in its original branch.
- **Search.** The filter stopped at two results per atlas, some "checked" dates were really project start dates, and the 24 ORNL cyber briefs were not searchable.
- **Meaning.** One page had the wrong title, and several hidden-project cards had a wrong cost or had lost a caution.

**Search score** (83 questions, right page first / in the top five): 57 / 73 before the split, 54 / 73 now. Expected pages were renamed for the move and no question changed. Plain-language questions are still the weak spot, 10 of 15.

## The rule for "active"

Active means a commit on the default branch or a release in the last 12 months, or an online service that was live when checked. Quiet means public code with nothing newer. It is [RULES 14](../RULES.md), and `python3 ../atlas-search/scripts/upkeep.py quiet` checks every project against GitHub. On 2026-12-22 it moved 16 catalog projects to quiet, including the six wrongly called active.

## Needs Cayden

- **Merge the two `claude/atlas-rebuild` branches**, here and in the Cyber Atlas. Until the cyber one merges, a few links from the other atlases to new cyber pages give a 404.
- **Hold or merge [Cyber Atlas PR 20](https://github.com/zaxpointx/cyber-learning-atlas/pull/20).** Suggestion: hold it, because merging publishes the software engineering pages at an address they are about to leave. The rebuild branch already contains it.
- **Close or merge [PR 3](https://github.com/zaxpointx/ornl-public-tech-research/pull/3) here.** It rewords "OSINT" as "public research" in four files, including the README that phase 5 rewrites. Suggestion: carry the wording into phase 5 and close it.
- **Decide on PRs 1 and 2 here.** Both are automatic GitHub Actions updates and don't touch the rebuild.
- **Pick a code license** for the search tool. This repo has only CC BY 4.0, which is meant for writing. Suggestion: MIT, which the Cyber Atlas already uses for its scripts.

## Decisions

- 2026-12-21: homes are decided by who made a project, not its subject, so Cayden's request to keep the labs separate has one clear test.
- 2026-12-21: new repos start from copies, not rewritten history. Rewriting would create many new unsigned commits, and the originals stay available.
- 2026-12-21: `research-guides` stays as the private original.
- 2026-12-23: Cayden approved publishing. The three new repos are public with four of the five guides. The fifth is on the pushed cyber branch. Wording that hinted at one reader's school year was made neutral first.
- 2026-12-21: uncertain makers were settled from primary sources. EPICS began at Los Alamos and Argonne joined, so it is national labs. OpenMC (MIT), Legion (Stanford) and HDF5 (NCSA at Illinois) are software engineering. The hls4ml tool goes to national labs because Fermilab is first-named on its paper. The neutron proof goes to cyber because Princeton is first-named.
- 2026-12-21: Zeek stays in cyber as a usage guide. It began at Berkeley Lab in 1995 as Bro and is independent today, so the labs atlas links to it.
- 2026-12-21: entries that bundle several tools, such as Ghidra with Kaiju and OGhidra, are split so a merge can't swallow one.
- 2026-12-22: the 24 cyber briefs stay in `atlas/cyber` with their own list, `cyber-catalog.csv`, so no links break. The X-ray scientist maker stays in national labs, because its institute is run jointly by Stanford and SLAC.

## Proposed change to the global agent rules (not applied)

Grok Bot owns that file, so this is only a suggestion. Add one line under "Where things are":

> Before designing or writing auth, input handling, migrations, APIs, tests, CI, deploys or agent tools, or answering a question about a lab or an attack, run `python3 ~/Projects/atlas-search/scripts/guide_library.py search "<question>"` and follow `~/Projects/atlas-search/AGENTS.md`.

## Handoff, 2026-12-22

All five folders are committed. This repo's and the Cyber Atlas's `claude/atlas-rebuild` branches are pushed and not merged. The three new repos were published on 2026-12-23.

**Still weak**
- GitHub's link check is red in two new repos. Software engineering: three links that wait for the cyber merge. National labs: one of those, a Y-12 job post already recorded as closed, and four Los Alamos pages that open normally but answer GitHub's servers with 404.
- The facts score is 94, below the 97 target. A fresh 100 would show whether the later fixes raised it.
- Search can say "On topic" when one specific fact is missing, such as a salary or a price.
- Some everyday questions for the outside guides were written from headings and openings, not full sections.
- About 500 of 2,940 links blocked the script or gave no answer, so nobody has confirmed them.

**Left to do**
1. Get the approvals under "Needs Cayden".
2. Create and push the three new repos, then push the Cyber Atlas branch.
3. Only then merge, because the pointer pages here link to the new repos.
