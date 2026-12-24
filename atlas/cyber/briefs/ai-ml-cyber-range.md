Short brief: conference paper page. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-12-22.
Second fact-check: 2026-12-22. The challenges are identified as the Navy's AI ATAC series; the malware count was corrected.

# ORNL cyber range for evaluating AI/ML security tools

- Paper page: https://www.ornl.gov/publications/assembling-a-cyber-range-to-evaluate-artificial-intelligence-machine-learning-ai-ml-security-tools/ (ICCWS 2021, held in Cookeville, TN) [1]
- License: n/a
- Status: unknown after 2021
- ORNL relationship (RULES 13): KNOWN: ORNL authors; the range was built at ORNL [1].
- Years visible in public sources: 2019 to 2023 (challenges 2019 to 2020, range paper 2021, first challenge paper 2023) [1, 2, 3]

## Walkthrough (plain language)
- **What it is:** A test range ORNL built to compare AI/ML-based security products under controlled, repeatable conditions. [CORROBORATED: 1; the Navy says it used ORNL's range for its evaluation, 2]
- **The problem:** Vendors say their AI catches threats; buyers need a fair, repeatable test. [KNOWN: 1]
- **What goes in:** Security tools under test, malware samples and network attack scenarios. [KNOWN: 1]
- **What happens:** Two national government challenges: endpoint tools against 100K files, and network detection of break-in attempts of varying stealth inside a busy business network. [KNOWN: 1] The range paper calls the files "malware samples", but the later results paper says half were benign. [KNOWN: 3]
- **What comes out:** Performance and operating-cost comparisons. [CORROBORATED: 1, 2]
- **Where humans act:** Range staff design scenarios and remove easy giveaways the tools could key on. [KNOWN: 1]
- **What it is not:** Not a public range. [INFERRED]
- **Example:** Every endpoint product faces the same malware set, run the same automated way. [KNOWN: 1]
- **Who ran the challenges:** The Navy's NAVWAR, as the AI ATAC prize challenges. The first covered endpoint tools (winners announced March 2020), the second network detection (winner announced December 2020), and ORNL's range hosted the second evaluation. [KNOWN: 2] The first challenge's paper cites the range paper for its hardware. [KNOWN: 3] That these are the "two national government challenges" in [1] is INFERRED from the matching topics and the 100K count.
- **Unknown:** Product names in the published malware results, and current use of the range.

## How it works
1. Automation repeats each experiment identically per tool. [KNOWN: 1]
2. The range was later reused for adversarial ML research. [KNOWN: 1]

## Outside-in signals
- The range was built with Navy funding. [KNOWN: 4]
- The conference took place in Cookeville, Tennessee, home of Tennessee Tech. [KNOWN: 1]

## What stands out (interpretation)
Repeatability is the core skill: the same scenario, scripted, every time. Cyberwheel does the same thing in simulation.

## Related
- [AMIGO](amigo.md): evaluation tool for a NAVWAR challenge on autonomous threat detection. [INFERRED: probably the same AI ATAC series]
- [Data Driven User Emulator](data-driven-user-emulator.md): realistic users for ranges. [INFERRED]
- [Cyberwheel](../../../projects/cyberwheel.md). [INFERRED: simulated counterpart]

## Known / Inferred / Unknown
- KNOWN: Design goals, the two challenges, and the Navy as customer.
- INFERRED: Link to AMIGO's Navy challenge.
- UNKNOWN: Current use.

## Sources (accessed 2026-11-21 unless noted)
1. https://www.ornl.gov/publications/assembling-a-cyber-range-to-evaluate-artificial-intelligence-machine-learning-ai-ml-security-tools/ (ORNL publication page); supports: design, abstract-level claims
2. https://www.dvidshub.net/news/384342/navwar-enterprise-announces-winners-artificial-intelligence-prize-challenge (NAVWAR release, 2020-12-07; accessed 2026-12-22); supports: Navy sponsor, challenge dates, use of ORNL's range
3. https://www.osti.gov/biblio/2301624 ("AI ATAC 1" paper, IEEE BigData, 2023-12; accessed 2026-12-22); supports: 100K files, 50/50 benign and malicious, 8 tools
4. https://www.ornl.gov/news/ornl-researchers-help-navy-battle-shifts-sea-cyberspace (ORNL news; accessed 2026-12-22); supports: Navy funding of the range

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22 and its fixes are in the text above. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
