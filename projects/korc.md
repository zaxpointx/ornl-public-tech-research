# KORC (Kinetic Orbit Runaway electrons Code)
- Official docs: https://ornl-fusion.github.io/KORC/ (generated from the repo's `docs/` folder with FORD, a Fortran documentation tool). [KNOWN: README, GitHub homepage field, `FORD_PF.md`]
- Repo: https://github.com/ORNL-Fusion/KORC (default branch `main`). GitHub's description is "Kinetic Orbit Runaway Code (KORC)". [KNOWN: GitHub API]
- License: MIT, "Copyright (c) 2021, Oak Ridge National Laboratory". The GitHub API also says MIT. [KNOWN: LICENSE line 1, GitHub API]
- Status: active (rule 14). The last commit on main and the last push were both 2026-12-17. Not archived. [KNOWN: git log, GitHub API, checked 2026-12-22]
- Scope (rule 13): CORROBORATED. Oak Ridge National Laboratory is the copyright holder [KNOWN: LICENSE], and OSTI 1870235 (journal article, 2022-05-23, "Computational study of runaway electrons in MST tokamak discharges with applied resonant magnetic perturbation") lists ORNL as research org and names KORC in its abstract. OSTI 2586907 (2025) also names KORC and lists ORNL alongside General Atomics. [KNOWN: https://www.osti.gov/api/v1/records/1870235 and /2586907, re-fetched in the fact-check pass 2026-10-24]
- Org unit: ORNL-Fusion GitHub org. [INFERRED: a fusion energy group; no division named]

## Plain-language walkthrough
- **What it is:** a simulation code, mostly in Fortran, that follows very fast electrons through the electric and magnetic fields inside a fusion reactor, one particle at a time. [KNOWN: README]
- **Key terms:**
  - A *tokamak* is a doughnut-shaped fusion device that holds hot plasma with magnetic fields.
  - A *disruption* is a sudden loss of that plasma.
  - *Runaway electrons* are electrons that a disruption's electric field speeds up to nearly light speed. A beam of them can melt holes in the reactor wall.
  - *Relativistic* means fast enough that Einstein's corrections matter.
  - The *Lorentz force* is the push a charged particle feels from electric and magnetic fields.
  - *Kinetic orbit* means tracking each particle's actual path, not an average fluid. [KNOWN: README names the Lorentz force, collisions and radiation losses; INFERRED: the explanations]
- **The problem:** large future tokamaks like ITER need to predict and prevent runaway-electron damage. KORC follows sample electrons under the full physics (fields, collisions with the plasma, and energy lost to radiation) to see where they go and what they hit. [KNOWN: README; INFERRED: the motivation]
- **What goes in:** an input file describing the starting electrons (energy, angle and spatial spread), the plasma profiles, and the magnetic and electric fields. The fields can be simple analytic models or field data read from other codes. [KNOWN: `src/korc_input.f90`, `korc_spatial_distribution.f90`, `korc_velocity_distribution.f90`, `korc_profiles.f90`, `korc_fields.f90`, `FIO/` with `fusion_io` and `m3dc1_lib`; INFERRED: the grouping]
- **What happens:**
  1. A "particle pusher" (`korc_ppusher.f90`) steps each electron through time.
  2. Collision and diffusion models (`korc_collisions.f90`, `korc_diffusion.f90`) and an avalanche model (`korc_avalanche.f90`) add the effects of the background plasma. In an avalanche, runaways knock loose more runaways.
  3. The work is spread across processors with MPI and OpenMP, with optional OpenACC for GPUs. [KNOWN: file names, the CMake `USE_ACC` option, `build_scripts/build_nvhpc_gpu.sh`; INFERRED: the order]
- **What comes out:** HDF5 files (a common scientific data format) with particle positions, energies and other diagnostics, analyzed with the bundled MATLAB and Python scripts. [KNOWN: `korc_HDF5.f90`, `Matlab_Analysis/`, `Python_analysis/`]
- **Where humans act:** a fusion physicist picks the scenario and the field source, builds with the right compiler (GNU or NVIDIA HPC), and interprets the output. [KNOWN: build scripts; INFERRED]
- **What it is not:** it doesn't simulate the whole plasma. It follows test electrons in fields that other codes provide (the FIO path reads M3D-C1 output). [KNOWN: FIO folder; INFERRED: the test-particle framing]
- **What's unknown:** which machines it's routinely run on beyond what the build scripts show, and who uses it outside the group.
- **Example:** `Publication_Data/` keeps inputs tied to published papers, such as a 2020 and a 2024 set named after the journals, so results can be reproduced. [KNOWN: folder names; INFERRED: the reproducibility purpose]

## How it works
- About 28 Fortran and C++ files in `src/`. Each `korc_*.f90` module does one job: constants, types, units, coordinates, fields, interpolation (PSPLINE or FIO), profiles, random numbers, particle pusher, collisions, diffusion, avalanche, HDF5 output, and HPC setup. [KNOWN: tree]
- Build options: `USE_ACC` (OpenACC, off by default), `USE_PSPLINE` (on), `USE_FIO` (off), HDF5 precision (FLOAT or DOUBLE), a set of sanitizer options for catching memory and math bugs, and `KORC_BUILD_TESTS`. [KNOWN: CMakeLists.txt lines 40-96]
- Recent work: commits in September 2026 added OpenACC versions of the diffusion routines and fixed a coordinate-conversion bug. December 2026 commits turned on FIO in the workflow build and added heat-orbit and wall tests. [KNOWN: commit messages, checked 2026-12-22]

## How the project is organized
- Top level: `src/`, `FIO/` (fusion-io interface), `test/`, `docs/` (generated site), `User_Documentation/`, `Matlab_Analysis/`, `Python_analysis/`, `Publication_Data/`, `build_scripts/`, `spackenv/` and `spackpack/`, `setup_cmake`, and `build.sh`. [KNOWN: tree]
- Languages: Fortran about 69.1% by bytes, MATLAB 10.9%, C++ 8.7%, Python 8.5%, then small amounts of Shell, CMake and C. [KNOWN: GitHub languages API, checked 2026-12-22]
- Build: the README's quick start uses Spack (a package manager for supercomputers) to get gcc 13.1, CMake, and HDF5 with Fortran and MPI. Other scripts cover NVIDIA HPC compilers, including a GPU build. [KNOWN: README, `build_scripts/`]
- CI: three GitHub Actions workflows (`agate.yml`, `cachepoke.yml`, `onyx.yml`). The README badge points to `agate.yml`. (On 2026-10-24 it still pointed to a removed `spack.yml`.) The `spackenv/` folders are named for specific test machines. I didn't look further, since that's build-target territory and rule 16 bars mapping infrastructure. [KNOWN: file list, README badge]
- Releases: two GitHub releases, "NF_2020" (2020-04-23) and "Pre_DevOps_Merge" (2022-03-04), and five tags in total (also v0.0.1, archive and hocus). No numbered release series. [KNOWN: GitHub API, git tags]
- History: main had 975 commits on 2026-10-24, starting 2019-07-22. By year there were 66 in 2019, 126 in 2020, 76 in 2021, 167 in 2022, 133 in 2023, 311 in 2024, 31 in 2025 and 65 in 2026. 10 stars and 2 forks. [KNOWN: git log, GitHub API] A merge on 2026-12-17 joined two parallel copies of the history, so main now counts 1,764 commits. The earlier work is still public: `archive_branch` holds 510 commits from 2016-03-14, the day the repo was created, to 2018-04-23. [KNOWN: git log, checked 2026-12-22]
- Contributors: 9 including anonymous commit authors, 5 GitHub accounts. [KNOWN: GitHub API, checked 2026-12-22]

## Who uses it / why it matters
Runaway electrons are one of the main risks for large tokamaks, so codes that predict where they go feed straight into reactor safety design. [INFERRED] The repo is small and steady, with commits on main every year since 2019 and a 2024 spike, which looks like an in-house research code more than a community package. [KNOWN: commit counts; INFERRED: the reading] Usage evidence goes in `signals/korc.md` once it exists.

## Related projects
- GITR (`gitr`): another ORNL-Fusion particle-tracking code (impurities rather than electrons). [KNOWN: same org; INFERRED: the domain similarity]
- FAR3d (`far3d`, catalog row): another fusion code in the catalog. No code tie found. [UNKNOWN]
- M3D-C1 and fusion-io (outside projects): field sources through the FIO interface. [KNOWN: `FIO/`]

## Known / Inferred / Unknown
- KNOWN: license and copyright, dates, file layout, build options, build scripts, releases and tags, counts, docs site.
- INFERRED: the physics explanations, the org unit, the in-house reading.
- UNKNOWN: which outside groups run it on their own, the next release plans.

## Sources (accessed 2026-10-24)
- https://github.com/ORNL-Fusion/KORC (README.md, LICENSE, CMakeLists.txt, src/, FIO/, build_scripts/, User_Documentation/, .github/workflows/)
- https://api.github.com/repos/ORNL-Fusion/KORC (plus /languages, /releases, /contributors with and without anon=1)
- http://ornl-fusion.github.io/KORC (linked docs site, not read in depth)
- https://www.osti.gov/api/v1/records?q=KORC%20runaway (search; records 1870235 and 2586907 name KORC)

## GOAL.md questions (added 2026-10-24)
- **Who pays (Q3):** the repo doesn't name a sponsor. [UNKNOWN] A 2025 Physics of Plasmas paper that couples KORC with the NIMROD plasma code (OSTI 2586907, DOI 10.1063/5.0279253, research orgs General Atomics and ORNL) lists DOE Office of Science Fusion Energy Sciences, plus Basic Energy Sciences Scientific User Facilities. [KNOWN: https://www.osti.gov/api/v1/records/2586907, accessed 2026-10-24] That shows who funds work that uses KORC, not necessarily who funds KORC itself. [INFERRED]
- **Who outside uses it (Q6):** the same paper names General Atomics, which runs the DIII-D tokamak, as a co-research org. [KNOWN: OSTI 2586907] More usage goes in `signals/korc.md`.
- **Connections (Q7):** upstream, it reads fields from M3D-C1 through FIO (KNOWN, above) and has been coupled with NIMROD (KNOWN: OSTI 2586907).
- **What it teaches about ORNL (Q8):** fusion codes at the lab plug into other institutions' big plasma codes instead of standing alone. [INFERRED] The project also restarted its main history in 2019 and kept the 2016 to 2018 work on an archive branch. [KNOWN: git log]
- **Student angle (Q9):** there's no CONTRIBUTING file, no good-first-issue labels, and 10 open issues and PRs. [KNOWN: tree, GitHub API, accessed 2026-10-24] To follow it you'd need modern Fortran, MPI and OpenMP or OpenACC, CMake, HDF5, and basic plasma physics. That's hard for a beginner, but the one-module-per-job layout is readable. [INFERRED]
- **Searched without result (Q10):** KORC's own sponsor and a KORC software record on OSTI or DOE CODE (DOE CODE search repeated 2026-12-22, no hits).

## Sweep 2 notes (fact-check pass, 2026-10-24)
- Verified on a fresh clone of ORNL-Fusion/KORC: MIT LICENSE "Copyright (c) 2021, Oak Ridge National Laboratory", last commit 2026-09-11 10:12 ET, 975 commits with the stated per-year counts, first commit 2019-07-22, the five tags, the three workflows and the stale `spack.yml` badge, README Spack and gcc 13.1 quick start, contributors 8 with anonymous and 5 accounts.
- Corrected: scope was called CORROBORATED on the LICENSE alone. Checked the OSTI records: 1870235 lists ORNL as research org and its abstract names KORC, so it's now the second source. 2586907 also names KORC.
- Corrected: the docs link loads over https (`https://ornl-fusion.github.io/KORC/`); the http form didn't respond.
