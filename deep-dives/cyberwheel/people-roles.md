# Cyberwheel deep dive: people and roles
Conservative by rule: authorship proves participation, not ownership or leadership. Names appear here only as public author or credit lines. There are no emails, ORCIDs or contact details, and no one was contacted. Accessed 2026-10-24.

## Who appears where
| Person (as credited) | DOE CODE code-134699 developer | ACM 2024 paper author (OSTI 2478356) | LDRD 11049 team line (OSTI 3025007 p. 13) | Other public credit |
|---|---|---|---|---|
| Credited developer A | yes | yes (first listed) | yes (first listed) | README contacts, `pyproject.toml` author |
| Credited developer B | yes | yes | yes | README contacts, `pyproject.toml` author |
| Credited developer C | yes | yes | yes | author of the last commit, 2025-08-26; README contacts, `pyproject.toml` author |
| an individual developer (named in the LICENSE) | yes | yes | no | LICENSE copyright holder "2024 an individual developer (named in the LICENSE)"; README contacts, `pyproject.toml` author |
| Credited developer E | yes | yes | no | README contacts, `pyproject.toml` author |
| Credited developer F | yes | yes | no | README contacts, `pyproject.toml` author |
| Paper co-author G | no | yes | no | no |
| Paper co-author H | no | yes | no | no |

All are listed with ORNL affiliation in those OSTI records. [KNOWN: OSTI API author fields for code-134699 and 2478356]

## What we can and can't say
- **Team:** the LDRD report lists three names under project 11049, and those three also appear on both other records. That makes them the core project team. [KNOWN: the listing; INFERRED: "core"] The report doesn't label any of them PI (principal investigator), so who led it is [UNKNOWN]. Listing order isn't proof of leadership.
- **Copyright:** the MIT LICENSE names one individual as copyright holder. Whether ORNL or UT-Battelle also hold rights isn't stated in the LICENSE. [KNOWN: LICENSE; UNKNOWN: institutional rights]
- **Contributors:** GitHub counts about 8 contributors, including anonymous ones. We didn't map GitHub handles to people. [KNOWN: count; deliberately not mapped, to avoid merging identities without binding evidence (rule 10)]
- **Outside parties:** Sandia National Laboratories builds Firewheel, a tool Cyberwheel depends on. No Sandia person is credited on Cyberwheel. [KNOWN: README and emulator README; the connections pass owns the lineage]
- **Organizational listing:** as of 2026-11-04, ORNL's [Cybersecurity Research directory](https://impact.ornl.gov/en/organisations/cybersecurity-research/) lists Cyberwheel and associates the page with the National Security Sciences Directorate [KNOWN: evidence Z01 in ../../docs/public-research-sources.md]. Administrative ownership and current staffing remain [UNKNOWN].

## Searched without result (for the fact-check ledgers)
- A PI designation for LDRD 11049 in the OSTI 3025007 text. Not found on p. 13.
- A division name in the README, the DOE CODE record or OSTI 2478356. Not found.

## Fact-check notes (2026-10-29)
Second logged check (the first was the 2026-10-24 deep-dive check).
- Verified: about 8 contributors (GitHub API); handles still not mapped to people. No corrections.
