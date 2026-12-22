# Scouting: triage of 15 snapshot-present ORNL GitHub records in the lanes, 2026-11-21

Scope. Round 1 of the T6 queue, triage mode, one scout. The input is the 15 records under "Flag for the coordinator" in [2026-11-15-doecode-gap.md](2026-11-15-doecode-gap.md), no more and no fewer. Surfaces used on 2026-11-21: the local DOE CODE snapshot `discovery/snapshots/doecode-2026-11-11.json` (research org, sponsor, license, release date, DOI, `affiliation` field; no DOE CODE fetch); the GitHub REST API through `gh api` (`repos/<owner>/<repo>`, `repos/<owner>/<repo>/commits?per_page=1&sha=<default_branch>`, `repos/<owner>/<repo>/readme`, plus `git/trees/<sha>?recursive=1` for four repos and LICENSE contents for three); and two WebFetches of the Velocity docs site on github.io, which the Velocity README links to. Request count: 67 GitHub API calls and 2 WebFetches, 69 in all. That is over the ~45 bound. Fifteen calls were redundant, because my first loop called `repos/<r>` twice per repo to read the default branch. No code was cloned or run. No ORNL host was opened or guessed. The s3m-cli README names a gRPC endpoint and a portal; I didn't follow or record either one. One README has a personal contact email; I didn't record it. Dedupe: I grepped every record name in `discovery/catalog.csv`, `discovery/leads.csv`, `discovery/lanes.csv`, `projects/`, `cards/` and `lessons/engineering-patterns.md`. There were 0 hits, except "velocity", which only matched the physics word in four briefs. I also grepped mechanism terms (eBPF, systemd, biscuit, macaroon, mTLS, PAM, OpenID, differential privacy, MCP, protobuf, apptainer, podman, x509, Community ID, de-identification) to apply T4(a). The relevant prior hits are lead `privacy-jl` (DP training in Julia), lead `cert-validation-libs` (x509 checks), lead `gitlab-executor-podman`, and the MCP agent layer in `projects/flowcept.md`.

Attribution convention (RULES 13). A repo under the main `ORNL` org counts as owner. For side orgs (`olcf`, `PaNGalaxy`, `ornl-sava`, `ORNL-TechInt`) and personal accounts, I cite the DOE CODE research org, a UT-Battelle copyright line, or a README credit. Five snapshot records have `affiliation: unverified_search_hit` and an empty research org: 126373, 183272, 156362, 149859 and 70226. For those I rely on the repo owner (main ORNL org) or on repo-side credit.

## Candidate table

