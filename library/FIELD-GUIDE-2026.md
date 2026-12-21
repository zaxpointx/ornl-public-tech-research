# Building and securing software in 2026

How people are really doing it, as of 2026-12-21. The classics on the [bookshelf](README.md) still hold. This page covers what changed. Every source was opened on 2026-12-21 unless a line says otherwise. It will age fast, so recheck anything here after about March 2027.

## The short version

Writing code got cheap. Knowing whether it's right, and keeping your build pipeline from being turned against you, is now the hard part. [INFERRED from everything below]

## How people build now

- **Agents are normal, trust is not.** In Stack Overflow's 2026 survey of 30,903 people, 66% use coding assistants or agents and 26% use automated agent workflows. About 7% trust AI output for important work decisions, while 48% trust it when they can easily check it. [KNOWN, through a news report: [The Register, 2026-10-10](https://www.theregister.com/a/5301662)]
- **Nobody has a clean number for the speedup.** METR's early 2025 trial found experienced developers were 19% slower with AI. Its follow-up leaned toward a speedup, but the ranges included zero, and METR calls the data unreliable because many developers refused to work without AI. METR thinks a speedup is now likely but can't say how big. Distrust anyone quoting one confident figure. [KNOWN: [METR, 2026-02-24](https://metr.org/blog/2026-02-24-uplift-update/)]
- **Specs help you think, but they're not proof.** A study of 88,052 pull requests found no fewer defects when a change was tied to a spec or ticket. The catch: it mostly measured links to tickets, and it says spec-driven tools themselves remain untested. [KNOWN: [Hill, ESEM 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.84/LIPIcs.ESEM.2026.84.pdf)]
- **"Fixed" often isn't.** Researchers looked at 74 agent-written security pull requests. Only 15 of 55 claimed fixes held up as real repairs. When the warning was plausible, 15 of 18 fixes worked. The bigger problem was changing code for warnings that probably never applied. None of the 22 replies saying "fixed" pointed to a test. It's a small study, but the lesson is cheap to use. [KNOWN: [arXiv 2612.25697](https://arxiv.org/abs/2612.25697)]
- **A rejected agent change isn't always a bad one.** Researchers read 717 cases by hand. Among the rejected ones, 35.7% were clear agent failures, 31.2% were workflow problems and 33.1% had no visible reason. [KNOWN: [arXiv 2605.22534](https://arxiv.org/abs/2605.22534)]
- **The harness is getting serious attention.** The harness is everything around the agent: rules, tools, tests, permissions and review. A 2026 concept paper describes it as how teams govern agents, but doesn't test that. [KNOWN: [arXiv 2609.00252](https://arxiv.org/abs/2609.00252)]

## What changed in security

- **AI finds and exploits real bugs.** Anthropic reported in April that its Mythos Preview model found a 27-year-old OpenBSD bug and, with no human help after the first prompt, found and exploited a 17-year-old FreeBSD one. This is the vendor describing its own model. [KNOWN as the vendor's claim: [Anthropic, 2026-04-07](https://red.anthropic.com/2026/mythos-preview/)]
- **Models from earlier in the year struggled at defense.** A March benchmark planted 22 critical bugs. GPT-5.2, Claude Sonnet 4.5 and Grok 4.1 could not reliably find and patch them on their own. [KNOWN: [ZeroDayBench](https://arxiv.org/abs/2603.02297)]
- **A patch is now a map for attackers.** Models can compare old and new code and work out the bug that was fixed. In a vendor test on 18 Firefox patches, one built 8 working exploits against the browser's JavaScript engine run by itself, not the whole browser. Slow updating is riskier than it was. [KNOWN as the vendor's claim: [Anthropic, N-days](https://red.anthropic.com/2026/n-days/)]
- **Hard walls beat speed bumps.** The same team argues that defenses which only make an attack tedious may get much weaker, because a model doesn't get bored. Defenses that truly block still matter. [KNOWN as the vendor's view: [same April post](https://red.anthropic.com/2026/mythos-preview/)]
- **It may not end in disaster.** One economic model finds that losses grow slowly if fixes ship as fast as flaws are found, and grow with attacker ability if they don't. It's a model, not a measurement. [KNOWN: [arXiv 2612.16331](https://arxiv.org/abs/2612.16331)]

## The break-in every builder should study

On May 11, 2026, an attacker published 84 bad versions of 42 TanStack packages in about six minutes, without stealing a password or npm token.

1. They opened a pull request from a fork. A workflow using `pull_request_target` ran their code with access to the project's shared build cache.
2. Their code poisoned that cache.
3. Later, a normal merge started the real release job. It loaded the poisoned cache, and the attacker's code pulled a short-lived publishing token out of the runner's memory.

The bad packages came from the project's real pipeline. TanStack says provenance, SLSA, OIDC and 2FA "all worked as advertised and still didn't stop this attack". A signature proves where a package was built. It doesn't prove the build was clean. [KNOWN: [postmortem](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem), [follow-up](https://tanstack.com/blog/incident-followup)]

What they changed: removed `pull_request_target`, removed caches from the affected workflows, pinned every action to a full commit hash, ended SMS 2FA, and moved to a pnpm version that waits before installing brand-new releases. [KNOWN: [follow-up](https://tanstack.com/blog/incident-followup)]

It happened again in August, bigger. A worm called ChainDrop hit at least 444 npm packages in under four hours (counts vary). The best-known ones also came through the projects' real release process with valid provenance. It left startup hooks for both Claude Code (`.claude/settings.json`) and VS Code (`.vscode/tasks.json`), so just opening an infected project could run it. In the version Unit 42 took apart, only the VS Code hook actually worked. [KNOWN: [StepSecurity](https://www.stepsecurity.io/blog/chaindrop-npm-worm), [Unit 42](https://unit42.paloaltonetworks.com/chaindrop-npm-worm-analysis/)]

## Rules I would build by

These are recommendations drawn from the evidence above. [INFERRED]

1. **Ask for proof, not a promise.** An agent that says "fixed" must show a test that failed before and passes now, or an equal before-and-after check for things like settings. If a key or password leaked, revoke and replace it right away instead.
2. **Write acceptance checks before the code.** Keep the spec short and make each line something a machine can check.
3. **Question the warning first.** Before fixing a scanner result, show that it applies. Bad fixes to fake problems break things.
4. **Keep changes small enough to read.** If you can't explain the diff, don't merge it.
5. **Treat workflow files like production code.** Pin actions by hash, avoid `pull_request_target`, and never share a cache between untrusted pull requests and releases.
6. **Wait a few days on new package versions,** except for security fixes, which should go in quickly.
7. **Check agent and editor config in a repo before opening it with an agent.** Hooks and tool settings are code.
8. **Give agents the least access that works.** Make them stop before anything that can't be undone. The [CISA and partners guide](https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai) covers privilege creep, and [AISVS chapter 9](https://github.com/OWASP/AISVS/blob/main/1.0/en/0x10-C09-Orchestration-and-Agentic-Action.md) turns it into checks.
9. **Assume anything an agent reads could be giving it orders.** Goal hijacking is first on [OWASP's agent top 10](https://genai.owasp.org/top-10-for-agentic-applications-2026/).

## Try it this week

Take one small app you own. Have an agent review it for security, then make it prove each finding with a failing test before it may fix anything. If it finds a live key or password, skip the test and replace the key first. Count how many findings were real. That number teaches you more than any survey.

## Not settled

- How much faster agents make a skilled developer. [UNKNOWN]
- Whether spec-driven tools reduce bugs. [UNKNOWN]
- Whether defenders or attackers gain more from AI over the next few years. [UNKNOWN]
- The full CISA guide blocked automated reading. It was [revised on December 11](https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services) to cover harnesses. Only its official pages and a [law firm summary](https://www.crowell.com/en/insights/client-alerts/american-and-allied-cyber-agencies-issue-first-joint-guidance-on-securing-agentic-ai) were read.
