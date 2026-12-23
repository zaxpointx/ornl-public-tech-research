# CAISER and related ORNL AI security papers

Independent research, not affiliated with ORNL. Public sources only; people by role only. Checked 2026-12-22.

## The short answer

CAISER is ORNL's Center for Artificial Intelligence Security Research. It looks for ways to break AI systems so they can be fixed. [KNOWN: [CAISER page](https://www.ornl.gov/center-for-artificial-intelligence-security-research/)] Its page names two tools and one test range, and no papers. The rest of the public trail is papers.

This page is not a complete list. CAISER publishes no project list that we found, and many papers say only "ORNL". Each entry says how strong the CAISER link is:
- **Named:** ORNL, the paper or the publisher's record (Crossref) says CAISER.
- **Likely:** CAISER's research lead or director is an author, but the paper names only ORNL. [INFERRED]
- **Unconfirmed:** it is ORNL AI security work and nothing we read ties it to CAISER. [UNKNOWN]

Nothing here was run. Results are the authors' own. "Clever part" and "What to reuse" are our reading. [INFERRED]

## Tools and test range CAISER names

- [Photon](briefs/photon.md) searches for the attacks that work best against an AI model, using the Frontier supercomputer.
- [Lantern](briefs/lantern.md) lets a person try attacks on a model by hand.
- Cybersecurity Operations Research Range tests AI-powered defenses. ORNL described an [AI/ML cyber range](briefs/ai-ml-cyber-range.md) in 2021. Whether they are the same range is [UNKNOWN].

## Attacks on AI that sees