| id | name | url | surface | found_via | lanes | tier_guess | mechanism | attribution | public_material |
|---|---|---|---|---|---|---|---|---|---|
| systemd-snapshot | Systemd Snapshot | https://github.com/ORNL/Systemd_Snapshot | GitHub (ORNL org), DOE CODE 126373 | Flag table in 2026-11-15-doecode-gap.md; `gh api repos/ORNL/Systemd_Snapshot` | cybersecurity, linux-infra | deep | Parses every systemd unit file in an offline root filesystem into a directed multigraph (unit, alias, command, executable, library, strings), then maps boot dependencies from any target and diffs snapshots against a golden image | [KNOWN] main ORNL org repo; DOE CODE 126373 describes it as "a static analysis tool for Linux systems that use systemd" (research org field empty) | code, README tutorial, unit tests, DOE CODE record |
| certified | certified | https://github.com/ORNL/certified | GitHub (ORNL org), DOE CODE 145088 | same flag table; `gh api repos/ORNL/certified` | cybersecurity, software-engineering, ai-agents | deep | Python web-API auth: mTLS for both sides, scopes carried in x509 certificatePolicies and proven at handshake, and Biscuit datalog tokens for delegated authorization, with agent-framework examples (A2A, LangGraph, CrewAI, ADK) | [KNOWN] LICENSE "Copyright 2024 UT-Battelle LLC"; DOE CODE 145088 research org "Oak Ridge National Laboratory (ORNL)", sponsor ASCR | code, docs (readthedocs), tests, CI, DOE CODE DOI 10.11578/dc.20241002.2 |
| greggd | greggd eBPF gathering daemon | https://github.com/olcf/greggd | GitHub (olcf side org), DOE CODE 41061 | same flag table; `gh api repos/olcf/greggd` | linux-infra, cybersecurity | deep | Compiles and loads bcc eBPF programs from a YAML config that also declares each perf-output struct layout, unpacks the binary events, and streams them to a local socket for metric pipelines | [KNOWN] DOE CODE 41061 research org "Oak Ridge National Laboratory (ORNL), Oak Ridge, TN (United States)", DOI 10.11578/dc.20200807.3 | code (Go), configs, DOE CODE record |
| ebpf-communityid | eBPF Community ID Calculation | https://github.com/stefanmaerz/eBPF_communityID | GitHub (personal account), DOE CODE 45872 | same flag table; `gh api repos/stefanmaerz/eBPF_communityID` | cybersecurity, linux-infra | lead | Go Community ID flow hashing without the libpcap dependency, so host eBPF logs can be joined to network forensic logs | [KNOWN] DOE CODE 45872 research org "Oak Ridge National Laboratory (ORNL)"; README: "This is a fork of https://github.com/satta/gommunityid" | small code (22 KB), DOE CODE record |
| pkpass | PKPass PKI password manager | https://github.com/olcf/pkpass | GitHub (olcf side org), DOE CODE 5882 | same flag table; `gh api repos/olcf/pkpass` | cybersecurity, linux-infra | deep | Encrypts each shared secret separately to every recipient's x509/PIV certificate, validates recipient certs against a CA bundle, and stores the ciphertexts in a git repo that holds the history | [KNOWN] DOE CODE 5882 research org ORNL; description: "adopted internally by the NCCS systems administration staff" | code (Python), readthedocs, CI with CodeQL, PyPI and Homebrew packages, DOE CODE record |
| oidc-utils | OIDC Utils (PAM module and run-as-user) | https://github.com/PaNGalaxy/oidc-utils | GitHub (PaNGalaxy side org), DOE CODE 122349 | same flag table; `gh api repos/PaNGalaxy/oidc-utils` | cybersecurity, linux-infra | deep | PAM keyboard-interactive module that accepts an OIDC JWT split across several prompts (to fit PAM_MAX_RESP_SIZE), plus a setuid utility that verifies a token and switches to the token user's uid | [KNOWN] DOE CODE 122349 research org "Oak Ridge National Laboratory (ORNL), Oak Ridge, TN (United States)", DOI 10.11578/dc.20240215.1 | code (C, vendored cjwt), Dockerfiles, sshd/PAM configs, DOE CODE record |
| s3m-cli | s3m-cli (OLCF Secure Scientific Service Mesh client) | https://github.com/olcf/s3m-cli | GitHub (olcf side org), DOE CODE 183272 | same flag table; `gh api repos/olcf/s3m-cli` | ai-agents, software-engineering, linux-infra, cybersecurity | deep | Walks a protobuf descriptor set at startup and generates CLI subcommands, MCP tools and an OpenAPI spec from every non-streaming RPC, normally exposing only the RPCs the stored token's introspected scopes allow (it shows every RPC if introspection fails or with `--ignore-permissions`, and the gateway does the rejecting; corrected 2026-12-22) | [KNOWN] LICENSE-MIT "Copyright (c) 2026 UT-Battelle, LLC"; README: "programmatic access to HPC resources at the Oak Ridge Leadership Computing Facility" | code (Go, with tests), README, DOE CODE record |
| nv | nv Nessus vulnerability visualization | https://github.com/ornl-sava/nv | GitHub (ornl-sava side org), DOE CODE 2281 | same flag table; `gh api repos/ornl-sava/nv` | cybersecurity | lead | Browser treemap of Nessus scan results, with a drag-to-reorder hierarchy and histogram filters, sized and colored by CVSS, machine criticality or vulnerability count | [KNOWN] README "Copyright (c) UT-Battelle, LLC"; DOE CODE 2281 research org "Oak Ridge National Laboratory" | code (JavaScript, dormant since 2016), README, DOE CODE record |
| presto | PRESTO privacy recommendation and security optimization | https://github.com/ORNL/PRESTO | GitHub (ORNL org), DOE CODE 156362 | same flag table; `gh api repos/ORNL/PRESTO` | cybersecurity, ai-agents | deep | Runs Bayesian optimization over privacy mechanisms and their parameters on a given dataset, and ranks the top algorithms with confidence intervals and reliability and similarity scores | [KNOWN] main ORNL org repo; package name `ornl_presto`; README DOI badge 10.11578/dc.20261015.1 (LICENSE copyright names an individual, not UT-Battelle) | code, notebooks, CI (81% coverage badge), CITATION.cff, DOE CODE record |
| petina | PETINA privacy preservation algorithms | https://github.com/ORNL/PETINA | GitHub (ORNL org), DOE CODE 149859 | same flag table; `gh api repos/ORNL/PETINA` | cybersecurity, ai-agents | lead | General DP toolkit (Laplace, Gaussian, Renyi-Gaussian, exponential, pruning, adaptive clipping, unary encoding, Count Sketch) with federated MNIST examples using the Opacus accountant | [KNOWN] main ORNL org repo; README DOI badge 10.11578/dc.20250116.1 | code (Python), PyPI package, examples, DOE CODE record |
| privacy-algorithms-streaming | Privacy Algorithms for Streaming Data | https://github.com/OKotevska/PrivacyAlgorithms | GitHub (personal account), DOE CODE 70226 | same flag table; `gh api repos/OKotevska/PrivacyAlgorithms` | cybersecurity | pool | Local differential privacy for chunked streams (RAPPOR with Bloom filters and memoization, Count Sketch, Johnson-Lindenstrauss, k-anonymity, l-diversity, t-closeness), shown on smart-meter data | [KNOWN] README: "Research sponsored by the Laboratory Directed Research and Development Program of Oak Ridge National Laboratory" | notebooks (Python), README, DOE CODE record (no research org) |
| route-sanitizer | Route Sanitizer connected-vehicle de-identification | https://github.com/jmcarter9t/route-sanitizer | GitHub (personal account), DOE CODE 5339 | same flag table; `gh api repos/jmcarter9t/route-sanitizer` | cybersecurity | lead | Redacts the privacy-sensitive segments of connected-vehicle BSM trajectories (record suppression, with retained records unaltered) to meet open-data rules | [KNOWN] DOE CODE 5339 research org ORNL; description: "Route Sanitizer is ORNL's connected vehicle moving object database de-identification tool" | README only (repo 5 KB, no language detected), DOE CODE record |
| velocity | Velocity container build manager | https://github.com/olcf/velocity | GitHub (olcf side org), DOE CODE 182523 | same flag table; `gh api repos/olcf/velocity`; docs https://olcf.github.io/velocity/ (linked from README) | linux-infra, software-engineering | lead | Templates container build scripts (VTMP plus specs.yaml) once, then renders them for several systems, distros and backends (podman, apptainer) into hash-named build directories | [KNOWN] DOE CODE 182523 research org ORNL, sponsor ASCR ACT; docs footer "© Copyright 2026, OLCF" | code (Python), docs site, PyPI and Spack packages, CI, DOE CODE record |
| mcr-container-tools | MCR Container Tools | https://github.com/ORNL/mcr-container-tools | GitHub (ORNL org), DOE CODE 45620 | same flag table; `gh api repos/ORNL/mcr-container-tools` | linux-infra | lead | Docker image for running MATLAB Compiler Runtime binaries on CentOS 7, plus scripts that work out the shared-object dependencies MathWorks doesn't document | [KNOWN] README: "developed at Oak Ridge National Laboratory (ORNL)"; main ORNL org repo | small code (6 KB, two commits), DOE CODE record |
| ddntool-v2 | DDNTool_v2 DDN SFA controller monitor | https://github.com/ORNL-TechInt/DDNTool_v2 | GitHub (ORNL-TechInt side org), DOE CODE 3957 | same flag table; `gh api repos/ORNL-TechInt/DDNTool_v2` | linux-infra | lead | Polls many DDN SFA disk controllers at once through DDN's client library, collates performance stats, and writes them to MySQL or InfluxDB | [KNOWN] README: "supported by the Oak Ridge Leadership Computing Facility at the Oak Ridge National Laboratory"; DOE CODE 3957 research org ORNL | code (Python, needs proprietary DDN library), README, DOE CODE record |

