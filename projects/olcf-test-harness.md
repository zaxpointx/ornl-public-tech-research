# OLCF Test Harness (OTH)
- Official page / Docs: https://olcf.github.io/olcf-test-harness/ [KNOWN: README, GitHub API homepage]
- Repo: https://github.com/olcf/olcf-test-harness. Sample tests are in https://github.com/olcf/olcf-test-harness-examples [KNOWN: README].
- License: a UT-Battelle BSD-3-style license, copyright 2025 UT-Battelle, LLC. It adds a clause allowing administrative-cost fees for redistribution but banning royalties beyond cost recovery [KNOWN: LICENSE file, https://github.com/olcf/olcf-test-harness/blob/devel/LICENSE]. GitHub shows NOASSERTION because of that extra clause [INFERRED].
- Status: active, last push 2026-12-21, v3.2 released 2026-09-10 [KNOWN: GitHub API, checked 2026-12-22]. The `devel` branch is now being rewritten into version 4, and the README points users to the `release` branch for a stable copy [KNOWN: README on `devel`]. The details below describe v3.2 unless they say otherwise.
- DOE CODE: DOI 10.11578/dc.20250328.1, ORNL-CODE-153320 [KNOWN: README]. OSTI lists the research org as ORNL, and the listed developers are affiliated with ORNL's National Center for Computational Sciences (NCCS) [KNOWN: OSTI records API, code-153320].

## What it is (plain English, 2-4 sentences)
OTH is the tool OLCF uses to automatically test its supercomputers. It builds real science applications, submits them as jobs, and checks that the results are correct and fast enough [KNOWN: docs overview.rst; README]. The docs call it a lightweight templating framework that can run tests one at a time or keep a large set running continuously to simulate a real production workload [KNOWN: overview.rst]. An OLCF paper says the harness runs acceptance testing for all of the center's computers before they go into use [KNOWN: https://www.osti.gov/biblio/1735403]. Acceptance testing is how a center signs off on a new machine before users rely on it.

## How it works (plain English, no jargon without definition)
- Each test is a small folder with three scripts: build the program, run the job, and check the output [KNOWN: overview.rst].
- You write an input file (`rgt.inp`) that lists which application tests to run, then call `runtests -i rgt.inp --mode start stop` for one round, or `--mode start` to keep resubmitting continuously [KNOWN: README, overview.rst at v3.2]. Version 4 on `devel` replaces this with a command called `othctl` [KNOWN: README on `devel`].
- A machine config file (`.ini`) tells the harness about the system. Version 3.2 ships examples for Frontier and Summit (Frontier's predecessor). `devel` has Frontier plus Kubernetes and OpenShift variants, and no longer has Summit [KNOWN: configs/olcf_examples on both].
- It submits jobs through the machine's job scheduler. A scheduler is the queue system that decides when your job gets nodes. Version 3.2 supports Slurm, LSF and PBS [KNOWN: harness/schedulers]. `devel` adds Kubernetes and OpenShift for container platforms [KNOWN: oth/schedulers].
- After each run, a check script writes `output_check.txt` with pass/fail for correctness and performance. Results are archived under `Run_Archive/latest` [KNOWN: README]. Results can also be logged to InfluxDB or Kafka [KNOWN: harness/libraries/rgt_database_loggers at v3.2].
- The README's example runs LAMMPS, a molecular-dynamics code, on one Frontier node [KNOWN: README].

## How the project is organized (repo structure, languages, build, maintainers/org unit, release cadence)
- Languages: about 95% Python, plus small amounts of batch, Make and shell [KNOWN: GitHub languages API].
- `harness/bin/` has the entry points (runtests.py, test_harness_driver.py). `harness/libraries/` has the core logic (test objects, config parsing, status files, database loggers, output hub). Then there's `harness/machine_types/`, `harness/schedulers/`, `configs/`, `modulefiles/` (so it loads as an HPC environment module), `doc-sphinx/` (docs source), `tests/` and `scripts/` [KNOWN: repo tree, 2026-10-24]. By 2026-12-22 `devel` had renamed `harness/` to `oth/` [KNOWN: repo tree].
- Build: `devel` has a `pyproject.toml`; v3.2 does not [KNOWN: repo tree]. It's loaded through `module load olcf_harness` or by adding it to PATH [KNOWN: README].
- Releases: v2.1 (2021-02-27), v3.0 (2025-03-31), v3.1 (2025-07-28) and v3.2 (2026-09-10) [KNOWN: GitHub releases API]. The README says v3.2 is expected to be the final version fully backward-compatible with 2.x [KNOWN: README note]. The same note says version 4.0 will refactor or remove some features, which may break older tests [KNOWN: README at v3.2].
- Contributors: about 28 per the GitHub API, counting anonymous ones [KNOWN].
- Org unit: NCCS (National Center for Computational Sciences) at ORNL, per the developer affiliations on the OSTI record [KNOWN]. The repo is in the `olcf` org [KNOWN]. The docs' original file header calls it the "NCCS_Test_Harness", created 2016 [KNOWN: doc-sphinx/source/index.rst at v3.2]. The tool is much older than the 2021 GitHub repo: OLCF introduced it in 2007, when it was used to test the Jaguar supercomputer [KNOWN: https://www.osti.gov/biblio/1735403].

## Who uses it / why it matters
- OLCF staff testing systems like Frontier, and anyone running a test suite on an HPC cluster, since it supports adding new machines [KNOWN: README mentions adding a new machine; staff use INFERRED].
- Running suites continuously catches hardware or software problems after upgrades before they hit researchers [INFERRED].

## Related projects
- Tests run on the OLCF systems documented in olcf-user-docs [INFERRED].
- Same facility as DataFed's central services (OLCF) [KNOWN: DataFed docs].
- HeCBench (benchmarks) is a possible test source [INFERRED: not checked].

## Known / Inferred / Unknown
- [KNOWN] Purpose, build/run/check model, schedulers, machine configs, releases and the v3.2 compatibility note, NCCS research org, DOE CODE DOI, custom BSD-3-style license.
- [INFERRED] That commit activity follows machine bring-ups.
- [UNKNOWN] Which test suites OLCF actually runs in production. Those aren't in the public repo.

## Sources (URL, accessed date)
- https://github.com/olcf/olcf-test-harness (README, LICENSE, doc-sphinx/source/index.rst and user_guide/overview.rst, tree), accessed 2026-10-24
- https://api.github.com/repos/olcf/olcf-test-harness (+ /languages, /releases, /contributors), accessed 2026-10-24
- https://www.osti.gov/biblio/code-153320 (via the catalog note), accessed 2026-10-24

## Fact-check notes (2026-10-24)
- Corrected: README doesn't mention a v4.0; it only says v3.2 is the last fully 2.x-compatible version. (Wrong: a 2026-12-22 check found the v3.2 README does mention version 4.0. Line fixed above.)
- Corrected: OSTI's research_orgs field says ORNL only; NCCS comes from the developer affiliations on the same record.
- Verified: LICENSE text (2025 UT-Battelle, cost-recovery clause); releases v2.1, v3.0, v3.1, v3.2 with dates; created 2021-01-11; Python 94.7%; 28 contributor pages; DOI 10.11578/dc.20250328.1 and ORNL-CODE-153320 in README; schedulers (slurm, lsf, pbs, k8s, openshift); configs (frontier, frontier_k8s, frontier_openshift, summit); index.rst 'NCCS_Test_Harness' created 2016; overview.rst 'light-weight templating framework'; rgt.inp, --mode, output_check.txt, Run_Archive/latest, LAMMPS example.
- The /sw/acceptance path is from the public README, not restricted material.

## GOAL.md questions (added 2026-10-24)
- **Who pays (Q3):** DOE CODE code-153320 lists the Office of Science, and an ORNL paper on acceptance testing for Frontier lists ASCR, that office's computing research program. [KNOWN: OSTI code-153320 and https://www.osti.gov/biblio/1735403]
- **Where in the tree (Q2):** ORNL, then computing, then the Oak Ridge Leadership Computing Facility (OLCF). It's the facility's acceptance-testing tool. [KNOWN: https://www.osti.gov/biblio/1735403]
- **What it teaches about ORNL (Q8):** new supercomputers get proven with a public test framework, and the README's examples target Frontier. [KNOWN: README] Commit activity seems to rise around machine bring-ups. [INFERRED: see signals/olcf-test-harness.md]
- **Student angle (Q9):** there's no CONTRIBUTING file at the top level, but the docs have a contributing page. CI runs docs, lint and tests. [KNOWN: tree, workflows] It's Python and batch-scheduler work, which is the closest match in the catalog to Linux and ops skills. Real runs need an HPC system, but the code and examples are readable. [INFERRED]
- **Searched without result (Q10):** see signals and this brief's unknowns.

### Second pass (2026-10-29)
- Rule 17 spot check on a fresh clone: 1,073 commits on all branches and 1,070 on the default branch (devel), first commit 2015-03-10, last 2026-10-28. That's 15 more than the 1,058 / 1,055 counted through 2026-10-16. Yearly all-branch counts match signals/olcf-test-harness.md by author date; by committer date, 2022 and 2023 read 109 and 117, not 121 and 105.
- Release dates: v2.1 published 2021-02-27 per its GitHub release page (tag commit 2021-02-24), and v3.0, v3.1 and v3.2 match. LICENSE shows a 2025 UT-Battelle copyright.
- The status line's last push of 2026-10-16 is now out of date; there was a commit on 2026-10-28. It's left as an as-of-access-date fact and flagged here.
- The 2026-10-24 fixes (no v4.0 claim, NCCS from developer affiliations) are in place.
