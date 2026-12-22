# OLCF Test Harness deep dive: connections and usage

Map and usage sections for the OLCF Test Harness deep dive (walkthrough expected at `deep-dives/olcf-test-harness.md`; timing against machine launches is in [olcf-test-harness-timing.md](olcf-test-harness-timing.md)). Independent research from public sources only; not affiliated with ORNL. All sources accessed 2026-10-24 (ET). Link numbers refer to `connections/map.md` (pass 26). People appear by role only. Rule 16 limits apply: artifacts only, no systems. Machines are named only as the public config and README name them; no hostnames, networks or addresses were read or recorded.

## Map

### Plain-language picture
The OLCF Test Harness is a Python tool that runs batches of application tests on a supercomputer and records whether they pass, mainly while a new machine is being accepted and checked. Its public example configs target Frontier and the older Summit [KNOWN]. It talks to whichever job scheduler the machine uses, with modules for Slurm, LSF, PBS, Kubernetes and OpenShift (the last two only on the development branch, not in the release branch, 2026-12-22) [KNOWN]. It needs nothing beyond standard Python to run, with optional YAML and template extras and optional loggers that send results to InfluxDB or Kafka [KNOWN]. The tests themselves live in a separate public examples repo [KNOWN]. We found nothing public that depends on it (looked at GitHub dependents, PyPI and conda-forge) [UNKNOWN], and no other ORNL catalog project shares code with it; HeCBench is a neighbor in purpose only [INFERRED].

### Diagram
```mermaid
graph LR
  oth[OLCF Test Harness]
  subgraph machines[Target machines, from public config]
    frontier[Frontier]; summit[Summit]
  end
  subgraph sched[Scheduler modules]
    slurm[Slurm]; lsf[LSF]; pbs[PBS]; k8s[Kubernetes / OpenShift]
  end
  subgraph py[Python tooling]
    ext[pyyaml, jinja2 optional]; dev[mypy, pytest, ruff, Sphinx]; dbl[InfluxDB / Kafka loggers optional]
  end
  examples[olcf-test-harness-examples] -->|test suites| oth
  oth -->|example configs| frontier
  oth -->|example config| summit
  oth --> slurm
  oth --> lsf
  oth --> pbs
  oth --> k8s
  oth -.-> ext
  oth -.-> dev
  oth -.->|results| dbl
  olcfdocs[OLCF User Docs] -.-|same olcf org| oth
  nccs[NCCS] -.-|developer affiliation on DOE CODE| oth
  hecbench[HeCBench] -.-|HPC testing, no code tie| oth
  outside[Ramble, exaCB, ClusterBench papers] -.->|mention as related work| oth
```
Validated with mermaid-cli on 2026-10-24. Solid arrows come from code or config. Dashed lines mean optional pieces, same-organization ties, inferred neighbors, or mentions in papers (see the tags below).

