Short brief, project page plus one small public repo. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-11-21.
Second fact-check: 2026-12-22. pcapmunger verified; sponsor, start year and maturity added from a 2010 trade-press report. ornl.gov refused automated requests (403) on 2026-12-22 and was not worked around, so project-page details stand on the 2026-11-21 read.

# ORCA (Oak Ridge Cyber Analytics) and pcapmunger

- Official page: https://www.ornl.gov/projects/orca/ [1]
- Report page: https://www.ornl.gov/publications/oak-ridge-cyber-analytics-methods-for-advanced-intrusion-detection-and-cyber-security-data-analysis/ [2]
- Repo: https://github.com/ORNL/pcapmunger [3]
- License: pcapmunger: MIT [KNOWN: GitHub API, 3]. ORCA itself: UNKNOWN (no public code).
- Status: unknown for ORCA (no public code); quiet for pcapmunger, which has a single commit (2022-05-09; checked 2026-12-22). [KNOWN: GitHub API]
- ORNL relationship (RULES 13): KNOWN: ORNL project page [1]; pcapmunger sits in the ORNL GitHub org and its README says the scripts came from the ORCA training pipeline [3].
- Years visible in public sources: 2010 (trade press, 4) to 2022 (pcapmunger release)

## Walkthrough (plain language)
- **What it is:** An ORNL intrusion detection research system. Its Attack Variant Detector uses machine learning on network-flow features to flag new attacks and variants of known ones. [KNOWN: 1; the ORNL team's 2013 paper abstract says the same, 5]
- **The problem:** Signature-based IDS tools only catch what someone already wrote a rule for. [KNOWN: 1]
- **What goes in:** Full packet captures, rolled up into flows (5-tuple, 2-second windows), plus alerts from other tools. [KNOWN: 1, 2]
- **What happens:** A configurable pipeline of feature, summation and alert blocks classifies traffic as normal or malicious. [KNOWN: 1]
- **What comes out:** Log-style alerts for a log aggregation system. [KNOWN: 1]
- **Where humans act:** Operators train it with examples of attack and normal traffic from their own network, then read the alerts. [KNOWN: 1]
- **What it is not:** pcapmunger is not ORCA. It is a helper that overlays attack packets onto background traffic to make training data. [KNOWN: 3]
- **Example:** Splice a capture of a port scan into a day of normal office traffic with pcapmunger and you get a labeled training file. (Illustrative; matches the README's sample folders, 3.)
- **Unknown:** Where ORCA ran beyond the page's "experimental military networks", and whether it was licensed. A 2010 report calls it an operational prototype inside Lockheed Martin's experimental Defense and Self-Healing Network. [KNOWN: 4]

## How it works
1. A capture card writes PCAP to disk at line rate. [KNOWN: 1]
2. Flows are aggregated per 5-tuple and time window and served by a web service. [KNOWN: 1]
3. Pipeline blocks pass a shared feature message downstream. [KNOWN: 1]
4. pcapmunger needs the Wireshark command-line tools, Bittwist and tcpdump on the PATH. [KNOWN: 3]

## Outside-in signals
- The ORNL page says ORCA-AVD was verified on experimental military networks. [KNOWN: 1] The maturity verb stays "verified", not "deployed" (RULES 10). No independent measurement of its accuracy was found.
- Lockheed Martin funded the project ORCA was developed in. [KNOWN: 4]
- In 2010 ORCA was described as sitting on top of off-the-shelf IDS tools and filtering their alerts, with several weeks of operator training expected. [KNOWN: 4] The flow-based detector is the part the project page describes. [KNOWN: 1]
- pcapmunger was released "to facilitate the publication of PCAP datasets". [KNOWN: 3] The lab released the data-prep tool, not the detector. [INFERRED]

## What stands out (interpretation)
The clearest public case of ORNL open-sourcing the needed-but-boring tooling (data prep) while the detector itself stays unpublished.

## Related
- [Stucco](stucco.md), [NV](nessus-visualization.md): same analyst-tooling era. [INFERRED]
- [Data Driven User Emulator](data-driven-user-emulator.md): another way ORNL makes realistic background traffic. [INFERRED]

## Known / Inferred / Unknown
- KNOWN: Design, flow features, pipeline idea, pcapmunger's purpose and license.
- INFERRED: Why only the data tool was released.
- UNKNOWN: Deployment, licensing, sponsors other than Lockheed Martin.

## Sources (accessed 2026-11-21 unless noted)
1. https://www.ornl.gov/projects/orca/ (ORNL project page); supports: design and verification claim
2. https://www.ornl.gov/publications/oak-ridge-cyber-analytics-methods-for-advanced-intrusion-detection-and-cyber-security-data-analysis/ (ORNL publication page); supports: alert filtering, clustering, swarm analysis
3. https://github.com/ORNL/pcapmunger (GitHub repo and API); supports: license, commit, purpose
4. https://www.route-fifty.com/cybersecurity/2010/02/oak-ridge-turbocharges-intrusion-detection-systems/293902/ (trade press, February 2010, based on an interview with the lead researcher; accessed 2026-12-22); supports: sponsor, prototype status, 2010 design
5. https://www.osti.gov/biblio/1063145 (OSTI record of the 2013 conference paper, abstract only; accessed 2026-12-22); supports: machine-learning approach

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22; the line at the top says what could not be reopened. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
