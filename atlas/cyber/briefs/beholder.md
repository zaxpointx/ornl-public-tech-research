Short brief (RULES 21): OSTI record and an ORNL project page. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-12-22.
Second fact-check: 2026-12-22. No longer a stub: an ORNL project page adds detail. No independent test was found.

# Beholder IDS client

- OSTI: https://www.osti.gov/biblio/1440330 (2013-09-01) [1]
- Project page: https://www.ornl.gov/projects/beholder/ (undated) [2]
- License: UNKNOWN
- Status: unknown (no public code; software record dated 2013-09-01). The undated project page says "pilot phase". [KNOWN: 2]
- ORNL relationship (RULES 13): KNOWN: OSTI research org ORNL [1].
- Years visible in public sources: 2013

## Walkthrough (plain language)
- **What it is:** A host client that spots hidden malware by measuring timing changes in critical system functions and sending reports to a server that decides whether the host is infected. [KNOWN: 1]
- **The problem:** Rootkits hide by hooking the system's own functions. [KNOWN: 1]
- **What goes in:** Timing data for system functions. [KNOWN: 1]
- **What happens:** The client measures; the server post-processes. [KNOWN: 1]
- **What comes out:** An infection verdict. [KNOWN: 1]
- **Where humans act:** Admins act on verdicts. [INFERRED]
- **What it is not:** Not signature antivirus; it looks for symptoms of an intrusion, not for specific attacks. [KNOWN: 2]
- **Example:** UNKNOWN.
- **Unknown:** Code, detection rates, who piloted it.

## How it works
1. Client-server timing analysis, with reports sent encrypted. [KNOWN: 1, 2]
2. Some disruptions show up at once with no training; subtler ones need a training period that sets a baseline for each device. [KNOWN: 2]
3. Clients exist for Windows and Linux. [KNOWN: 2]

## Outside-in signals
- The same side-channel idea as [Heartbeat](../../../projects/heartbeat-malware.md), which uses power instead of timing. [INFERRED]
- Several 2023 OSTI records about a "Beholder" dashboard come from Fermilab. [UNRELATED: different lab and sponsor in the OSTI records; no link to this tool found]

## What stands out (interpretation)
Hiding costs time, and time can be measured.

## Related
- [Heartbeat](../../../projects/heartbeat-malware.md). [INFERRED]

## Known / Inferred / Unknown
- KNOWN: The idea, the baseline method, the client platforms.
- INFERRED: Heartbeat link.
- UNKNOWN: All else.

## Sources (accessed 2026-11-21 unless noted)
1. https://www.osti.gov/biblio/1440330 (OSTI record via API); supports: description
2. https://www.ornl.gov/projects/beholder/ (ORNL project page, undated; accessed 2026-12-22); supports: method, platforms, pilot phase

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22 and its fixes are in the text above. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