15 candidates, 0 updates. None of the 15 had a prior catalog, lanes or leads row.

## Per-record detail

All GitHub values were fetched 2026-11-21. "Size" is the GitHub API `size` field (KB, includes history and assets). The DOE CODE values come from the local snapshot.

### 1. systemd-snapshot (DOE CODE 126373)
- Problem: forensic and hardening analysis of systemd boot on a system that won't boot, or on an unpacked firmware image, where `systemctl` is unavailable.
- Mechanism: an offline parser turns all system unit paths into a JSON "master struct". A dependency map follows explicit and implicit dependencies, forward and backward, from `default.target` or any unit. An optional networkx directed multigraph links units to the commands, executables, libraries and strings they reference. A diff mode compares two snapshots for threat hunting or firmware evolution. [KNOWN: README]
- License as stated: DOE CODE "GNU General Public License v3.0"; GitHub reports no license, and the default-branch tree has no LICENSE file [KNOWN: tree listing]. Archived: false.
- HEAD: `1772980afc6f111eb68ea8e25f2fde1cd65066df`, 2025-08-25T18:42:08Z ("adding new unit file options and handling permissions errors"). Created 2024-04-26. Size 641 KB. Python; 16 files, about 290 KB, including `systemd_mapping.py`, `element.py` and two unit-test modules.
- Org unit: UNKNOWN.
- T4: **pass**. Atlas has no systemd or boot-graph analysis (grep hit only a service file in post-processing-agent). Offline unit-graph forensics with golden-image diff and SBOM use is unusual and directly useful, and about 290 KB of Python with tests can be taken apart.
- Unknowns: the license conflict (DOE CODE says GPL-3.0, the repo has no LICENSE file); how implicit dependencies (DefaultDependencies, socket and path activation) are modelled versus real systemd semantics; whether drop-in and `/etc` override precedence is handled.

