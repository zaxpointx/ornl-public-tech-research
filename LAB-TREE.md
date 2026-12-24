# ORNL lab tree

A top-down map of the public technology in this repo: lab, then a division or directorate (only where a public source names one), then research area, then facility or program, then project, then the tools each project uses or feeds. Entries link to briefs or lead evidence where available. Verification status for each brief is in [INDEX.md](INDEX.md). This is independent research from public sources only, with no ORNL affiliation.

How to read it:
- A **division or group** appears only when a cited source names it. Otherwise the branch stops at the research area.
- A **GitHub org** (like ORNL-MDF or ORNL-Fusion) is where the code lives, not proof of which division owns it. Where it's the only clue, the branch says so and the tie is [INFERRED].
- **Outside** marks projects that aren't ORNL's but connect to ORNL ones. Link numbers like (map 171) point to [connections/map.md](connections/map.md), where each tie has its tag and source.
- The research areas match the catalog's domain labels.

## Oak Ridge National Laboratory

### Neutron science
- **NScD** stands for Neutron Sciences Directorate [KNOWN: [ORNL overview](https://www.ornl.gov/nscd-about/), accessed 2026-11-04; “Neutron Sciences Directorate (NScD)”]. Earlier versions marked the expansion inferred; the official source states it directly.
- **Facilities: SNS (Spallation Neutron Source) and HFIR (High Flux Isotope Reactor)**
  - The data path at the facilities:
    - [Live Data Server](projects/live-data-server.md): serves plots of experiment data while runs are in progress (see brief).
    - [Post Processing Agent](projects/post-processing-agent.md): runs automated data reduction and cataloging when SNS and HFIR runs finish (see brief).
    - [SNS Data Workflow Manager](projects/data-workflow.md): tracks and reports on runs at SNS and HFIR [KNOWN, map 36 and 75].
    - [ONCat](projects/oncat.md): the catalog of neutron experiment data at SNS and HFIR [KNOWN, map 129].
  - Analysis:
    - [Mantid](projects/mantid.md): the shared reduction and analysis framework, built by several institutions [KNOWN, map 53].
      - [SNAPRed](projects/snapred.md): built on Mantid, for the SNAP instrument at SNS [KNOWN, map 4 and 23].
      - [PyRS](projects/pyrs.md): built on Mantid, for residual stress on HFIR's HB2B instrument [KNOWN, map 34 and 37].
  - [Django Remote Submission](projects/django-remote-submission.md): web-to-cluster job runner built at SNS for reflectometry fits, tied to the liquids reflectometer [KNOWN, brief and map]. It lives in the ornl-ndav GitHub org; any tie to the other facility tools is still [UNKNOWN].
- Deep dive: [SNS neutron data pipeline](deep-dives/sns-neutron-pipeline.md).

### Computing (HPC)
- **NCCS** is named in the OLCF Test Harness developer affiliations [KNOWN, map 76]. CSMD and NCCS/OLCF are named for DataFed [KNOWN, catalog: ORNL/TM-166131].
- **Facility: OLCF (Oak Ridge Leadership Computing Facility), with the supercomputers Summit and Frontier**
  - Operations:
    - [OLCF Test Harness](projects/olcf-test-harness.md): acceptance and regression tests for HPC systems, with Frontier examples [KNOWN, map 43].
    - [OLCF User Documentation](projects/olcf-user-docs.md): the user docs [KNOWN, repo description].
  - Services hosted at OLCF:
    - [DataFed](projects/datafed.md): research data management, with its central services in OLCF [KNOWN, map 51 and 128].
  - Projects that build for or run on OLCF machines:
    - [HydraGNN](projects/hydragnn.md): has Frontier install scripts [KNOWN, map 26]. It also feeds power-grid examples (see Grid and energy).
    - [ExaGO](projects/exago.md): has Frontier build scripts [KNOWN, map 170].
    - [ExaTN](projects/exatn.md): has Summit build instructions [KNOWN, map 10]. See Quantum.
    - [Flowcept](projects/flowcept.md): acknowledges OLCF resources [KNOWN, map 8].
    - [HeCBench](projects/hecbench.md): GPU benchmark kernels, several taken from OLCF training material [KNOWN, map 155]. Its README also acknowledges ORNL's Experimental Computing Laboratory (ExCL) [KNOWN, map 11; README read 2026-12-22].
    - [Shift / Exnihilo](projects/shift-exnihilo.md): GPU transport work on Frontier [KNOWN, map 94]. See Nuclear.
    - [ADIOS2](projects/adios2.md): scientific I/O and streaming library with a Frontier CI job [KNOWN, map 241]. [HydraGNN](projects/hydragnn.md) uses it [KNOWN, map 226], and E3SM's atmosphere I/O layer can use it as an option [KNOWN, map 227].
    - [Celeritas](projects/celeritas.md): GPU Monte Carlo for high-energy-physics detectors, release-tested on Frontier [KNOWN, map 241]. Its ORANGE geometry engine is shared with [Shift / Exnihilo](projects/shift-exnihilo.md) [KNOWN, map 229], and [QIR-EE](projects/qiree.md) carries Celeritas-derived code [KNOWN, map 231].
    - [MATEY](projects/matey.md): physics foundation models with Frontier scripts and a 32,768-GPU scaling paper [KNOWN, map 241].
  - Off-catalog leads (rows in [discovery/leads.csv](discovery/leads.csv), not catalog projects; triage in [the 2026-11-21 report](discovery/scouting/2026-11-21-github-triage.md)):
    - s3m-cli: generates a CLI, MCP tools and an OpenAPI spec for OLCF's S3M service, hiding calls the caller's token can't use while the gateway enforces access [KNOWN, README names OLCF; S3M is described in arXiv 2506.11950].
    - Velocity: container build templates for several systems and backends [KNOWN, docs footer names OLCF].
    - DDNTool_v2: storage-controller monitoring, first written for OLCF's Atlas file systems [KNOWN, README credits OLCF; [DOE CODE 3957](https://www.osti.gov/doecode/biblio/3957) names Atlas].
    - PKPass: per-recipient PIV-encrypted password sharing; DOE CODE says NCCS sysadmin staff adopted it [KNOWN], NCCS as owner is [INFERRED].
    - greggd: config-driven eBPF host sensor daemon; OLCF placement is [INFERRED] from the `olcf` GitHub org only.
- **Program: ECP (Exascale Computing Project)**
  - [Cabana](projects/cabana.md): particle and grid library from the ECP CoPA project, built on Kokkos (outside) [KNOWN, map 146].
    - It feeds [Finch](projects/finch.md) (see Materials).
- **Program: ORNL LDRD (Laboratory Directed Research and Development), project 11521 (INTERSECT)**
  - [Flowcept](projects/flowcept.md) with [Zambeze](projects/zambeze.md): workflow tools paired in the same project [KNOWN, map 113 and 114]. Current Flowcept doesn't support Zambeze (projects/zambeze.md).
- Other computing tools (no facility named):
  - [IRIS](projects/iris.md): runtime for mixed hardware. It uses [QIR-EE](projects/qiree.md) as a device backend [KNOWN, map 117].
    - [MatRIS](projects/matris.md): BLAS and LAPACK math library built on IRIS (see brief). Status unknown.
  - [TASMANIAN](projects/tasmanian.md): sparse grids and uncertainty quantification.
  - [ReSolve](projects/resolve.md): GPU linear solvers. It feeds GridKit (see Grid and energy).
- Deep dive: [OLCF test harness](deep-dives/olcf-test-harness.md).

### Quantum computing
- **GitHub org ORNL-QCI** (it's the only placement clue for this whole branch) [KNOWN org; ownership INFERRED].
  - [XACC](projects/xacc.md): quantum programming framework [CORROBORATED ORNL tie, map 159].
    - [TNQVM](projects/tnqvm.md): XACC's tensor-network simulator backend. It uses [ExaTN](projects/exatn.md).
  - [QIR-EE](projects/qiree.md): runs quantum programs written in QIR. Used by [IRIS](projects/iris.md).

### Materials and manufacturing
- **Facility: MDF (Manufacturing Demonstration Facility)** [KNOWN for Myna, map 71]. The others live in the ORNL-MDF GitHub org [INFERRED placement].
  - [Myna](projects/myna.md): workflow tool first developed for the database structure of MDF's Peregrine tool. It drives the simulation codes below except Finch, which its application list doesn't include [KNOWN, map 27, 30 and 124].
    - The 3D-printing heat models, from fastest to most detailed:
      - [3DThesis](projects/3dthesis.md): quick thermal estimate. It feeds ExaCA (outside) [KNOWN, map 172].
      - [Finch](projects/finch.md): GPU grid model built on Cabana. It feeds ExaCA [CORROBORATED, map 171].
      - [AdditiveFOAM](projects/additivefoam.md): full heat and melt-pool flow, built on OpenFOAM (outside).
    - [adamantine](projects/adamantine.md): heat transfer and thermomechanics simulation, funded by LDRD and EERE [KNOWN, map 125].
  - [DEDFoam](projects/dedfoam.md): blown-powder (directed energy deposition) printing on OpenFOAM, sponsored by EERE AMMTO per DOE CODE. It can use AdditiveFOAM's heat sources [KNOWN, map 234]. No public tie to Myna was found [UNKNOWN, map 235]. It is in the main ORNL GitHub org, not ORNL-MDF, so its MDF placement is [UNKNOWN].
  - Outside: ExaCA (grain growth) and Stork (an optional library whose identity is [UNKNOWN], map 174).
- Deep dive: [3D-printing tools](deep-dives/additive-manufacturing.md).

### Nuclear and fusion
- **Reactor and Nuclear Systems Division, Radiation Transport Group** [KNOWN, one 2016 paper, map 101; the group's current name is UNKNOWN]
  - [Shift / Exnihilo](projects/shift-exnihilo.md): Monte Carlo radiation transport. Shift ships inside SCALE [CORROBORATED, map 82].
    - Shares the ORANGE geometry engine with [Celeritas](projects/celeritas.md) (see Computing) [KNOWN, map 229].
- Reactor analysis (no division named):
  - [SCALE](projects/scale.md): nuclear safety and criticality suite (ornl.gov/scale).
    - [ORIGEN Library Manager (OLM)](projects/olm.md): SCALE project group on code.ornl.gov [INFERRED].
    - [Profugus](projects/profugus.md): open mini-app with the core kernels of the Exnihilo suite [KNOWN, README], so it sits beside [Shift / Exnihilo](projects/shift-exnihilo.md).
  - [VERA](projects/vera.md): reactor multiphysics from the CASL program (ornl.gov/onramp/casl-vera).
  - [TRANSFORM](projects/transform-library.md): reactor and energy-system thermal hydraulics in Modelica, GitHub org ORNL-Modelica; unit UNKNOWN.
  - [Molten Salt Database](projects/molten-salt-database.md): salt property data; ORNL manages the thermophysical half and the University of South Carolina the thermochemical half [KNOWN, ORNL report Pub196202]. Its files work with [Thermochimica](projects/thermochimica.md) [KNOWN, about page].
- **CEES (Computational Engineering and Energy Sciences Group)**, named by its GitHub org [INFERRED]
  - [Thermochimica](projects/thermochimica.md): thermodynamic equilibrium solver, wired into nuclear fuel codes (signals/thermochimica.md).
- Fusion, in the GitHub org ORNL-Fusion [INFERRED placement]:
  - [Xolotl](projects/xolotl.md): plasma-surface materials. Multi-institution copyright with UT-Battelle first [KNOWN, map 136].
  - [GITR](projects/gitr.md): impurity transport. It's a component of the STRIPE framework (outside) [KNOWN, map 92].
  - [KORC](projects/korc.md): runaway electrons in fusion plasmas.
  - [FAR3d](projects/far3d.md): models plasma instabilities driven by fast particles (stub).

### Grid and energy
- No division named.
  - [GridKit](projects/gridkit.md): power grid dynamics. It uses [ReSolve](projects/resolve.md) and shares its lead developer [KNOWN, map 7].
  - [ExaGO](projects/exago.md): grid optimization, with Frontier builds.
  - [HydraGNN](projects/hydragnn.md): power-flow examples [CORROBORATED, map 127].
  - [Hydropower Fleet Intelligence](projects/hydrofleetintel.md): fake demo data only; tied to DOE's water power office. Status unknown.
  - [URBAN-NET](projects/urban-net-toolkit.md): infrastructure dependency toolkit, slated for DOE's EAGLE-I (short brief).
- Deep dive: [the grid tools](deep-dives/grid-tools.md).

### Climate and earth
- **Environmental Sciences Division** [KNOWN, daymet.ornl.gov]
  - [Daymet](projects/daymet.md): daily weather surfaces for North America.
- **ORNL DAAC (Distributed Active Archive Center)** [KNOWN, map 44 and 45]
  - [Daymet](projects/daymet.md): listed twice on purpose. The science comes from Environmental Sciences, and ORNL DAAC distributes the data and hosts its helper repo.
  - [TESViS](projects/tesvis-modis.md): satellite data subsets, operated by ORNL DAAC with LP DAAC. It serves GEDI subsets [KNOWN, map 73].
  - [ORNL DAAC GEDI Tutorials](projects/gedi-tutorials.md).
- Other:
  - [E3SM Land Model (ELM)](projects/e3sm-elm.md): a multi-lab model. ORNL is a research org on specific ELM work, and its datasets carry OLCF DOIs [KNOWN, map 77 and 78].
  - [LandScan](projects/landscan.md): population distribution datasets (a dataset, not software).

### Buildings and transportation
- No division named.
  - [EnergyPlus](projects/energyplus.md): building energy simulation. It's multi-lab, with ORNL as one co-owner [KNOWN, map 61].
  - [AutoBEM](projects/autobem.md): automatic building energy models.
  - [Roof Savings Calculator Suite](projects/roof-savings-calculator.md): OSTI-only draft.
  - [WUFI-ORNL/IBP](projects/wufi-ornl.md): a joint ORNL and Fraunhofer IBP program [KNOWN, map 89] (short brief).
  - [Stor4Build](projects/stor4build.md): co-developed with NREL [KNOWN, map 60].
  - [Real-Twin](projects/real-twin.md) and [FIXS](projects/fixs.md): transportation simulation tools.
  - [Gauntlet](projects/gauntlet.md): sponsored by FEMA and FEMP, per its OSTI record (signals/gauntlet.md).

### Cybersecurity
The full cyber map, including 24 projects not yet in the catalog and the division and group structure from public pages, is in the [ORNL cyber atlas](atlas/cyber/README.md).

- **Program: ORNL LDRD**
  - [Cyberwheel](projects/cyberwheel.md): a reinforcement-learning network defense test bed [CORROBORATED, map 56]. There's a full deep dive in [deep-dives/cyberwheel](deep-dives/cyberwheel).
- OSTI records only:
  - [Situ](projects/situ.md) (draft).
  - Short briefs: [Akatosh](projects/akatosh.md), [CAN-D](projects/can-d.md), [Heartbeat Malware Detection](projects/heartbeat-malware.md) and [Hyperion](projects/hyperion.md).
  - Catalog entries only: Cincinnatus and CPAD.
- Other: [TASQC](projects/tasqc.md), status unknown.
- Off-catalog leads with no division named in a public source (rows in [discovery/leads.csv](discovery/leads.csv); triage in [the 2026-11-21 report](discovery/scouting/2026-11-21-github-triage.md)):
  - Identity and access: certified (mTLS scopes and Biscuit delegation for web APIs and agents), oidc-utils (OIDC tokens for SSH via PAM).
  - Linux forensics and telemetry: Systemd Snapshot (offline systemd boot-graph analysis), eBPF Community ID.
  - Privacy engineering: PRESTO (automatic differential-privacy mechanism selection), PETINA, Privacy Algorithms for Streaming Data, Route Sanitizer.
  - Other: nv (Nessus treemap), MCR Container Tools.
- [CAISER and possibly related work found so far](atlas/cyber/caiser.md), including ten papers added 2026-12-22.
- CAISER-linked leads (rows in [discovery/leads.csv](discovery/leads.csv); sources in [the 2026-12-20 report](discovery/scouting/2026-12-20-caiser-gaps.md)):
  - Attacks on models: [Semantic Stealth](cards/semantic-stealth-caiser.json) (LLM-written text patches) and [compounded model size reductions](cards/compounded-size-reduction-robustness.json) (shrinking lowers robustness).
  - Monitoring: [rogue AI progression indicators](cards/rogue-ai-monitoring.json) and [StreamToxWatch](cards/streamtoxwatch-scaffold.json) (a scaffold on a personal account; ORNL attribution [UNKNOWN]).
  - Edge: [federated TinyML intrusion detection](cards/federated-tinyml-ids.json); ORNL is the research org, the CAISER tie is [UNKNOWN].

### AI and data
- [Vivaldi](projects/vivaldi.md) and [Mind the Gap](projects/mind-the-gap.md): building-data machine learning tools [INFERRED common domain, map 48].
- Cross-listed above: [HydraGNN](projects/hydragnn.md), [Flowcept](projects/flowcept.md) and [DataFed](projects/datafed.md).
- [ChatHPC](projects/chathpc.md): fine-tuned HPC coding assistants. The SC25 work evaluates a ChatIRIS assistant for [IRIS](projects/iris.md) [KNOWN, map 236] and a Kokkos assistant (Kokkos is outside) [KNOWN, map 237].
- Cross-listed above: [MATEY](projects/matey.md).

### Health AI and clinical text

- **Computing and Computational Sciences Directorate → Computational Sciences and Engineering Division → Advanced Computing in Health Sciences Section** [KNOWN, ORNL's [division page](https://www.ornl.gov/computational-sciences-and-engineering-division/), May 2025 division chart (its link, https://www.ornl.gov/file/cse-div-pdf/display, was dead on 2026-12-22) and [section page](https://www.ornl.gov/advanced-computing-in-health-sciences-section/), accessed 2026-11-22].
  - [FrESCO](cards/fresco-health-ai.json) adds an option for a text classifier to abstain on individual tasks. ORNL connects its development to the health section and the joint DOE–NCI MOSSAIC program [KNOWN, [ORNL profile](https://www.ornl.gov/staff-profile/adam-t-spannaus?page=1), accessed 2026-11-22].
- **Related MOSSAIC software**
  - [BARDI](cards/bardi-health-ai.json) prepares data for ML pipelines in MOSSAIC [KNOWN, [March 2024 NCI advisory minutes](https://www.cancer.gov/about-nci/advisory-boards/former-boards/fnlac-march-2024-meeting-minutes.pdf), accessed 2026-11-22]. FrESCO's movie-review example calls BARDI [KNOWN, [pinned example](https://github.com/DOE-NCI-MOSSAIC/FrESCO/blob/9dbb082271ea6ab67285d5356fdd42ddcb7e3823/scripts/bardi_data.py#L38-L81)]. BARDI's division is [UNKNOWN].
- **Historical ORNL research**
  - [PathRepHAN](cards/pathrephan-health-ai.json) shows how a model can weigh words within sentences and sentences within documents. Its companion repository credits ORNL's Biomedical Sciences, Engineering and Computing Group [KNOWN, historical [README](https://github.com/CBIIT/pilot3_PathRepHAN_ORNL#readme), accessed 2026-11-22]. Its present-day organizational placement is [UNKNOWN].

See the [health AI scout report](discovery/scouting/2026-11-22-health-ai.md) for the source ledger and code reading.

## Cross-links

These ties cross branches or add detail inside one. They're merged from [connections/lab-tree-crosslinks.md](connections/lab-tree-crosslinks.md), which the connections pass prepared, and each one cites its map link. Ties tagged only [UNKNOWN] and namesakes tagged [UNRELATED] are left out.

**Shared facilities beyond the main branches**
- E3SM ELM datasets carry OLCF DOIs (map 78) [KNOWN].
- AutoBEM's Model America dataset has an OLCF DOI, but its computing ran at ALCF (map 99) [KNOWN].

**Funding programs that cross areas**
- ECP funded ReSolve (map 7) [KNOWN] and Cabana's CoPA project (map 146) [KNOWN]. Finch's ECP tie is only indirect, through Cabana (map 50) [INFERRED].
- LDRD funded Cyberwheel (project 11049, map 56) [CORROBORATED] and adamantine, alongside EERE (map 125) [KNOWN]. LDRD project 11521 used Flowcept and Zambeze (map 113) [KNOWN]; whether it paid to create them is [UNKNOWN].
- DOE's Office of Electricity and DOE's ASCR program are the listed sponsors of HydraGNN's power-grid models (map 127) [KNOWN].

**Code handed from one project to the next**
- Inside the neutron pipeline: post-processing-agent uses Mantid and feeds ONCat (map 74 and 104) [KNOWN], and continues the older mantidproject/autoreduce code (map 105) [KNOWN]. data-workflow uses post-processing-agent and is a sibling of live-data-server (map 91) [KNOWN]. post-processing-agent probably feeds live-data-server (map 107) [INFERRED].
- In 3D printing, Myna drives 3DThesis, AdditiveFOAM, adamantine and ExaCA (map 27 to 29 and 70) [KNOWN]. AdditiveFOAM also feeds ExaCA (map 173) [KNOWN].
- ExaGO continues the archived PNNL ExaGO code (map 148). The old repo's README says development "has moved to the new repository" [KNOWN: https://github.com/pnnl/ExaGO]. ExaGO and GridKit share contributor accounts, and since October 2026 ExaGO's optional AgentiGrid tool can run GridKit (map 150) [KNOWN].
- Thermochimica feeds INL's MOOSE (map 52) [CORROBORATED], and OLM uses SCALE's ORIGEN (map 62) [KNOWN].
- In quantum, QIR-EE can use XACC as a backend, so IRIS reaches XACC through QIR-EE (map 144 and 151) [KNOWN].
- HeCBench includes a kernel taken from HydraGNN (map 3 and 157) [KNOWN].
- LandScan HD/USA was succeeded by Global/Mosaic (map 102) [KNOWN].
- In buildings and geospatial: AutoBEM feeds Model America, which feeds EnergyPlus and OpenStudio (map 98) [CORROBORATED]. Stor4Build uses EnergyPlus (map 59) [KNOWN]. Vivaldi uses Gauntlet, and Gauntlet's features were computed for the buildings in USA Structures (map 58 and 90) [KNOWN].

**Shared outside tools**
- Kokkos sits under Cabana, Xolotl and adamantine (map 137, 146 and 147) [KNOWN]. TASMANIAN ships in xSDK (map 134) [KNOWN].
- DataFed uses Globus (map 17) [KNOWN]. Cyberwheel builds on Sandia's FIREWHEEL (map 54) [CORROBORATED]. Real-Twin uses SUMO, VISSIM and AIMSUN (map 80) [KNOWN].
- FATES (LANL) runs inside E3SM ELM (map 46) [KNOWN]. TESViS serves Daymet subsets (map 72) [KNOWN].

**Neutron and fusion ties added in pass 22**
- [SNAPRed](projects/snapred.md) uses [Mantid](projects/mantid.md) as its core backend (map 2) [KNOWN], and serves the SNAP instrument at SNS (map 23) [CORROBORATED].
- [PyRS](projects/pyrs.md) uses Mantid, including its peak fitting (map 34) [KNOWN], for the HB2B instrument at HFIR (map 37) [KNOWN].
- PyRS and the 3D-printing heat models ([AdditiveFOAM](projects/additivefoam.md), [3DThesis](projects/3dthesis.md), [Finch](projects/finch.md)) share a domain only: the models predict the heat history that causes residual stress, and PyRS measures it. This is an untested pairing with no code or file tie (map 175) [INFERRED].
- [KORC](projects/korc.md) uses the outside libraries PSPLINE and HDF5. Support for fusion-io and OpenACC is optional and off by default (map 176) [KNOWN].
- KORC and [GITR](projects/gitr.md) share the ORNL-Fusion GitHub org and no contributor accounts; both are particle-tracking codes for fusion devices, with no code tie (map 177) [KNOWN org; domain INFERRED].

## Not on the tree

Kokkos, HiOp, ExaCA, FATES, MOOSE, Stellarator-Tools and pyxodr3d are outside projects. See the Outside projects section in [INDEX.md](INDEX.md).
