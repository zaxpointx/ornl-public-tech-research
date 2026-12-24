Short brief (RULES 21): report and publication page. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-12-22.
Second fact-check: 2026-12-22. Major fix: AVUD was renamed Hyperion, so the awards and license are Hyperion's. The full report was read in part (background, meter test, conclusion).

# AVUD (Automated Vulnerability Detection for compiled smart grid software)

- Publication page: https://www.ornl.gov/publication/automated-vulnerability-detection-avud-compiled-smart-grid-software (listed as 2022-09) [1]
- Full report: https://www.osti.gov/biblio/1885303 (ORNL/TM-2022/2524, 2022-07) [2]
- License: Commercial, under the name Hyperion. [KNOWN: 2] ORNL news gives a non-exclusive license to R&K Cyber Solutions, then an exclusive one to its spin-off Lenvio in April 2017. [KNOWN: 4] The report instead calls the R&K license exclusive.
- Status: unknown (no public code; latest public document 2022-07)
- ORNL relationship (RULES 13): KNOWN: ORNL publication page [1].
- Years visible in public sources: 2012 (first conference paper) to 2022 [2]

## Walkthrough (plain language)
- **What it is:** A system that finds vulnerabilities in smart-meter firmware by statically analyzing the compiled code, without running it. [KNOWN: 1]
- **The problem:** Testing alone can't show that nobody planted a vulnerability on purpose, so the software itself has to be analyzed. [KNOWN: 3]
- **What goes in:** Compiled firmware. [KNOWN: 1]
- **What happens:** Static analysis using computational models of what the code does. [KNOWN: 1]
- **What comes out:** Vulnerability findings. [KNOWN: 1]
- **Where humans act:** Analysts review the findings. [INFERRED]
- **What it is not:** Not fuzzing; it doesn't run the code. [KNOWN: static analysis]
- **Example:** Demonstrated on example firmware with a smart-meter manufacturer, Sensus. Vulnerabilities found were reported to the company for fixing, and Sandia reviewed the code. [KNOWN: 2]
- **Unknown:** Code.

## How it works
1. Built into ORNL's smart-meter test bed. [KNOWN: 1]

## Outside-in signals
- After the smart-meter demonstration, the system was renamed [Hyperion](../../../projects/hyperion.md). [KNOWN: 2] They are one line of software, not two projects.
- The R&D 100 award and the commercialization award on the page were won under the Hyperion name. [KNOWN: 2] The Federal Laboratory Consortium lists its 2016 award for licensing Hyperion. [CORROBORATED: 2, 5] The report dates the R&D 100 award to 2015 in one place and 2016 in another; ORNL's February 2016 story says the previous November. [KNOWN: 2, 6]

## What stands out (interpretation)
Static firmware analysis is the skill behind CyTRICS-style testing.

## Related
- [Hyperion](../../../projects/hyperion.md). [KNOWN: 2, later name of the same system]
- [CyTRICS at ORNL](cytrics-ornl.md). [INFERRED]

## Known / Inferred / Unknown
- KNOWN: Purpose, the Hyperion rename, awards, commercialization.
- INFERRED: CyTRICS skill link.
- UNKNOWN: Code, current product status.

## Sources (accessed 2026-11-21 unless noted)
1. https://www.ornl.gov/publication/automated-vulnerability-detection-avud-compiled-smart-grid-software (ORNL publication page); supports: purpose, test bed, awards
2. https://www.osti.gov/biblio/1885303 (full report, ORNL/TM-2022/2524; accessed 2026-12-22); supports: rename to Hyperion, license, awards, Sensus and Sandia roles
3. https://www.osti.gov/biblio/1049792 (2012 conference paper record; accessed 2026-12-22); supports: the problem
4. https://www.ornl.gov/news/lenvio-inc-exclusively-licenses-ornl-malware-behavior-detection-technology (ORNL news, 2017-04-06; accessed 2026-12-22); supports: license history
5. https://federallabs.org/flc-highlights/awards/commercial-licensing-of-the-hyperion-cyber-security-computer-code-5104da20e43874d52f7375914a523ee0 (Federal Laboratory Consortium; accessed 2026-12-22); supports: 2016 award
6. https://www.ornl.gov/news/hyperion-cyber-security-tech-receives-commercialization-award (ORNL news, 2016-02-01; accessed 2026-12-22); supports: award timing

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22 and its fixes are in the text above. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
