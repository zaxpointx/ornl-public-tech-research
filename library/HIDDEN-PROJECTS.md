# Lab projects almost nobody talks about

Photon-style ideas from national labs and the big science around them, picked for one reason: each has a trick worth stealing. "Hidden" and "cool" are an editor's opinion. Sources were opened on 2026-12-21 unless a line says otherwise. None of this code has been run here yet.

This is a list of outside projects, so only Photon belongs to the ORNL records in this repo. No affiliation with any lab.

## AI that attacks, so defenders can win

**Photon, Oak Ridge.** Software called DeepHyper normally searches for settings that make an AI better. Photon flips it to hunt for what makes an AI fail. Worker agents share what they find instead of reporting to a boss, and ORNL says it can run about 60,000 jailbreak prompts an hour on the Frontier supercomputer. No public code found.
*Steal this:* any optimizer becomes a bug hunter if you score failure instead of success. [KNOWN: [ORNL](https://www.ornl.gov/news/photon-framework-scales-ai-vulnerability-discovery), read for this repo in November and rechecked by a separate reviewer today]

**ALOHA, Pacific Northwest.** Describe a cyberattack in plain English and it rebuilds the attack in an isolated copy of the system, so defenders can test a fix and get attacked again. In a simulated water treatment plant, an attack with over 100 steps took three hours instead of the usual weeks, by PNNL's own estimate. It's built on Claude. No public code found.
*Steal this:* replay the attack after every fix. [KNOWN: [PNNL, 2026-01-08](https://www.pnnl.gov/news-media/generative-ai-speeds-cybersecurity-defenses)]

**HADES, Sandia.** Instead of kicking a hacker out, it quietly moves them into a cloned fake world where small details are wrong. The goal is to waste their time, make them doubt everything they stole, and get them to show their tools while working out what's real. From 2017, and still wild.
*Steal this:* make the attacker doubt their own data. [KNOWN: [Sandia Lab News](https://www.sandia.gov/labnews/2017/11/24/hades-uses-alternative-reality-to-mislead-hackers/)]

## Proving things without giving secrets away

**A zero-knowledge proof made of neutrons, Princeton and its plasma physics lab.** How do you prove a nuclear warhead is real without learning how it's built? Fire neutrons through two objects and compare them so that a match reveals nothing about the design. A 2016 experiment showed the comparison working on test objects, not real warheads.
*Steal this:* the safest secret is one your system never records. [KNOWN: [Nature Communications](https://www.nature.com/articles/ncomms12890), [OSTI on the original idea](https://www.osti.gov/biblio/1127356)]

**One AI model across three weapons labs.** Sandia, Los Alamos and Livermore trained a shared prototype language model while each lab's data stayed home. Only the model's weights moved. They used NVFlare, which is open source.
*Steal this:* move the learning, not the data. Weights can still leak information, so this lowers risk but doesn't remove it. [KNOWN: [Sandia](https://www.sandia.gov/labnews/2025/12/18/three-national-security-laboratories-one-ai-model/); the leak warning is INFERRED]

## AI with its hands on real machines

**Osprey, Berkeley Lab.** Lets an AI agent work with a particle accelerator. It writes the whole plan first, and a human must approve every hardware change. At the Advanced Light Source, a related system cut the setup time for one physics task about a hundredfold. The code is public, uses Claude Code as its agent harness, and includes a mock control system, so you can try it without an accelerator. You'd need access to an AI model, which can cost money, so set a spending limit first.
*Steal this:* plan, show the plan, get a yes, then act. [KNOWN: [code](https://github.com/als-apg/osprey), [paper](https://arxiv.org/abs/2508.15066), [experiment](https://arxiv.org/abs/2509.17255)]

**The AI X-ray scientist.** Researchers tuned an agent's instructions on a virtual copy of an X-ray machine, then ran the same setup on a real one, where it worked out how the sample was lined up in a small number of trials.
*Steal this:* build the fake machine first and work out the mistakes there. [KNOWN: [Nature Machine Intelligence, 2026](https://www.nature.com/articles/s42256-026-01261-5)]

**MADA, Livermore.** Give it a hand-drawn sketch of a fusion fuel capsule and a sentence about what you want. It writes the simulation and runs thousands of versions on some of the world's fastest computers. No public code found.
*Steal this:* one agent has the ideas, and a separate one runs the jobs. [KNOWN: [LLNL](https://www.llnl.gov/article/53216/llnl-pushes-frontier-fusion-target-design-ai)]

**URSA, Los Alamos.** An open source team of research agents that plan, write code and run it. You can install it today. Its own security page warns that it runs code with your permissions, so use a throwaway virtual machine.
*Steal this:* its honest [security page](https://github.com/lanl/ursa/blob/main/SECURITY.md). [KNOWN: [code](https://github.com/lanl/ursa)]

## Computers doing things they shouldn't be able to do

**An AI that decides in 50 billionths of a second.** The CMS experiment at CERN gets 40 million collision events a second and must throw almost all of them away. A tiny neural network on a reprogrammable chip scores each one for strangeness within 50 nanoseconds. The paper describes it running on a test setup beside the live detector. The tool that turns a model into chip firmware, hls4ml, is open source.
*Steal this:* when you can't store everything, put the judgment right at the source. [KNOWN: [paper](https://arxiv.org/abs/2411.19506), [hls4ml](https://github.com/fastmachinelearning/hls4ml)]

**Brain-like chips that do hard math, Sandia.** People assumed neuromorphic chips were only good for pattern spotting. Sandia got them solving the equations behind fluids and structures, using a brain circuit model published 12 years earlier that nobody had connected to that math. Sandia also has a public library, Fugu, for building spiking networks. I haven't confirmed that this result used it.
*Steal this:* old ideas from another field may already solve your problem. [KNOWN: [Sandia, 2026-01-15](https://www.sandia.gov/labnews/2026/01/15/brain-inspired-computers-are-shockingly-good-at-math/), [Fugu](https://github.com/sandialabs/Fugu)]

**Finding one stuck program among a million, Livermore.** When a job on a million cores freezes, you can't open a million debuggers. STAT asks every process what it's doing and groups the matching answers, and the odd one out is often your bug. Livermore says it even caught bad hardware.
*Steal this:* group first, then debug one from each group. It works on server logs too. [KNOWN: [LLNL](https://computing.llnl.gov/projects/stat-discovering-computers-code-errors), [code](https://github.com/LLNL/STAT); the log tip is INFERRED]

**Searching a supercomputer's files with tiny databases, Los Alamos.** GUFI copies the folder tree and puts a small database in each folder. Normal folder permissions still apply, so people can search without seeing what they shouldn't.
*Steal this:* let your data layout enforce your access rules. [KNOWN: [design summary](https://www.osti.gov/search/semantic:GUFI%20Grand%20Unified%20File%20Index), the SC'22 paper listed in its [docs](https://github.com/mar-file-system/GUFI/tree/main/docs), [code](https://github.com/mar-file-system/GUFI)]

## Security tools the labs give away

- **SCOT, Sandia:** a shared memory for a security team. It spots clues such as addresses in alerts and links every place they appeared. [KNOWN: [code](https://github.com/sandialabs/scot4)]
- **Wintap, Livermore:** one Windows agent that turns messy system events into a single clean data model you can query live. [KNOWN: [code](https://github.com/LLNL/Wintap)]

## Where I would start

1. **Osprey** with its mock connector. It's the best match for building with AI and doing it safely.
2. **GUFI's idea** as a weekend build: index a folder tree with SQLite and make permissions carry over.
3. **STAT's idea** on your own logs: group identical errors and look at the smallest group.
4. **ALOHA's loop** in your own lab: attack, fix, replay, using only the Cyber Learning Atlas labs, on your own isolated virtual machines with no internet access.

## Checked and left out

Digital Ants (PNNL) and the lab deployment details for MERU (PNNL) looked good, but their pages would not open, so they are not described here. [UNKNOWN]
