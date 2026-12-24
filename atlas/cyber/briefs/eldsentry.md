Short brief: DOE CODE record, open source. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-12-22.
Second fact-check: 2026-12-22. License, status and filter rules filled in from the repository; the attack and the 2017 rule are independently confirmed.

# ELDSentry

- DOE CODE: https://www.osti.gov/doecode/biblio/192285, DOI 10.11578/dc.20260916.1 [1]
- OSTI: https://www.osti.gov/biblio/code-192285 [2]
- Project page: https://eldsentry.ornl.gov (linked from the repository README) [3]
- The record links a public repository under an individual's GitHub account. Under this repo's people-by-role rule it is reached through the DOE CODE record rather than linked here.
- License: BSD 2-Clause [KNOWN: 1, repository LICENSE file]
- Status: active: latest commit 2026-12-01 (firmware version 20261201.00); 13 commits since 2026-08-18, first public release 2026-10-01. [KNOWN: GitHub API, 2026-12-22]
- ORNL relationship (RULES 13): KNOWN: OSTI research org ORNL, sponsor NNSA [2].
- Years visible in public sources: 2026

## Walkthrough (plain language)
- **What it is:** A small device built from off-the-shelf parts that sits between a truck's Electronic Logging Device (ELD) and its diagnostic port to block wireless attacks that come in through the ELD. [KNOWN: 2]
- **The problem:** Federal rules have required ELDs in most commercial trucks since December 2017 [CORROBORATED: 2, 4; the project's own page says 2016], and a 2024 Colorado State University demonstration showed an ELD could be used as a wireless way into a truck's network. [CORROBORATED: 2, 5]
- **What goes in:** Traffic between the ELD (or another untrusted device) and the SAE J1939 diagnostic port or the newer telematics port. [KNOWN: 2]
- **What happens:** Open-source firmware filters what the untrusted device is allowed to send. [KNOWN: 2]
- **What comes out:** A vehicle network that accepts only allowed traffic from the ELD, plus a log of truck traffic and blocked messages on a memory card. [KNOWN: 2, repository changelog]
- **Where humans act:** Fleet owners install it. [INFERRED]
- **What it is not:** Not a replacement for the ELD. [KNOWN: 2]
- **Example:** A compromised ELD tries to send engine commands; ELDSentry drops them. (Illustrative; such commands are not on the firmware's allowed list.)
- **Unknown:** Field tests. A 2026-11-10 commit message mentions "successful testing" but gives no details.

## How it works
1. Inline filter hardware (a Teensy 4.1 microcontroller and two CAN transceivers) plus open firmware. [KNOWN: firmware header]
2. Truck-to-ELD traffic passes unfiltered. In the other direction the firmware passes only a short fixed list: requests for nine kinds of data (such as engine hours and vehicle ID), transfer-control messages, the ELD's address claim, and position reports. [KNOWN: firmware source, version 20261201.00]

## Outside-in signals
- The record credits DOE's Office of Radiological Security. [KNOWN: 2] That ties it to the same radioactive-cargo transport mission as VAAF and SHIELD. [INFERRED from that credit plus the VAAF story]

## What stands out (interpretation)
The newest ORNL vehicle-security release in this atlas (October 2026) and the most buildable: off-the-shelf parts and open firmware.

## Related
- [CANRate](canrate.md): same sponsor, released the same year. [KNOWN: both NNSA per OSTI]

## Known / Inferred / Unknown
- KNOWN: Purpose, sponsor, date, license, rule set.
- INFERRED: Mission link.
- UNKNOWN: Testing.

## Sources (accessed 2026-11-21 unless noted)
1. https://www.osti.gov/doecode/biblio/192285 (DOE CODE record); supports: repository link, license
2. https://www.osti.gov/biblio/code-192285 (OSTI record via API); supports: description, sponsor, date
3. https://eldsentry.ornl.gov (ORNL project page; accessed 2026-12-22); supports: purpose, sponsor, open hardware design
4. https://www.govinfo.gov/content/pkg/FR-2015-12-16/html/2015-31336.htm (Federal Register, ELD final rule; accessed 2026-12-22); supports: compliance date 2017-12-18
5. https://ndss-symposium.org/ndss-paper/auto-draft-462 (Colorado State University paper) and https://newsmediarelations.colostate.edu/2024/03/20/researchers-highlight-potential-cybersecurity-threats-to-trucking-industry-supply-chain/ (university release, 2024-03-20; both accessed 2026-12-22); supports: wireless attack

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22 and its fixes are in the text above. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
