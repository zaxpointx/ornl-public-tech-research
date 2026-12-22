Stub (RULES 14): OSTI records only. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-12-22.
Second fact-check: 2026-12-22. The record holds; a 2016 ORNL conference paper on a software data diode adds method and a self-reported test.

# Data Diode (software)

- OSTI: https://www.osti.gov/biblio/1239653 (2014-11-07) [1]
- Paper: https://www.osti.gov/biblio/1328274 (HICSS, 2016-01) [2]
- License: UNKNOWN
- Status: unknown (no public code; software record dated 2014-11-07, paper 2016-01)
- ORNL relationship (RULES 13): KNOWN: OSTI research org ORNL [1].
- Years visible in public sources: 2014 to 2016

## Walkthrough (plain language)
- **What it is:** Software that lets approved users work inside a protected data enclave while blocking file transfers out, so an intruder can see data but not take it. [KNOWN: 1]
- **The problem:** Stop data theft after a break-in long enough for detection to catch the intruder. [KNOWN: 1]
- **What goes in:** Enclave file activity. [INFERRED]
- **What happens:** Outbound transfers are restricted. [KNOWN: 1]
- **What comes out:** Data that stays inside. [KNOWN: 1]
- **Where humans act:** Admins define the enclave. [INFERRED]
- **What it is not:** Not the hardware one-way link the term usually means. [INFERRED from "software"]
- **Example:** UNKNOWN.
- **Unknown:** Code, users, and any test outside ORNL.

## How it works
1. A 2016 ORNL paper describes a "software data diode" on a secured gateway at the enclave's edge: data can be copied in but not out, while remote desktop and console access still work. [KNOWN: 2] That this is the same software is INFERRED from the matching idea, the lab and a shared credited contributor.
2. The authors report that their tests kept data from being taken out. [KNOWN: 2, self-reported]

## Outside-in signals
- The record credits IARPA funding. [KNOWN: 1]

## What stands out (interpretation)
Shows intelligence-community funding in ORNL's older cyber software records.

## Related
- None found.

## Known / Inferred / Unknown
- KNOWN: The idea, IARPA.
- INFERRED: That the 2016 paper covers the same software.
- UNKNOWN: All else.

## Sources (accessed 2026-11-21 unless noted)
1. https://www.osti.gov/biblio/1239653 (OSTI record via API); supports: description, IARPA
2. https://www.osti.gov/biblio/1328274 (OSTI record of the 2016 HICSS paper, abstract only; accessed 2026-12-22); supports: gateway design, tests

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22 and its fixes are in the text above. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