### 2. certified (DOE CODE 145088)
- Problem: "How do I know who originated an API request -- what organization they come from" (README), and how a client can obtain, manage and send credentials to many services.
- Mechanism: mutual TLS both ways. Scopes (for example admin) travel in the client certificate's `certificatePolicies` and are proven at handshake. Delegation uses Biscuit datalog tokens, not certificates. A prescribed key-file layout serves as service naming. Servers can act as clients for callbacks. The examples wrap A2A, LangGraph, CrewAI and Google ADK agents. Portions are derived from python-trio/trustme. [KNOWN: README, tree]
- License: BSD-3-Clause (LICENSE "Copyright 2024 UT-Battelle LLC"), MIT for the trustme-derived parts. Archived: false.
- HEAD: `d434d9da36031b1024a6b622357583f636d47d23`, 2026-07-05T01:10:16Z. Created 2024-09-27. Size 546 KB. Python package of about 20 modules (`ca.py`, `cert.py`, `certified.py`, `encode.py`, `verify.py` and others), tests including `test_biscuit_bridge.py`, CI, codecov, readthedocs.
- Org unit: UNKNOWN (sponsor ASCR per DOE CODE).
- T4: **pass**. Atlas has x509 validation only (lead cert-validation-libs) and nothing on mTLS scopes or capability tokens. Handshake-time scope proof plus datalog delegation, applied to agent-to-agent calls, is unusual and very relevant to cyber and agents. The code is a modest, tested Python package.
- Unknowns: how scope policy OIDs are checked against server policy (code not read); revocation and rotation (the README roadmap lists these as unfinished); whether any ORNL service uses it (the README lists microservices in other accounts) [UNKNOWN].

