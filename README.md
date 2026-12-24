# ORNL atlas

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)
![Sources: public only](https://img.shields.io/badge/sources-public%20only-blue)

What Oak Ridge National Laboratory builds in public, explained in plain English: the software, tools and datasets, how they work, and what you can learn or reuse. Every claim says where it came from and how sure we are.

> [!IMPORTANT]
> **Independent research. Not affiliated with, sponsored by, or endorsed by ORNL, UT-Battelle, LLC, or the U.S. Department of Energy.** Everything here comes from public sources. No logins, no restricted material, and no contact with lab staff. Findings can be wrong or out of date; see [Corrections](CONTRIBUTING.md).

## Our best result

We reran one of ORNL's public tests for spotting hacked car signals and matched its published numbers. Then we scored the same tool on normal driving with **no attack at all**. For four of five attack types, the published score was inside the range normal driving gets.

So on this test, a decent score isn't good evidence that the tool noticed an attack. [Read it in plain English](atlas/labs/can-online-benchmark-road/README.md), with the code and raw results.

**Limits:** one dataset, one car, one tool, 19 sets of normal driving, and our own stand-in for a part that isn't public. No human expert has reviewed it. We [searched for earlier work](atlas/labs/can-online-benchmark-road/prior-work.md) and found the idea used elsewhere since 2003, but not on this test.

## Start with what you want

| You want to | Go to |
|---|---|
| See the coolest ideas first | [Engineering patterns](lessons/engineering-patterns.md): tricks from 15 ORNL codebases, each tied to the exact lines of code |
| Look up a project | [Project index](INDEX.md): 100 projects by subject, almost all with a plain-English brief |
| Get into cybersecurity at ORNL | [Cyber section](atlas/cyber/README.md), then [8 projects you can build](atlas/cyber/learn-and-build.md) |
| Aim for an internship | [Internship plan](lessons/internship-plan.md): the real programs, the skills in order, and a project for each |
| Understand how the lab works | [How ORNL works](lessons/how-ornl-works.md) and the [lab map](LAB-TREE.md) |
| Read one great story | [Cyberwheel](deep-dives/cyberwheel/synthesis.md), an AI that practices defending a network, or [how neutron data gets from a beam to a scientist](deep-dives/sns-neutron-pipeline.md) |
| Ask a question in plain words | [Atlas search](https://github.com/zaxpointx/atlas-search), which covers all four atlases and 48 outside guides |
| See everything | [The full map of this repo](docs/full-map.md), the [book plan](docs/book-plan.md), the [publication workflow](docs/publication-workflow.md) and the [coverage matrix](docs/coverage-matrix.md) |

## How far to trust it

- `[KNOWN]` is stated in the linked source. `[CORROBORATED]` means a second independent source agrees. `[INFERRED]` is our reasoning. `[UNKNOWN]` means we looked and couldn't find out.
- **Active** means a commit or release in the last 12 months. **Quiet** means public code with nothing newer. On 2026-12-22, 51 of our 101 entries were active and 22 were quiet (one tool has two entries because it was renamed); the rest have no public date to judge by, or only a software record.
- Fixes are logged in the [verification log](verification/log.md), and searches that found nothing are kept in [not found](verification/not-found.md). The rules are in [RULES.md](RULES.md) and the method in [methodology](docs/methodology.md).

## The other atlases

- [National labs](https://github.com/zaxpointx/national-labs-atlas): the other Energy Department labs, and Y-12 next door.
- [Cyber](https://github.com/zaxpointx/cyber-learning-atlas): attacks, defenses, real incidents and hands-on labs.
- [Software engineering](https://github.com/zaxpointx/software-engineering-atlas): how great software gets built.

## Who made this

Maintained by Cayden Wilson ([ZaxPointX](https://github.com/zaxpointx)), who sets the scope, reviews the writing and makes the editorial decisions. The research is done with AI assistants in separate roles, including a fact-checker who didn't write the page ([roles](docs/roles.md)). Found a mistake? Open an issue with the correction template ([how](CONTRIBUTING.md)).

Written research is under [CC BY 4.0](LICENSE). To cite it, use [CITATION.cff](CITATION.cff). Project names belong to their owners.
