Short brief (RULES 21): publication page only, no public code. Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-11-21.
Second fact-check: 2026-12-22. Design claims checked against the full CSIAC article; frameworks, example and funding added. ornl.gov refused automated requests (403) on 2026-12-22 and was not worked around, so CAISER-page claims stand on the 2026-11-21 read.

# Lantern (CAISER adversarial AI workbench)

- Publication page: https://www.ornl.gov/publications/lantern-an-interactive-adversarial-ai-workbench/ (CSIAC Journal 9(1), February 2025) [1]
- Center page: https://www.ornl.gov/center-for-artificial-intelligence-security-research/ [2]
- Full article: https://csiac.dtic.mil/articles/lantern-an-interactive-adversarial-ai-workbench/ (posted 2025-02-18) [3]
- License: UNKNOWN
- Status: unknown (no public code found, 2026-12-22)
- ORNL relationship (RULES 13): KNOWN: ORNL publication page and CAISER page [1, 2].
- Years visible in public sources: 2025

## Walkthrough (plain language)
- **What it is:** An interactive tool for designing one-off adversarial attacks against AI models, usable by people who are not attack specialists. [KNOWN: 1, 3] The article names ML scientists and AI security researchers as the intended users, with demonstrations for nonexperts as an added use. [KNOWN: 3]
- **The problem:** Existing tools test robustness across whole datasets; few help craft one tailored attack for a real scenario. [KNOWN: 1]
- **What goes in:** A model and a chosen attack type. [KNOWN: 1]
- **What happens:** The user adjusts and evaluates attacks interactively; models and attacks are swappable across ML frameworks. [KNOWN: 1, 3]
- **What comes out:** An evaluated attack against that model. [KNOWN: 1]
- **Where humans act:** Central: it is built for a person to drive. [KNOWN: 1]
- **What it is not:** Not automated mass testing (that is Photon). [KNOWN: 1, 2]
- **Example:** The article changes an image of a minivan so a classifier calls it a sports car, then tunes an attack on a face recognition model until the change is hard to see. [KNOWN: 3]
- **Unknown:** Code, availability.

## How it works
1. Interactive, modular attack and model interfaces. [KNOWN: 1, 3]
2. Built on two open-source libraries: Streamlit for the web interface and the Adversarial Robustness Toolbox (ART) for attacks and models. Models can come from Keras, PyTorch, TensorFlow or MXNet. [KNOWN: 3]
3. It reads each attack's parameters from the code and fills in the interface automatically. [KNOWN: 3]

## Outside-in signals
- Named on the CAISER page as an "interactive adversarial toolbox". [KNOWN: 2]
- Funded by ORNL's Laboratory Directed Research and Development program. [KNOWN: 3]

## What stands out (interpretation)
Our reading: Lantern and Photon look like two halves of one approach, a human-driven workbench and a machine-scale search. The CAISER page lists them side by side and doesn't say how they relate. [INFERRED]

## Related
- [Photon](photon.md). [KNOWN: 2]

## Known / Inferred / Unknown
- KNOWN: Purpose, design, underlying libraries, funding.
- INFERRED: Pairing with Photon.
- UNKNOWN: Code and release.

## Sources (accessed 2026-11-21 unless noted)
1. https://www.ornl.gov/publications/lantern-an-interactive-adversarial-ai-workbench/ (ORNL publication page); supports: purpose, venue, date
2. https://www.ornl.gov/center-for-artificial-intelligence-security-research/ (CAISER page); supports: tool naming
3. https://csiac.dtic.mil/articles/lantern-an-interactive-adversarial-ai-workbench/ (CSIAC, the publisher's full text, written by the ORNL team; accessed 2026-12-22); supports: design, libraries, examples, funding

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22; the line at the top says what could not be reopened. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