### 3. greggd (DOE CODE 41061)
- Problem: eBPF tooling "is not mature and is difficult to use" at HPC scale or with existing metric stacks (DOE CODE description).
- Mechanism: a YAML config names the C source, the kprobe/kretprobe attach points and each `BPF_PERF_OUTPUT` struct's field layout. The daemon compiles and loads the programs via gobpf/bcc, unpacks the binary records with that layout, and writes them to a local socket. Its sensors are opensnoop, execsnoop, biolatency and tcplife. [KNOWN: README]
- License: Apache-2.0. Archived: false.
- HEAD: `d042c5844fe48f955e1a71399baad72bf23eda70`, 2024-12-18T17:55:15Z (a dependabot merge); last push 2025-03-20. Created 2020-05-26. Size 157 KB. Go.
- Org unit: the repo is in the `olcf` org. No README or DOE CODE line names a division, so OLCF is [INFERRED].
- T4: **pass, narrow**. eBPF is absent from Atlas, and a declarative struct-layout schema is a clean, transferable pattern for host sensors used in security telemetry. It isn't unique, since similar outside exporters exist [INFERRED, not checked]. 157 KB of Go is readable, but running it needs a bcc-capable kernel.
- Unknowns: whether the 2.0 CO-RE/compiled-bytecode plan happened; deployment scale on OLCF systems [UNKNOWN; don't speculate about infrastructure]; how output is consumed downstream.

### 4. ebpf-communityid (DOE CODE 45872)
- Problem: joining host-side monitoring logs to network forensic logs on HPC systems without libpcap installed everywhere.
- Mechanism: a fork of satta/gommunityid (the public Community ID flow-hash standard) with the pcap dependency removed. [KNOWN: README]
- License: GPL-3.0. Archived: false.
- HEAD: `63082772c7a7fed62912ec47c47d1c160cb6b5c6`, 2020-07-23T14:03:30Z. Size 22 KB. Go.
- Org unit: UNKNOWN.
- T4: **fail**. The mechanism is a public standard, already implemented upstream, and the ORNL change is a dependency removal. It's worth keeping as a lead next to greggd (the host-to-network join idea).
- Unknowns: whether greggd or another ORNL tool consumes it; whether the hash output matches upstream test vectors; the size of the diff from upstream.

### 5. pkpass (DOE CODE 5882)
- Problem: sysadmins on shared on-call rotations need shared secrets, and DOE's PIV rollout supplied per-person certificates and keys (DOE CODE description).
- Mechanism: each password is encrypted once per recipient with that recipient's x509 certificate. Recipient certs come from a trusted, git-managed cert repo and are validated against a configured CA bundle. Ciphertexts live in a git "password database", which supplies history and distributed backup. Users decrypt with their PIV/smartcard. [KNOWN: README]
- License: GPL-3.0-or-later (LICENSE.md, "Copyright (C) 2017 UT-Battelle, LLC", read 2026-12-22). GitHub shows NOASSERTION and DOE CODE says "Other". Archived: false.
- HEAD: `eafef3886d576964dcc5f817dcf4b9027fa04173`, 2026-05-11T18:10:45Z; last push 2026-08-04. Created 2017-10-09. Size 6,844 KB. Python, 17 stars, CodeQL and unit-test CI, readthedocs, `pip install pkpass-olcf`, Homebrew tap.
- Org unit: NCCS sysadmin staff are named as adopters [KNOWN: DOE CODE description]; NCCS as owner is [INFERRED].
- T4: **pass, narrow**. Atlas has no secrets-management or smartcard work. Per-recipient envelope encryption with CA-validated recipients and git as the audit log is a reusable ops-security design, and eight years of maintained code are public. It's less novel than certified or Systemd_Snapshot.
- Unknowns: how password "hierarchies" map to recipient groups; how removing a recipient triggers re-encryption or rotation.

### 6. oidc-utils (DOE CODE 122349)
- Problem: SSH login and delegated command execution on servers using OIDC tokens instead of keys or passwords.
- Mechanism: a PAM keyboard-interactive module that takes the JWT over several prompts, because tokens can exceed `PAM_MAX_RESP_SIZE`. A setuid `run_as_user` utility verifies a token, extracts the username, looks up the uid and switches to it before executing. A 2FA sshd variant is included. [KNOWN: README, tree]
- License: MIT. Archived: false.
- HEAD: `d859dccf3d052eb697f7f5a1ff415435ee99cc58`, 2025-08-08T21:06:08Z ("add user groups"); last push 2026-11-11. Created 2024-02-15. Size 123 KB. C. About 20 KB of project C (`oidc-pam.c`, `auth.c`, `run_as_user.c`, `config.c`) plus vendored cjwt/cJSON, CMake, Ubuntu and openSUSE Dockerfiles, and `.gitlab-ci.yml`.
- Org unit: UNKNOWN. The PaNGalaxy org name suggests photon-and-neutron Galaxy work [INFERRED, weak].
- T4: **pass**. There's no PAM or OIDC work in Atlas. The code is small and self-contained, and it's a security-critical setuid and PAM boundary, which makes it an ideal read-and-review target. The split-prompt token transport is an unusual workaround.
- Unknowns: which claims and audience checks the token validation enforces (code not read); where the GitLab CI upstream lives (`.gitlab-ci.yml` present, host not shown); whether the setuid path restricts which uids can be assumed.

### 7. s3m-cli (DOE CODE 183272)
- Problem: scripted and agent access to OLCF facility APIs (Slurm, storage) without hand-writing a client for every RPC.
- Mechanism: at startup the CLI walks a protobuf descriptor set from olcf/s3m-apis and turns every non-streaming RPC into a subcommand with `field=value` and `@file` arguments. The same reflection serves MCP tools (stdio or HTTP) and an OpenAPI spec. Token introspection learns the project, enclave and scopes, and normally only RPCs the token can access are exposed. If introspection can't reach S3M, or with `--ignore-permissions`, every RPC is shown and the gateway rejects what the token isn't authorized for (corrected 2026-12-22). A shared-deployment mode takes per-request Authorization headers, with a token cache. [KNOWN: README, tree]
- License: Apache-2.0 or MIT, at the user's choice (LICENSE-MIT "Copyright (c) 2026 UT-Battelle, LLC"). Archived: false.
- HEAD: `8017e712a9dc97da283e3e79b80165443f200726`, 2026-09-30T13:23:04Z ("bump version to 0.2.0"); last push 2026-10-19. Created 2026-04-10. Size 3,983 KB. Go, with paired `_test.go` files for auth, exec, server, tokencache and storage.
- Org unit: OLCF [KNOWN: README names the S3M service at the Oak Ridge Leadership Computing Facility].
- T4: **pass**. Atlas has MCP only as an agent folder inside flowcept. Descriptor-driven generation of CLI, MCP and OpenAPI surfaces, with scope-filtered tool exposure, is unusual and directly useful for agent security and SWE. The Go code is well tested and can be read offline. Exercising it against the live service needs a facility token and is out of bounds.
- Unknowns: how the gateway enforces scopes (the README says it rejects unauthorized calls, but that code isn't in this repo); how tool descriptions for agents are derived from proto comments; the release status of OIDC login ("coming soon").

### 8. nv (DOE CODE 2281)
- Problem: making sense of large Nessus scan outputs across a network.
- Mechanism: a zoomable treemap, with an editable drag-and-drop hierarchy, histogram filters and a Nessus info pane. [KNOWN: README]
- License: MIT per README (GitHub NOASSERTION). Archived: false.
- HEAD: `8cbf2a775f3c35accff96fe30217e9afff65410e`, 2016-01-25T16:08:31Z. Created 2012-10-19. Size 33,366 KB. JavaScript, 31 stars.
- Org unit: UNKNOWN (ornl-sava org; sibling of lead gopcap).
- T4: **fail**. The mechanism is a conventional visualization and isn't unusual; it's dormant for ten years. Keep it as a lead in the ornl-sava family.
- Unknowns: any paper behind the "machine criticality" attribute; the relationship to other ornl-sava tools; whether the public demo page still works (not opened).

### 9. presto (DOE CODE 156362)
- Problem: picking a DP mechanism and epsilon takes expertise and trial and error.
- Mechanism: Bayesian optimization (bayesian-optimization, GPyTorch) over candidate privacy mechanisms and parameters for a given dataset. It scores utility, similarity and reliability, and returns the top three with confidence intervals. It integrates with Opacus for ML settings. [KNOWN: README]
- License: MIT (LICENSE copyright names an individual author). Archived: false.
- HEAD: `54fe03f74e11bcd6f588fb60b4d6d29f5d275a35`, 2026-10-15T16:07:17Z. The repo was created 2026-10-13, so the public history is two days long. Size 10,953 KB. Jupyter Notebook dominant, Python package `ornl_presto`, CI, CITATION.cff, JOSS "submitted" badge.
- Org unit: UNKNOWN.
- T4: **pass, narrow**. DP itself is in Atlas (lead privacy-jl), but automated mechanism selection with uncertainty is not. It's useful for privacy engineering. Public code exists, but the short history means it was imported from elsewhere [INFERRED].
- Unknowns: whether the reliability score has a formal DP-accounting basis or is empirical; the PETINA relationship (not stated in the README); the JOSS review outcome.

### 10. petina (DOE CODE 149859)
- Problem: a single toolkit for applying DP to numeric, categorical and ML-gradient data.
- Mechanism: standard DP mechanisms plus clipping, pruning, unary encoding and Count Sketch compression, with federated MNIST examples using the Opacus GDP accountant. [KNOWN: README]
- License: MIT. Archived: false.
- HEAD: `d73204a267a644aedaf587f02944b7756cb3f19d`, 2026-10-13T12:52:37Z. Created 2025-04-07. Size 193,750 KB (likely datasets or assets [INFERRED]). Python, PyPI `PETINA`.
- Org unit: UNKNOWN.
- T4: **fail**. These are well-known mechanisms that overlap privacy-jl. Count Sketch plus DP in federated learning is the only part worth a lead card.
- Unknowns: the PRESTO link; what is in the 190 MB; whether the Count Sketch DP accounting is proven or heuristic.

### 11. privacy-algorithms-streaming (DOE CODE 70226)
- Problem: local DP for data arriving in chunks, such as smart-meter readings.
- Mechanism: a notebook collection of RAPPOR variants, sketch and JL methods, distribution-based perturbation and k-anonymity family methods, evaluated by relative error and privacy spending. [KNOWN: README for the methods, DOE CODE 70226 description for the evaluation]
- License: MIT. Archived: false.
- HEAD: `10ad09bc816fd7005129ed049b2013fd539c80de`, 2024-03-17T01:03:31Z. Size 88,513 KB. Jupyter Notebook. It's a personal account, credited through the README's ORNL LDRD acknowledgement.
- Org unit: UNKNOWN.
- T4: **fail**. These are textbook algorithms in notebooks, so there's no unusual mechanism. Pool.
- Unknowns: the dataset source; whether privacy spending is tracked across chunks correctly; the relation to PETINA and PRESTO (same research theme [INFERRED]).

### 12. route-sanitizer (DOE CODE 5339)
- Problem: publishing connected-vehicle trajectory databases without exposing sensitive locations.
- Mechanism: suppressing segments that look private, without altering kept records (DOE CODE description). The algorithm itself isn't in the repo. [KNOWN: DOE CODE 5339 description; tree listing, 2026-12-22: only LICENSE and README.md]
- License: Apache-2.0. Archived: false.
- HEAD: `42938046883af25a9abbc850a11ed159bcf6f3e5`, 2017-04-07T14:31:00Z. Size 5 KB, no language detected, and the README is the only substantive content [KNOWN: tree listing, 2026-12-22].
- Org unit: UNKNOWN. The README calls it a USDOT JPO connected-vehicle data project.
- T4: **fail**. There's no public code to take apart.
- Unknowns: where the code lives (a USDOT JPO repository is plausible [INFERRED], not searched); a paper describing the "custom techniques".

### 13. velocity (DOE CODE 182523)
- Problem: maintaining container build scripts across many systems, distros and backends without copying and editing each script.
- Mechanism: VTMP templates plus specs.yaml. After selecting and ordering the images, it creates `<name>-<version>-<hash>` build directories and copies files. It renders the template to `script`, prepends any prolog to make `build`, runs it and writes `log`, then produces a `.sif` named by the hash. [KNOWN: docs build page] We looked for how images are selected and ordered and did not find it on that page [UNKNOWN from the docs]. The code answers part of it: `src/velocity/_graph.py` at the HEAD below holds a dependency graph with version constraints and a `solve_build` step [KNOWN: file read 2026-12-22].
- License: MIT. Archived: false.
- HEAD (default branch `develop`): `9adba4307bf3434d7e8dc68a21eae918aeddada3`, 2026-09-29T12:39:20Z ("Moved to hatchling."). Created 2024-08-16. Size 3,207 KB. Python, PyPI `olcf-velocity`, Spack `py-olcf-velocity`, four CI workflows.
- Org unit: OLCF [KNOWN: docs footer "© Copyright 2026, OLCF"].
- T4: **fail for now**. Two fetches didn't show anything unusual beyond templated multi-backend builds. It's close to the existing gitlab-executor-podman lead and to catalog smithy. Re-test if the selection logic turns out to be constraint solving. (It is; the later re-test is in the velocity row of [leads.csv](../leads.csv), which keeps it at tier lead.)
- Unknowns: whether the hash is a cache key that skips rebuilds; how backend differences are abstracted.

### 14. mcr-container-tools (DOE CODE 45620)
- Problem: the MATLAB Runtime's Linux shared-library dependencies are undocumented, so containers break across MCR versions.
- Mechanism: a CentOS 7 Docker image for R2016a MCR, plus `util` scripts that work out shared-object dependencies so the image can be rebuilt for other versions. `util/discoverDeps.sh` does this statically, by reading each binary's needed libraries with `readelf -d`. [KNOWN: README; script read 2026-12-22]
- License: MIT. Archived: false.
- HEAD: `03ccf6dd5542e603dda86ca70e7b96a785adbde8`, 2018-04-20T15:42:51Z ("initial commit"). Size 6 KB. Shell.
- Org unit: UNKNOWN.
- T4: **fail**. It's small and old, and ldd-style dependency discovery is common.
- Unknowns: whether newer MCR versions were ever supported; which ORNL project used it.

### 15. ddntool-v2 (DOE CODE 3957)
- Problem: the vendor's monitoring didn't scale to all controllers behind OLCF's Atlas 1 and 2 file systems (DOE CODE description).
- Mechanism: the tool monitors many DDN SFA controllers at the same time through DDN's client library, collates stats and writes them to MySQL or InfluxDB. [KNOWN: README] It starts a separate process for each controller. [KNOWN: `src/DDNTool.py`, read 2026-12-22; an earlier version of this line said one process polls them all]
- License: "UT-Battelle Permissive Open Source License" per README (GitHub NOASSERTION). Archived: false.
- HEAD: `7cb5d7f795741c8114693f941a375bbc96833ea3`, 2018-08-17T14:52:08Z. Created 2013-04-26. Size 280 KB. Python.
- Org unit: OLCF [INFERRED: the README says the work was supported by the Oak Ridge Leadership Computing Facility, not that OLCF owns it].
- T4: **fail**. It's a straightforward poller that depends on a proprietary library, so it can't be run or meaningfully taken apart for cyber or SWE.
- Unknowns: the successor tool after Atlas retired; the license text (License.pdf not read).

## Empty or failed searches (for verification/not-found.md)

| date | project | query | where | note |
|---|---|---|---|---|
| 2026-11-21 | systemd-snapshot | LICENSE file in default-branch tree (`gh api repos/ORNL/Systemd_Snapshot/git/trees/1772980a...?recursive=1`) | GitHub API | No LICENSE file; GitHub license null. DOE CODE 126373 states GPL-3.0. Conflict unresolved |
| 2026-11-21 | route-sanitizer | source code in https://github.com/jmcarter9t/route-sanitizer | GitHub API (`repos/...`, README) | Repo is 5 KB, with no detected language and only a README; the algorithm code isn't public there. No other location searched |
| 2026-11-21 | velocity | image selection and ordering logic on https://olcf.github.io/velocity/reference/build.html | WebFetch | The page states selection and ordering happen before Setup but doesn't describe them |
| 2026-11-21 | pkpass | license terms (GitHub NOASSERTION, DOE CODE "Other") | GitHub API repo metadata | LICENSE text not fetched that day, to stay near the bound. Read on 2026-12-22: GPL-3.0-or-later |
| 2026-11-21 | (5 records) research org in DOE CODE snapshot | `research_organizations` for 126373, 183272, 156362, 149859, 70226 | local snapshot doecode-2026-11-11.json | Empty, `affiliation: unverified_search_hit`. Attribution rests on repo-side evidence instead |
| 2026-11-21 | presto | UT-Battelle copyright line | `gh api repos/ORNL/PRESTO/contents/LICENSE` | LICENSE copyright names an individual author, not UT-Battelle; ORNL attribution rests on the main ORNL org and the `ornl_presto` package |

## Top 3 for deeper study

1. **s3m-cli.** One descriptor-reflection pass generates a CLI, an MCP server and an OpenAPI spec, and the tool list is filtered by the caller's token scopes. That's the most current agent-security mechanism in this set and the first real MCP gateway in Atlas. The Go code has paired tests and can be read and unit-tested offline without touching the facility service. A builder learns how to give agents a scope-limited, schema-generated tool surface rather than hand-written tools, and where client-side filtering stops being a security boundary.
2. **certified.** It puts authorization scopes in certificate policies proven at the TLS handshake and uses Biscuit datalog tokens for delegation, with worked examples on four agent frameworks. It's a small, tested BSD package that runs locally with self-made CAs, so an experiment is cheap: stand up two services and an agent, and test scope escalation and delegation attenuation. A builder learns mTLS plus capability-token design for service and agent meshes.
3. **systemd-snapshot.** Offline systemd boot-graph forensics works on a mounted image or firmware rootfs and has golden-image diffs. That fills Atlas's Linux-forensics gap. It's about 290 KB of Python with unit tests and runs on any extracted rootfs, such as a container image or a VM disk, without touching a live system. A builder learns how to model systemd's dependency semantics as a graph and use diffs for persistence hunting. The unresolved license conflict should be noted before any code is quoted.

Runners-up: oidc-utils is a small setuid and PAM security boundary, an ideal code-review study, and pkpass is a mature design for PIV envelope encryption with git history.