### HiPS: make an AI miss one object
- **What it does:** changes a photo slightly so a captioning AI leaves out one object and still describes the rest normally. [KNOWN: [paper](https://arxiv.org/abs/2410.13010)]
- **Clever part:** most attacks force a totally wrong answer, which people notice. This one aims for a believable answer with one thing missing.
- **How it works:** it attacks CLIP, a public image model that other AI systems use as their eyes. The change then carries over to CLIP-Cap, a captioning model.
- **Result:** with the stronger attack method, the version that uses object labels removed the target 88% to 94% of the time and kept the other objects every time. [KNOWN: paper, section 5, table 1]
- **Limits:** 50 images and one captioning model. CLIP-Cap is built on CLIP's own image encoder, so this does not show the attack works on unrelated models. The authors say their scoring can miss bad grammar and invented objects.
- **What to reuse:** when you test an AI, check for what it left out, not only for wrong answers.
- **CAISER link:** likely. **Code:** none found.

### 3D patches: printed patterns that work from many angles
- **What it does:** builds a printable pattern meant to fool an object detector as the camera moves around it. [KNOWN: [paper](https://www.osti.gov/biblio/3376475)]
- **Clever part:** it builds the 3D model from ordinary photos, about 80 in their tests, instead of needing a ready-made one. A person still does some setup.
- **Result:** in simulation, patches stopped a YOLOv8 detector from calling a vehicle a vehicle in 92% to 98% of views, when trained and tested on the same model. Making it vanish completely worked in only 31% to 59%. Both usually dropped on a different model. [KNOWN: paper, tables 1 and 2]
- **Limits:** two scenes, a digital vehicle and a model truck. The authors call the physical tests mostly qualitative.
- **What to reuse:** test a vision system from many viewpoints, not one still image.
- **CAISER link:** likely. **Code:** none found.

### From research to reality: a book chapter
- **What it covers:** why attacks and defenses that work on flat, still images often fail in a moving 3D world, and how to study them more realistically. [KNOWN: [ORNL page](https://www.ornl.gov/publications/bridging-the-gap-from-research-to-reality-methods-for-fortifying-mitigation-measures-against-adversarial-ai/)]
- **Limits:** we read only the abstract. The chapter is in a Springer book, DOI [10.1007/978-3-031-99447-0_21](https://doi.org/10.1007/978-3-031-99447-0_21).
- **CAISER link:** likely.

## Attacks on AI that reads

### Compound data poisoning: a small amount of bad training data
- **What it does:** plants a hidden trigger in a text classifier by changing a little of its training data. [KNOWN: [paper record](https://www.osti.gov/biblio/2480059)]
- **Clever part:** it combines two simple tricks, wrong labels and a chosen trigger phrase, so very little data has to change.
- **Result:** about 90% attack success while poisoning 0.5% of the training set. [KNOWN: abstract]
- **Limits:** tested on BERT with movie and product reviews, not on today's large chat models. Defenses are left as future work.
- **What to reuse:** know where training data came from, because a tiny bad share can matter.
- **CAISER link:** likely. **Code:** none found.

### Semantic Stealth
Already covered: an AI writes natural-sounding sentences that flip a sentiment classifier. See the [card](../../cards/semantic-stealth-caiser.json).
- **CAISER link:** named. The [publisher's record](https://api.crossref.org/works/10.1145/3689932.3694758) lists the center for four of the five authors.

### LLMs as adversarial engines
- **What it argues:** use large language models to write many kinds of attack text, so defenders can test and harden other AI models. [KNOWN: [paper](https://arxiv.org/abs/2410.18215)]
- **Limits:** a position paper, so it is an argument with no new experiment. The authors warn about computing cost and about attacks that only fit one model.
- **CAISER link:** named. All three authors list the center.

## Privacy and identifying models

### Membership inference: was this record used in training?
- **What it does:** tests how well attackers can tell whether one item was in a model's training data when their own practice data looks different. [KNOWN: [paper record](https://www.osti.gov/biblio/2538186)]
- **Clever part:** earlier tests often assume the attacker's data matches. This one breaks that assumption in five ways.
- **Result:** there is no single answer. Adding noise hurt the LiRA attack a lot, while blanking out patches barely mattered. With very different labels, LiRA did worse than guessing, but the simpler ML-Leaks attack did better than LiRA there. That gain was small, and LiRA was stronger in the other tests. [KNOWN: paper, section IV]
- **Limits:** image data only. The authors suggest this could help groups that train a model together, but they did not show that.
- **What to reuse:** a privacy test that uses one attack can give false comfort. Try more than one.
- **CAISER link:** likely. **Code:** none found.

### LLM fingerprinting: which AI is behind this app?
- **What it does:** works out which language model is answering by asking it a few chosen questions, and tests a way to hide it. [KNOWN: [paper](https://arxiv.org/abs/2508.09021)]
- **Clever part:** a learning program picks the best three questions as a set, instead of a person guessing them.
- **Result:** 93.89% accuracy with three questions, against 82.22% for three random ones from the same pool. For defense, a second model rewords the answers. Against LLMmap, an existing fingerprinting tool, that cut accuracy from 90-100% to 5-45%, depending on the model. The defense was not reported against the three-question attack. [KNOWN: paper]
- **Where it ran:** 2025 ACSAC Workshops, DOI [10.1109/ACSACW69556.2025.00057](https://doi.org/10.1109/ACSACW69556.2025.00057).
- **Limits:** only nine models were tested, and it needs retraining for new ones. Rewording also changes the exact text of the answer.
- **CAISER link:** unconfirmed. **Code:** none found.

## AI and malware

### Adversarial Binaries: a survey of AI-altered programs
- **What it covers:** research on using AI to change a malicious program, without breaking it, until a detector misses it. [KNOWN: [paper record](https://www.osti.gov/biblio/2587493), DOI [10.1145/3706573](https://doi.org/10.1145/3706573)]
- **Main lesson:** the results are hard to compare, because each study uses different data, targets and checks. Many also don't show clearly that the changed program still works.
- **What to reuse:** when a detector claims to resist evasion, ask which data was used and who checked that the samples still ran.
- **Limits:** a survey, not a new tool. We keep it at that level and give no evasion steps.
- **CAISER link:** named. The [publisher's record](https://api.crossref.org/works/10.1145/3706573) lists CAISER for both authors. The manuscript also says it came from an independent study at the University of Tennessee.

### Living Off the LLM: malware that borrows the AI on your computer
- **What it warns about:** as computers ship with their own AI models, malware could ask the local model to write its harmful code. That leaves less for a scanner to find in the original file. [KNOWN: [paper](https://arxiv.org/abs/2510.11398)]
- **Defenses it suggests:** log and filter prompts and outputs, alert on odd use, limit which tools the model can reach, and let people turn off code generation.
- **Limits:** a feature article with one small demonstration. It is a warning, not a measurement of real attacks.
- **Where it ran:** IEEE Security & Privacy, the magazine, volume 24, pages 15 to 20, May 2026, DOI [10.1109/MSEC.2026.3659035](https://doi.org/10.1109/MSEC.2026.3659035). [KNOWN: Crossref record]
- **CAISER link:** unconfirmed. The paper credits ORNL's "Emerging and Cyber Security Technologies initiative".

### PolyConv and polyglot files
Already a lead: finding files that are valid as two types at once, which can slip past upload checks. See `polyconv` in [discovery/leads.csv](../../discovery/leads.csv). CAISER members presented on polyglot files at a 2024 summit. [KNOWN: [ORNL story](https://www.ornl.gov/news/ai-researchers-are-challenging-science-behind-securing-ai-systems/)]
- **CAISER link:** likely.

## Testing AI systems you might build

### FATHOMS-RAG: test a system that answers from documents
- **What it does:** gives a document question-answering system 93 questions about eight papers, then scores its answers. RAG means the AI looks things up before it answers. [KNOWN: [paper record](https://www.osti.gov/biblio/3384997)]
- **Clever part:** it separates "I don't know" from a confident wrong answer. Only the second counts as made up.
- **Result:** a basic text-only setup scored 0.19 to 0.32 out of 1 and made things up on 44% to 75% of questions. It could not read tables or images, which many questions needed. Adding text recognition raised scores to 0.28 to 0.40. Commercial models scored 0.71 to 0.82 and still made things up 20% to 31% of the time. They did worst on questions needing several documents. [KNOWN: paper, table II]
- **Limits:** a small set about AI papers. The commercial models were given the documents in a different way, so it is not a pure model-against-model test. [INFERRED from the setup] An answer missing one key phrase counts as made up if it is stated as fact.
- **What to reuse:** the scoring idea. It rewards a system for admitting it doesn't know.
- **One thing to try:** score 20 of your own questions as right, wrong or "said it didn't know".
- **CAISER link:** likely. **Code:** [Sam-Hildebrand/FATHOMS-RAG](https://github.com/Sam-Hildebrand/FATHOMS-RAG/tree/e0717aa780bacaea1e4d296628e877e38e196e34), linked from the paper. It is on a personal account, not an ORNL one, and GitHub detects no license, so ask before reusing the code. [KNOWN: GitHub API, 2026-12-22]

## Small devices and long-term risk

Already covered as cards:
- [Compounded size reductions](../../cards/compounded-size-reduction-robustness.json): shrinking a model generally makes it easier to attack. CAISER link likely.
- [Federated TinyML intrusion detection](../../cards/federated-tinyml-ids.json): CAISER link unconfirmed.
- [Rogue AI monitoring](../../cards/rogue-ai-monitoring.json): warning signs to track over time. CAISER link likely.
- [StreamToxWatch](../../cards/streamtoxwatch-scaffold.json): an unfinished code outline with no ORNL link shown.

The autonomous cyber defense papers are with [Cyberwheel](../../projects/cyberwheel.md).

## How this list was made

- Read the CAISER page and three ORNL stories in a normal browser. ornl.gov refused our script, and we did not work around that.
- Compared the 11 papers ORNL lists for CAISER's research lead, and OSTI records for its lead and director, with all four atlases.
- Ran topic searches on OSTI and the web. This will miss papers by other staff that don't name CAISER.
- Searched GitHub for nine of the papers. Only FATHOMS-RAG turned up.