### Links (map.md numbers)
- **Link 43, OLCF Test Harness and OLCF User Docs** [KNOWN]: both are in the olcf GitHub org, and the README configures Frontier test suites.
- **Link 76, and NCCS** [KNOWN]: developers on DOE CODE code-153320 list NCCS affiliations; the record's research-org field says only ORNL.
- **Link 181, target machines** (new) [KNOWN]: `configs/olcf_examples/` holds `frontier.ini`, `frontier_k8s.ini`, `frontier_openshift.ini` and `summit.ini`, and the README walks through launching an example on Frontier. This corroborates link 43's Frontier part. Note: the discovery-pass signals section says Frontier is the one machine with its own example config, but `summit.ini` was also in the public folder on 2026-10-24. It was removed from the development branch on 2026-11-23 and is still in the release branch [KNOWN: git log, 2026-12-22].
- **Link 182, schedulers** (new) [KNOWN]: `oth/schedulers/` (formerly `harness/schedulers/`, moved 2026-10-15) (corrected in a fact-check pass, 2026-10-29) has `slurm.py`, `lsf.py`, `pbs.py`, `k8s.py` and `openshift.py` on a shared `base.py`.
- **Link 183, Python tooling** (new) [KNOWN]: `pyproject.toml` lists "dependencies = []" and Python ">=3.6". Optional extras are pyyaml, jinja2, python-dateutil and requests. Dev tools are mypy, pytest and ruff, docs use Sphinx, and the build backend is hatchling. Optional result loggers for InfluxDB and Kafka sat in `oth/libraries/rgt_database_loggers/db_backends/` in October and are now in `oth/db/`; the release branch still has the older `harness/libraries/` path. (corrected in a fact-check pass, 2026-12-22)
- **Link 184, the examples repo** (new) [KNOWN]: the README says "Sample tests can be found at https://github.com/olcf/olcf-test-harness-examples". That repo has `frontier`, `summit` and `hello_world` folders, 4 stars, 0 forks, and a last push on 2023-09-19 UTC.
- **Link 185, HeCBench** (new) [INFERRED] common domain: both are ORNL-side HPC testing or benchmark codes; [KNOWN] neither README names the other. Related HeCBench links: 11 and 155 (OLCF training material) and 158 (HeCBench's own reach).
- **Link 186, outside benchmarking frameworks** (new) [KNOWN] mentions; [INFERRED] as related work; [UNKNOWN] use by any other center. See the usage section below.
- **Anything that depends on it:** none found. GitHub dependents showed "0 Repositories" on 2026-10-24, and we found no package on PyPI or conda-forge [KNOWN: what those pages showed, signals/olcf-test-harness.md]. Use that leaves no public trace is [UNKNOWN].

## Who actually uses it
The full usage table, with registries, GitHub dependents and the DOE CODE record citations, is in [signals/olcf-test-harness.md](../signals/olcf-test-harness.md#who-actually-uses-it) and is not repeated here. This adds the paper-mention split and the other-centers question.

**In-house versus outside.** The harness is OLCF's own acceptance and regression testing tool, and nearly all of its public trace comes from ORNL [INFERRED, medium].
- **Papers:** an OpenAlex full-text search for "OLCF Test Harness" found 11 works on 2026-10-24 and 12 on 2026-12-22. 8 include an ORNL author: the DOE CODE record, a 2025 paper on adding database support to the harness, the Harmony paper, OLCF acceptance-testing and Frontier hardware-defect papers, a paper on running AthenaPK on Frontier, a Summit deployment paper, and the MFC 5.0 flow solver paper. Some of these also have university co-authors. [KNOWN: api.openalex.org] (corrected in a fact-check pass, 2026-12-22)
- **Outside papers:** 4 have no ORNL author. They are Ramble (2023, Google), [exaCB](https://arxiv.org/abs/2603.22251) (2026, Jülich), ClusterBench (2026, FAU Erlangen-Nürnberg) and a 2025 paper on testing supercomputers with the MFC flow solver (Georgia Tech and HPE). [KNOWN: api.openalex.org] (corrected in a fact-check pass, 2026-12-22) The first three are benchmarking frameworks of their own. exaCB lists the harness in its literature review [KNOWN: exaCB paper], and the others most likely mention it as related work too, not as a tool they run [INFERRED, medium].
- **GitHub:** 14 stars, 10 forks, 0 dependents on 2026-10-24. All 10 forks were owned by personal accounts, not organizations. They were counted only, with no owners looked up. [KNOWN: GitHub API]
- **Other centers:** no public page found says another computing center runs the harness [UNKNOWN; logged in verification/not-found.md].
- **Funding:** the DOE CODE record (code-153320) lists the Office of Science as sponsor, and the discovery pass found ASCR on 3 of 4 OSTI hits [KNOWN per signals/olcf-test-harness.md]. Nothing beyond those records is claimed.

Reasoning: the harness is used where it was built. Outsiders who build their own test frameworks know about it and cite it, which is a sign of influence, not of adoption [INFERRED, medium confidence].

## Sweep 2 notes (fact-check pass, 2026-10-24)
- Verified against a fresh clone and the GitHub API: the four example configs including `summit.ini`, the five scheduler modules on `base.py`, `dependencies = []`, Python >=3.6, hatchling, the InfluxDB and Kafka loggers, the examples-repo quote, and that repo's `frontier`, `summit` and `hello_world` folders. No corrections.

## Fact-check notes (2026-10-29)
Second logged check of this file (the first was the 2026-10-24 sweep).
- Verified: 14 stars and 10 forks (GitHub API); the four configs in `configs/olcf_examples/`; `pyproject.toml` has no required dependencies and Python >=3.6; scheduler modules for Slurm, LSF, PBS, Kubernetes and OpenShift.
- Corrected: the scheduler folder moved from `harness/schedulers/` to `oth/schedulers/` on 2026-10-15. The same old path appears in map link 182, which this pass did not edit.

### Later check (2026-12-22)
- The development branch is being rebuilt for version 4: `summit.ini` was removed on 2026-11-23 and the database code moved to `oth/db/`. The lines above now say which date or branch they describe.
- Corrected: exaCB's authors are all from Jülich on its arXiv copy, and a fourth outside paper was missing.
