# T2: How big and how in-lane is each known backlog?

Ticket T2 of the [Atlas expansion map](../atlas-expansion-map.md). Written 2026-11-21. Sizing only: no item was triaged, opened or researched. All counts are from local files except the Security and Defense page count, which came from following the pagination links that the public listing shows (two fetches, recorded below).

## How the estimates were made

- **Counts** come from `discovery/leads.csv`, `discovery/catalog.csv`, `discovery/snapshots/doecode-2026-11-11.json`, `discovery/snapshots/software-2026-11-11.json`, the round-2 scout reports and the handoff in `docs/portfolio-expansion-2026-11-10/verification.md`. Each is [KNOWN] from that file unless tagged otherwise.
- **In-lane estimates** are [INFERRED]. For leads they use the `lanes` column the scouts already assigned. For snapshot records they come from a case-insensitive regex over name plus description (plus topics for GitHub repositories), with four lane patterns:
  - cyber: cyber, secur, intrusion, malware, attack, vulnerab, threat, forensic, privacy, encrypt, crypto, authenticat, adversar, firmware, spoof, tamper, attestation, pcap, packet, IDS, steganog, password, certificate, x509, oidc, anomaly detect
  - SWE: software engineering, unit test, test suite, regression test, continuous integration, CI, devops, compiler, static analysis, debugg, profil, build system, package manag, refactor, verification and validation, correctness, code generat, performance portab
  - AI/agents: machine learning, neural, deep learning, LLM, language model, agent, reinforcement, artificial intelligence, AI, transformer, graph neural, generative
  - Linux/infra: linux, HPC, cluster(s), file system, data storage, storage system, I/O, container, kubernetes, docker, scheduler, slurm, MPI, monitoring, kernel, eBPF, systemd, supercomput, cloud, workflow manag, burst buffer, network traffic/flow/monitor, computer network
- **Unusual estimates** are [INFERRED] and weaker still. They count records that match a short list of uncommon-mechanism terms: quantum, steganog, side-channel, firmware, emulat, spoof, GNSS, CAN bus, controller area network, vehicle, satellite, binary, reverse engineer, physics-informed, digital twin, attestation, deception, honeypot, fuzz, eBPF, systemd, covert, RF, radio, SDR, zero-day, provenance, self-healing, formal verification, symbolic. This is a proxy for "worth a second look", not a judgment that a project is unusual. The matching script was run in the session scratchpad, not added to the repo.
- **Triage cost** is [INFERRED] from what the round-2 scouts actually spent. Scout C used about 47 requests for 16 record GETs plus follow-ups and produced 13 candidate rows, which works out to roughly 3 to 4 fetches per item triaged to a lead row. The round-2 referee checked 12 leads in one pass. "Fetches" means web or API requests; "local" means only files already in the repo.

## Summary table

