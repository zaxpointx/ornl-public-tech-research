Short brief, public code (security-adjacent: physical and nuclear security software). Independent research, not affiliated with ORNL. People by role only. Last checked: 2026-11-21.
Second fact-check: 2026-12-22. Name, activity numbers, languages and the hub's design updated; the project changed a lot in a month.

# OSCAR (Open Source Central Alarm and Response) and its zero-trust hub

- Repo: https://github.com/ORNL/oscar [1]
- Federation hub: https://github.com/ORNL/oscar-federation-hub [2]
- Camera emulator for testing: https://github.com/ORNL/Camera-emulator [3]
- Name: the README said "Open Source Central Alarm Monitoring" on 2026-11-21 and "Open Source Central Alarm and Response" on 2026-12-22. [KNOWN: 1]
- License: MPL-2.0 [KNOWN: GitHub API, 1, 2, 3]
- Status: active: 1,064 commits, latest 2026-12-22; 74 releases from v3.11.0 (2026-11-17) to v4.5.23 (2026-12-21). The GitHub repo was created 2026-11-02 but its commit history starts 2023-05-15. [KNOWN: GitHub API, 2026-12-22] The README calls it a research and development project still under active development, to be tested before field use. [KNOWN: 1]
- ORNL relationship (RULES 13): KNOWN: repos in the main ORNL org.
- Years visible in public sources: 2023 (first commit) to 2026

## Walkthrough (plain language)
- **What it is:** A central alarm station platform for radiation portal monitors (the detectors vehicles pass through at checkpoints), built on OpenSensorHub and packaged as a hardened Docker Compose deployment. [KNOWN: README, 1]
- **The problem:** Alarms from many portal monitors need one secure place to be seen and handled. [INFERRED from README]
- **What goes in:** Sensor and camera feeds from monitored lanes. [KNOWN: README; camera emulator, 3]
- **What happens:** OpenSensorHub modules store and serve data, a web viewer shows alarms, and a TLS gateway is the only published entry point (HTTPS, plus a port 80 redirect to it). [KNOWN: README]
- **What comes out:** An operator console. [KNOWN: README]
- **Where humans act:** Alarm operators; admins manage roles (admins, operators, viewers). [KNOWN: 2]
- **What it is not:** Not cyber research. It is security software engineering, included for its security design. [scope note]
- **Example:** The federation hub lets remote sites dial out to a self-hosted hub, so field sites open no inbound firewall ports. The hub now runs Headscale (a WireGuard mesh), Caddy for HTTPS, and Authentik for single sign-on and passkeys. [KNOWN: 2] It launched on Octelium on 2026-11-18 and replaced it on 2026-11-29. [KNOWN: 2, commit history]
- **Unknown:** Where it is used. Deployment locations are out of scope and were not pursued.

## How it works
1. PostgreSQL/PostGIS and the app stay on private Compose networks; only HTTPS and its port 80 redirect are published. [KNOWN: README]
2. A sibling repo holds a Playwright and fault-injection regression suite. [KNOWN: README table]

## Outside-in signals
- Published on GitHub in November 2026, with releases almost every day since: the most active ORNL security-related code on GitHub at the moment. [KNOWN: dates; INFERRED: the ranking within this atlas]
- The viewer ships in 11 languages, up from the four (English, Spanish, French, Greek) seen on 2026-11-21. [KNOWN: README] That suggests users outside the US. [INFERRED]

## What stands out (interpretation)
Real zero-trust and hardening patterns (outbound-only tunnels, private networks, unprivileged containers, SSO roles) in readable Docker Compose. Very relevant to a networking and Linux student.

## Related
- [Live Data Server](../../../projects/live-data-server.md): another small ORNL service with authenticated access. [INFERRED: comparison only]

## Known / Inferred / Unknown
- KNOWN: Architecture, license, activity.
- INFERRED: Ranking, users outside the US.
- UNKNOWN: Deployments (out of scope).

## Sources (accessed 2026-11-21 unless noted)
1. https://github.com/ORNL/oscar (GitHub repo, README and API); supports: architecture, releases
2. https://github.com/ORNL/oscar-federation-hub (GitHub repo README); supports: zero-trust design, the Octelium to Headscale change
3. https://github.com/ORNL/Camera-emulator (GitHub repo README); supports: test tooling

## Verification
Sweep 1 done on 2026-11-21: each load-bearing source above was fetched that day unless it is marked as seen in a search result. Sweep 2 (an independent re-read) was done on 2026-12-22; the line at the top says what could not be reopened. This project is listed in [cyber-catalog.csv](../cyber-catalog.csv). See the [cyber atlas verification notes](../verification.md).
