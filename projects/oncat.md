# ONCat (ORNL Neutron Catalog)
- Official page: https://oncat.ornl.gov/ (public overview page) [KNOWN]
- Repo: none public found [UNKNOWN: looked on the overview page, PyPI and DOE CODE, 2026-12-22]. The DOE CODE record says the code "is currently private and closed-source" (record last updated 2023-04-13). [KNOWN: https://www.osti.gov/doecode/biblio/36015] The public client is published only as a package on PyPI: https://pypi.org/project/pyoncat/
- Docs: the overview page above. It shows a "Release Notes" label, but release notes aren't linked from public pages in a form I followed (logged in not-found.md). Other docs weren't looked for past the public overview, per the editorial limits.
- License: DOE CODE lists the service's license only as "Other" and calls the code closed-source. [KNOWN: DOE CODE 36015] The terms are [UNKNOWN]. The `pyoncat` client package ships a GNU GPL v3 LICENSE file. [KNOWN: `pyoncat/LICENSE` in pyoncat-2.7.tar.gz on PyPI] PyPI's own license field is blank. [KNOWN: PyPI JSON]
- Status: active [KNOWN: the site is live and shows v3.17.4; pyoncat 2.9 uploaded 2026-11-13, PyPI; checked 2026-12-22]
- Scope (rule 13): the site names itself "The ORNL Neutron Catalog" on an ornl.gov domain, for SNS and HFIR data. [KNOWN: https://oncat.ornl.gov/] DOE CODE record 36015, "ONCat (ORNL Neutron Catalog)" (release date 2018-04-24, DOI 10.11578/dc.20200513.5), lists its developers at ORNL. [KNOWN: DOE CODE] Owning division: [UNKNOWN].
- Limits on this brief (editorial decision 2026-10-24, rule 16): built only from the public overview page and the public `pyoncat` package files. I didn't call the API, run the client or open any login page. Anything that needs credentials (what's inside the catalog, how sign-in works, who has access) is **out of scope** and isn't described here.

## Plain-language walkthrough
- **What it is:** a catalog (searchable index) of neutron experiment data. The site says it's "the catalog for neutron experiment data at SNS and HFIR". SNS (Spallation Neutron Source) and HFIR (High Flux Isotope Reactor) are ORNL facilities where scientists shoot neutrons at materials to see their structure. [KNOWN: overview page]
- **The problem:** each experiment produces many data files. Scientists need to find, search and download their own runs, and to publish datasets so others can cite them. [KNOWN: overview page mentions browse, download, search and DOIs]
- **What goes in:** metadata about experiments, runs and data files from the facilities. [INFERRED: from the client's resource names, such as Experiment, Run and Datafile]
- **What happens:** the catalog indexes that metadata so people and programs can look it up. It can mint DOIs (Digital Object Identifiers, permanent citable links) for datasets. [KNOWN: overview page]
- **What comes out:** search results, downloads for authorized users, and public DOIs for datasets the team chooses to release. [KNOWN: overview page]
- **Where humans act:** "Experiment teams and instrument staff" browse and search their data, and developers connect their tools through the API. [KNOWN: overview page, quote under 25 words]
- **What it is not:** it isn't open public data. The overview says teams access "their data", and the client has login functions. [KNOWN: overview wording; `login`/`logout` methods in `pyoncat/__init__.py`] So most data probably isn't open to the public. [INFERRED] On 2026-12-22 the page counted 78 published DOIs. [KNOWN: overview page] It isn't the analysis software either (that's Mantid and the reduction tools).
- **What's unknown:** the owning group, and everything behind credentials (out of scope).
- **Example:** after a beamtime, an experiment team searches ONCat for their runs, downloads the files, then mints a DOI for the dataset behind their paper so readers can cite and find it. [INFERRED: a typical sequence built from the features the overview lists]

## How it works (public client only)
- **API client:** `pyoncat` is "A Python Client for ONCat (the ORNL Neutron Catalog)". It needs Python 3.9 or newer, and the PyPI author field says "ONCat Support". [KNOWN: PyPI JSON]
- **Resource model:** the client has classes for Facility, Instrument, Experiment, Proposal, Run, Scan, Sample, Datafile, Reduction, Simulation, Cycle, Archive and more. Each wraps a kind of record with list, retrieve, create, update or remove operations, depending on the type. [KNOWN: class names in `pyoncat/__init__.py`] An *API* (application programming interface) is a defined way for programs to ask a service for data.
- **Reduction files:** `pyoncat/reduction.py` has a `ReductionFileBuilder` for describing a data-reduction run's inputs, outputs and metadata, then validating and writing it to a file. *Reduction* means turning raw detector counts into usable physics data. [KNOWN: method names `add_input`, `add_output`, `validate`, `write`; INFERRED: its role in registering reduced data]
- **Authentication:** the client handles sign-in and stored tokens. How that works isn't described here (out of scope, rule 16).

## How the project is organized
- No public source repo found. [UNKNOWN] The client package, as of version 2.7, has two modules (`__init__.py`, about 2,100 lines, and `reduction.py`, about 720), a README, a LICENSE and `pyproject.toml`. [KNOWN: pyoncat-2.7 sdist]
- Client releases: 10 versions on PyPI, from 1.6.2 (2023-09-05) to 2.9 (2026-11-13). [KNOWN: PyPI JSON, checked 2026-12-22] Earlier history before 1.6.2 isn't on PyPI's current list. [UNKNOWN]
- Contributors and maintainers: [UNKNOWN] (no public repo).

## Who uses it / why it matters
It's the "find my data" layer for SNS and HFIR users. [KNOWN: overview page] For a security student it's a clean example of a service where the public front door and client code are open while the data behind them is gated, and studying it properly means stopping at that boundary. [INFERRED]

## Related projects
- Mantid (`mantid`), data-workflow (`data-workflow`), post-processing-agent (`post-processing-agent`) and live-data-server (`live-data-server`): all are parts of the neutron data pipeline. The post-processing-agent README says it handles cataloging raw and reduced data files in ONCat. [KNOWN: https://github.com/neutrons/post_processing_agent README, "ONCat processing"] A direct tie in the other three is [UNKNOWN]; I didn't grep them for ONCat.

## Known / Inferred / Unknown
- KNOWN: purpose, facilities, DOI feature, API existence, pyoncat client facts (GPL-3.0 file, versions, resource classes).
- INFERRED: data flow into the catalog, the example workflow, the role of reduction files.
- UNKNOWN: owning group, service license, maintainers.
- OUT OF SCOPE (rule 16): anything behind credentials, including catalog contents, access rules and how sign-in works.

## Sources (accessed 2026-10-24)
- https://oncat.ornl.gov/ (public overview page only)
- https://pypi.org/project/pyoncat/ and https://pypi.org/pypi/pyoncat/json
- pyoncat-2.7.tar.gz from PyPI (files read, not run)

## Sweep 2 notes (fact-check pass, 2026-10-24)
- Rechecked the overview quotes (catalog for SNS and HFIR data, "Experiment teams and instrument staff", DOIs, API) on the rendered public page, plus the PyPI JSON (summary, author "ONCat Support", Python 3.9+, blank license, 8 versions 1.6.2 on 2023-09-05 to 2.7 on 2026-09-24) and the 2.7 sdist (GPL v3 LICENSE, module line counts, class and method names, login/logout methods). All verified. Nothing was run, no API was called and no login page was opened.
- Corrected: the Docs line no longer cites a guessed URL. It now says release notes aren't linked from public pages (rule 16 editorial decision).
- Rule 3 check: the brief describes ONCat from the outside and implies no affiliation.

## GOAL.md questions (added 2026-10-24)
- **Who pays (Q3):** unknown. [UNKNOWN] The DOE CODE record (36015) leaves the sponsor field empty. (Corrected 2026-12-22: an earlier version said no OSTI record matched, but this one exists.)
- **What it teaches about ORNL (Q8):** some facility services are public only as a client package (`pyoncat` on PyPI), with the server side not public. That gap is part of the picture, and we don't speculate about what's behind it (rule 16). [KNOWN: this brief; INFERRED]
- **Student angle (Q9):** there's nothing to contribute to publicly. You can only read the client's docs. [INFERRED]
- **Searched without result (Q10):** a public repo, sponsor.