| # | Backlog | Size | In-lane estimate | Unusual estimate | Triage cost (rough) |
|---|---|---|---|---|---|
| 1 | Open candidate leads, tier `deep` | 15 | 15 of 15 (scout-assigned: cyber 10, SWE 6, infra 6, AI 2) | 3 by keyword | Deciding promote or reject: about 3 fetches each, so about 45 fetches. A full deep round is one round per lead. |
| 2 | Open candidate leads, tier `lead` | 39 | 39 of 39 (cyber 30, AI 12, SWE 9, infra 9) | 15 by keyword | Most are thin (listing, news or closed-source record). Deciding tier: about 2 to 3 fetches each, so about 80 to 120 fetches, about one scout plus referee round. |
| 3 | Open candidate leads, tier `pool` | 1 (`si-grid`) | 1 (cyber) | 0 | Under 5 fetches |
| 4 | 15 untriaged snapshot ORNL GitHub records (Scout C flag) | 15, all `OS` type, all in the DOE CODE snapshot, none referenced in catalog or leads | 15 of 15 (keyword: cyber 12, infra 8, SWE 3; matches the scout's own lane guesses) | 4 by keyword (Systemd_Snapshot, greggd, eBPF_communityID, route-sanitizer) | GitHub API metadata plus README: 2 to 3 fetches each, so about 30 to 45 fetches. One bounded scout pass plus a referee spot check. Cheapest in-lane, runnable backlog on the list. |
| 5 | DOE CODE site-ownership gap (ORNL site-owned, absent from snapshot) | 111 | Cyber: 13 hits, all already handled, 0 new (Scout C). Other lanes: 3 new candidates already in leads (Spectral, PCircle, ml_model_embedder). Full SWE/AI/infra count UNKNOWN. | UNKNOWN | The raw 563-record pull is not in the repo, so a re-pull is needed first (6 API pages). After that a local keyword pass costs nothing more, and opening the in-lane remainder costs about 2 fetches each. Estimated 6 plus 20 to 40 fetches. Low yield expected. |
| 6 | Closed-source / no-repo ORNL DOE CODE records (site-owned, CS 50 plus ON 21) | 71 | About 15 [INFERRED: the 22% keyword in-lane rate of the snapshot proxy below, applied to 71]. 9 are already lead or catalog rows. | About 6 [INFERRED: 8 of 93 rate in the proxy] | Descriptions are one API page away. Cyber subset was reviewed by Scout C. For the rest, an OSTI paper search for each in-lane record costs about 2 to 3 fetches, so about 20 to 40 fetches. |
| 7 | ORNL Security and Defense technology listings, unread | 132 listings on 11 public pages (153 total, pages 1 and 13 read) | About 10 to 25 [INFERRED: 2 to 3 of the 21 titles seen on pages 1 and 13 are cyber; many listings are nuclear, materials or physical security] | Many by title, low confidence | 11 page fetches to read all titles. Then 1 fetch per in-lane listing opened, so about 11 plus 10 to 25 fetches. Listings are thin (often one sentence), so most leads land at tier `lead`. |
| 8 | Whole DOE CODE snapshot, records not referenced in catalog or leads (superset of 4 and most of 6) | 487 of 544 (392 with an ORNL research organization) | 188 of 487 by keyword (infra 91, AI 69, SWE 43, cyber 27; one record can match several). For the ORNL-org subset: 141 of 392. | 59 of 487 | First pass is local and free (descriptions are in the snapshot). Then about 2 fetches per in-lane record, about 300 to 400 fetches. Several rounds. Records include versions of the same project, so the unique count is lower [INFERRED]. |
| 9 | Software (GitHub) snapshot repositories not in catalog, non-fork | 614 of 741 unique repositories (1,177 observations) | 81 by keyword (infra 43, AI 19, SWE 18, cyber 9). Undercounted, because many repos have empty descriptions [INFERRED]. | 22 | First pass is local. README fetches for in-lane or undescribed repos, about 100 to 200 fetches. Spread across 19 orgs (ORNL 149, olcf 113, ORNL-Fusion 87, neutrons 68 and others). |
| 10 | Small named follow-ups | 4 items | All in lane | 2 (windowed CAN detector, graph-ML CAN paper) | Each one is a single fetch to a single round. See below. |

## Notes on each backlog

### 1 to 3. Open candidate rows in `discovery/leads.csv`

[KNOWN] The file has 68 rows: 55 `candidate`, 6 `rejected`, 3 `out-of-scope`, 2 `out-of-lane`, 2 `promoted`. The handoff's "56 candidates (15 deep, 40 lead, 1 pool)" predates the promotion of `can-signal-clustering-masquerade`, so the current count is 15 deep, 39 lead and 1 pool. By first-matching `surface` keyword, the 55 candidates break down as DOE CODE 21, OSTI or arXiv paper 11, other ornl.gov pages 11, artifact repository 5, technology listing 5 and sponsor page 2. Scouts assigned every candidate to at least one lane, so "in lane" here is the scouts' judgment, not a fresh one. Deep-tier rows with runnable public code (for example `init-analysis`, `mercury-pcap`, `etherip`, `gitlab-executor-podman`, `dtlmod`, `pcircle`, `stucco`) each cost a full round to finish under AGENTS.md [INFERRED]. Data-only deep rows (`road-can-dataset`, `oakbat`, `msu-ornl-power-system-attack-datasets`) need the owner's OK before any large download, according to the handoff flags.

### 4. The 15 untriaged snapshot GitHub records

[KNOWN] All 15 code_ids named in the Scout C flag table (126373, 145088, 41061, 45872, 5882, 122349, 183272, 2281, 156362, 149859, 70226, 5339, 182523, 45620, 3957) are in the DOE CODE snapshot as `OS` records with GitHub `repository_url`s. None of their code_ids or repository paths appear in `catalog.csv` or `leads.csv`. One caveat: the transfer-artifacts report calls PRESTO "already in catalog" (in its Zenodo note), but a grep of `catalog.csv` for "presto" returns nothing. So the count stays 15, and that phrase in the report probably means the snapshot [INFERRED]. These are on GitHub, so each can reach a run-and-test deep dive. That makes them the best in-lane value per fetch on this list [INFERRED, matching the Scout C and handoff remark].

### 5. The 111-record DOE CODE gap

[KNOWN from Scout C] By host: github.com 87, code.ornl.gov 14, none 7, gitlab.com 1, huggingface.co 1, gitlab.osti.gov 1. The cyber keyword scan found 13 hits, all already leads, round-1 rejections or false positives. Three SWE or infra records became leads. The gap records are, by definition, missing from the local snapshot, and the raw pull was kept only in a past session scratchpad. That means no local file supports a non-cyber lane count [INFERRED]. The handoff and Scout C both judge the gap low-yield for cyber [INFERRED by them].

### 6. The 71 closed-source / no-repo records

[KNOWN from Scout C] The 563 site-owned records split into 492 OS, 50 CS and 21 ON, and `repository_link` is "none" for 71. These are the same 71 only if every CS and ON record lacks a repo link [INFERRED; not verified]. The local snapshot uses a different query (all-fields "Oak Ridge National Laboratory"), so it can't reproduce the exact 71. As a proxy, the snapshot holds 98 CS or ON records, 93 of them with an ORNL research organization and none with a repository URL. By keyword, 20 of those 93 are in lane (cyber 8, infra 7, AI 5, SWE 5) and 8 look unusual. 10 of the 93 are already referenced by code_id in catalog or leads (corrected 2026-12-22 from 11; code 12466 had only matched inside the longer code 124660). Leads already drawn from this pool: `amigo`, `d2u-user-emulator`, `sansr`, `stucco`, `immutable-web-analytics`, `swtools`, `openshmem-analyzer`, `checkmk-ornl`, plus the promoted `can-signal-clustering-masquerade`. Closed code caps depth at artifact study or rebuild, so each in-lane item is a lead, not a run-and-test deep dive [INFERRED].

### 7. Security and Defense technology listings

[KNOWN, fetched 2026-11-21] https://www.ornl.gov/technologies/?q_filter%5Bmarket_category%5D%5B0%5D=240 shows "153 results for Security and Defense". Page 1 holds 12 listings, and its pagination shows 1, 2, …, 13 and a next link. Following the shown link to page 13 (https://www.ornl.gov/technologies//page/13?q_filter%5Bmarket_category%5D%5B0%5D=240) gives 9 listings, with no page above 13 and no next link. 12 × 12 + 9 = 153, so there are **13 pages, not the "about 16" recorded in the transfer-artifacts report and the handoff**. 11 pages (2 to 12, 132 listings) are unread. No other path was tried. Lane signal from the 21 titles seen [INFERRED, title only]: page 13 has two cyber titles (a security-econometrics system and a quantum-mechanical intrusion detection system), and page 1 has none that are clearly cyber. Many titles are nuclear detection, materials or physical tamper seals. The page is ordered newest first by reference number [INFERRED from page 13 holding the 2005 to 2009 references], so older pages may carry older cyber inventions with little public material. Six existing leads already came from or cite this listing family (`vehicle-attack-analysis-framework`, `cyber-grid-guard`, `rf-private-cell-audit`, `rt-time-attestation`, `quantum-classical-security-engine`, the in-situ IDS note on `orca-avd`). They need dedupe during any pass.

### 8 and 9. The two snapshots as wider backlogs

The handoff's coordinator decision makes snapshot records "untriaged raw metadata, not recorded work", so the whole remainder of each snapshot counts as a backlog. These are supersets: backlog 4 and most of backlog 6 sit inside backlog 8. The DOE CODE snapshot also counts versions separately (its own limitation field says "versions are not unique projects"). The GitHub snapshot holds 1,177 observations of 741 unique repositories, 80 of them forks and 33 archived. Its descriptions are often empty, so keyword lane counts there are a floor. Matching to the catalog was by `github.com/<owner>/<repo>` string. Repositories listed in the catalog under another URL form would be miscounted as untracked [INFERRED small effect].

### 10. Small named follow-ups

- DOE CODE 141444, the windowed follow-up to the CAN signal-clustering detector (MIT, pinned `695a24e`, cloned read-only in `.cache/src/`). The handoff names it as the next bounded question. Cost: one rebuild or experiment round.
- OSTI 3009491 (IEEE TIFS 2025, graph ML for CAN masquerades, ORNL research org). Scout C notes it is "not in leads". Cost: 1 to 2 fetches to row it.
- Security artifact-badge pages (ACSAC, NDSS, USENIX). Scout D found that affiliation isn't indexed, so it would take per-paper title checks against ORNL cyber papers. Unsized [UNKNOWN].
- Claimed external Cyberwheel artifacts. The handoff says that needs permission to inspect outside this repo. Not sized.

## Uncertainties

- The exact 111 and 71 sets can't be rebuilt from local files. Their in-lane numbers beyond the scout's cyber review are proxies from a different query.
- Keyword lane matching has known noise. "Agent" catches building-control agents, "monitoring" catches environmental monitoring, "privacy" and "attack" catch non-cyber uses, and "vehicle" counts as unusual even for ordinary transport work. Tightening the infra pattern (removing bare "network", "cluster" and "storage") cut the DOE CODE in-lane count from 206 to 188. Treat every snapshot figure as plus or minus 25% [INFERRED].
- The "unusual" proxy is the weakest number here. It measures uncommon vocabulary, not uncommon mechanisms. T4 owns the real test.
- Fetch-cost figures assume round-2 behavior: one fetch per record or page, plus a referee. Code-bearing deep dives cost a whole round each, and fetch counts don't capture that.
- The Security and Defense count (153 over 13 pages) is correct as of 2026-11-21, and the listing changes as inventions are added.
- PRESTO isn't in `catalog.csv`, which contradicts one phrase in the transfer-artifacts report (see backlog 4).

## Sources

- `discovery/leads.csv`, `discovery/catalog.csv`, `discovery/snapshots/doecode-2026-11-11.json` (collected 2026-11-12T02:24Z, 544 records), `discovery/snapshots/software-2026-11-11.json` (collected 2026-11-12T02:22Z, 1,177 observations), read 2026-11-21.
- [discovery/scouting/2026-11-15-doecode-gap.md](../../discovery/scouting/2026-11-15-doecode-gap.md): gap statistics, the 15-record flag table, CS/ON split.
- [discovery/scouting/2026-11-15-transfer-artifacts.md](../../discovery/scouting/2026-11-15-transfer-artifacts.md): Security and Defense listing note, artifact-badge surface.
- [docs/portfolio-expansion-2026-11-10/verification.md](../portfolio-expansion-2026-11-10/verification.md): round-2 and rebuild results, "Not done" and "Next bounded question" items, snapshot-as-raw-metadata decision.
- ORNL technologies listing, Security and Defense filter, pages 1 and 13, fetched 2026-11-21 (URLs above).
