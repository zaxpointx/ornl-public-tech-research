# Has anyone already published this? Prior-work check

Checked 2026-12-22 on the public web, with no logins and no contact with anyone. All links were accessed that day. "Not found" means these searches did not find it. It does not prove we are first.

## Short answer

- The exact test was **not found**: nobody we found reran this benchmark on clean ROAD driving with the attack labels pasted on. Whether someone has is [UNKNOWN]; the searches are listed below.
- The idea behind the test is old. Seizure researchers did nearly the same thing in 2003, also with 19 fake label sets. [KNOWN]
- A 2026 paper already explains why slowly drifting scores can get a high AUC by luck. [KNOWN]
- The result is useful, but it covers one detector well, one partly, and two not at all. Some README wording is too strong. [INFERRED from the lab's own files]

## The fairest statement (under 120 words)

> We reran ORNL's public online CAN benchmark on ROAD and matched its published results for the clustering detector. We then gave 19 sets of attack-free dyno driving the same attack intervals as fake labels. For four of five attack types, the published average AUC fell inside the middle 90% of those clean-data scores. Reverse-light-off sat above all 19, which can happen by luck when checking five types. So for this setup, these AUCs alone are weak evidence that the detector senses the attacks. It may still work. The clean-data ranges are wide, the sets reuse nine recordings, our preprocessing is a reconstruction, and only one car was tested. Changing driving phases are a likely cause, not a proven one.

## What is new and what is not

**Already published, general idea**

- Move the event labels onto event-free data, rescore, and see if the real score stands out. Andrzejak and others did this for seizure prediction in 2003. Their impressive-looking score fell inside the range from 19 fake sets. [KNOWN, abstract: [AES 2003](https://aesnet.org/abstractslisting/put-your-seizure-prediction-statistics-to-the-test--the-method-of-seizure-time-surrogates)]
- A score that drifts can get a high AUC with no skill. For a random walk and one short anomaly mid-series, the chance of an AUC of 0.7 or more is about 23%. Picking the best of several runs makes it worse. [KNOWN: [arXiv 2607.11969](https://arxiv.org/abs/2607.11969), v3, Table 1]. That model is not our setup, since our attack intervals are long, so it supports the idea and not our numbers. [INFERRED]
- Random or simple detectors can look excellent under a scoring rule called point adjustment. [KNOWN: [Kim et al.](https://arxiv.org/abs/2109.05257), abstract; [Sarfraz et al.](https://arxiv.org/abs/2405.02678), full text]. That is a different flaw. ORNL used plain AUC on windows, not point adjustment. [KNOWN]
- Popular time-series benchmarks have been called flawed since 2020. [KNOWN: [Wu and Keogh](https://arxiv.org/abs/2009.13807), abstract]

**Already published, about CAN**

- Models can learn quirks of a CAN dataset instead of attacks. [KNOWN: [Lazeski et al., VehicleSec 2026](https://www.usenix.org/system/files/vehiclesec26-lazeski.pdf), limited to per-frame detection; [frame-level shortcut study, 2026](https://doi.org/10.1016/j.array.2026.101112), abstract, on two other datasets]
- Recording conditions, such as a parked car or a test bench, can create these quirks, and results from one dataset may not carry over. [KNOWN: [Koltai et al.](https://arxiv.org/abs/2606.30430), which includes ROAD]
- Scores often rise when the test attacks were built from the same clean traces used in training. In one study that held for 8 of 16 models on one dataset and 12 of 15 on another. [KNOWN: [can-sleuth](https://doi.org/10.1007/s10207-025-01038-8), section 7.4]
- Public CAN datasets, ROAD included, are not interchangeable. [KNOWN, abstract: [Pali et al.](https://www.usenix.org/conference/vehiclesec26/presentation/pali-poster)]

**Not found elsewhere, so possibly new**

- Clean-driving score ranges for this ORNL benchmark.
- The pre-injection check, which scores the part of each attack recording before the attack starts.
- An outside rerun that matches the published clustering-detector table. Someone did ask how to reproduce it in a [GitHub issue](https://github.com/pmoriano/benchmarking-unsupervised-online-IDS-masquerade-attacks/issues/1) in August 2026, but reported no result. [KNOWN]

Best description: a known kind of control, applied to a benchmark where we found no earlier use of it. [INFERRED]

## Does the paper already admit this?

Partly. We read [arXiv v3](https://arxiv.org/abs/2406.13778) and the [accepted journal manuscript](https://www.osti.gov/servlets/purl/3019960) (JISA 98, 104392, 2026). The publisher's own page returned an error, so the final typeset copy was not compared.

What the authors do say [KNOWN]:

- The detectors are not effective against every attack type. This is in the abstract.
- Some AUCs fall below 0.50, and they read that as trouble detecting those attacks.
- Their limits include one dataset, few masquerade attacks, no moving-vehicle test and default settings.

What they also claim [KNOWN]:

- The clustering detector (Moriano22) performs best overall, based on a 0.73 average of its best scores across window settings.
- Coolant and correlated attacks are the easiest to detect.
- The clustering detector shows greater robustness on the other four attacks.

A clean-data baseline, error bars on the AUCs, or a warning that driving phases could move the scores: not found in either version. Driving context comes up only in describing how Ganesan17 groups signals. So our result does not contradict their main caution. It weakens the ranking and the robustness claim. [INFERRED]

## Is a 19-set null enough?

Enough to say "not clearly above clean driving." Not enough to say "the same as chance."

- With 19 sets, the smallest possible one-sided p is 0.05. If 0 of 19 clean sets beat a score, the true rate could still be as high as about 18% (95% exact interval). [INFERRED, our arithmetic]
- The headline 0.73 was matched or beaten by 2 of 19 clean sets. The true rate could be about 1% to 33%. [INFERRED, our arithmetic on `results.json`]
- The ranges are wide. The middle 90% for coolant runs from 0.22 to 0.74, so a fairly good detector could hide inside it. [KNOWN, `results_null.csv`]
- One odd attack type is normal. In 9 of the 19 clean sets, at least one type fell outside the range of the other 18. [INFERRED, our check on `results.json`]
- Averaged over all five types, the published score is 0.544. 3 of 19 clean sets did as well or better. This check was added afterward. [INFERRED]
- The sets share nine recordings, so they are not 19 independent drives. [KNOWN, README]

## Evidence against a stronger claim

- **Two detectors were never tested against clean data.** The Distribution and Ganesan17 columns have no null, so "the published numbers" is too broad. [KNOWN, README]
- **One published score did stand out.** The correlation detector's correlated-attack score was above all 20 clean sets on the smaller grid. It may be luck or a real detection. [KNOWN result, UNKNOWN cause]
- **"About as big" does not fit the correlated attack.** Its published 0.35 is below 0.5. It is inside the full-grid range but below the smaller-grid range. [KNOWN]
- **Driving phase is a guess about the cause.** No test here isolated it. [INFERRED]
- **Newer trained detectors report much higher scores on these attacks**, with mean AUC from 0.831 to 0.999. [KNOWN: [PhantoMasq](https://arxiv.org/abs/2611.26094)]. So nothing here says ROAD attacks are undetectable. Its authors note they trained and tested on different parts of the same recordings. Whether it would pass our control is [UNKNOWN].

## What the lab README should change

1. Say "the clustering (AHC) column of Table 2" wherever it says "Table 2 is mostly inside the clean-data null."
2. Under Limits, "that case is explained by its own pre-injection segments" is too strong. Use "is matched by." The segments are shorter, have no matched null, and their 0.597 is not unusual against the Q1 null (p 0.10).
3. In result 3, note that the speedometer match (0.49 and 0.49) is just two scores near 0.5, so it says little.
4. Replace "cannot be separated from label geometry plus driving-phase drift" with "were not clearly separated from clean driving with the same labels." Mark driving phase as inferred.
5. Next to the p values, say that inside the range does not mean no detection, and give the 18% figure.
6. Add the 2003 and 2026 papers above as the source of the general idea.
7. Add the journal manuscript. Its clustering-detector column prints the same means, minima and maxima.
8. Add the August 2026 GitHub reply. The owner confirms the preprocessing module isn't in a public repository and says to use ROAD's translated CSVs, interpolated at 100 Hz. The lab's hold-last-value rule matches the printed results better than linear interpolation. The reply does not name the training recording. [KNOWN]

## Search log, 2026-12-22

| Where | Search | Result |
|---|---|---|
| OpenAlex | Papers citing the benchmark | 8. Titles read. No rerun or critique found |
| Semantic Scholar | Papers citing the benchmark | 6, all also in OpenAlex. Several tries were rate limited first |
| OpenAlex | Papers citing the ROAD paper | 187 listed. All titles read, about a dozen abstracts. No clean-data null found |
| arXiv | masquerade + "controller area network" | 12. No critique of this benchmark |
| arXiv | CAN + "intrusion detection" + shortcut | 3, none about CAN bus |
| arXiv | CAN intrusion detection + reproducibility | 3 counted, 1 title shown, a new detector |
| arXiv | CAN intrusion detection + "false positive" | 5, all detectors |
| arXiv | anomaly detection + permutation + time series + benchmark | 2, neither relevant |
| arXiv | time series anomaly detection + random + flawed | Failed, rate limited. Not an empty result |
| arXiv | anomaly detection + autocorrelation + ROC | Failed, rate limited. Not an empty result |
| Web | Critiques of CAN datasets, ROAD, random or trivial baseline | Lazeski, Pali, Koltai, can-sleuth. No ROAD null |
| Web | Replication or critique of the paper by title | Only the paper itself |
| Web | ROAD, benign driving, session confound, AUC near chance | Not found |
| Web | NDSS AutoSec and VehicleSec, CAN evaluation pitfalls | Same CAN papers as above |
| Web | IEEE, driving context, capture split, label leakage | Same CAN papers. No driving-phase confound study |
| Web | The clustering detector failing on benign driving | Not found |
| Web, extended | ROAD clean data relabelled with the attack interval | Not found |
| Web | Random baselines in time-series anomaly detection | Kim et al., arXiv 2607.11969 |
| Web | Flawed benchmarks, simple baselines | Wu and Keogh, Sarfraz et al. |
| Web | Chance level for time-series metrics | [Bhattacharya et al.](https://arxiv.org/abs/2409.13053), about point adjustment |
| Web | Circular shift nulls for autocorrelated data | General statistics papers, none on AUC with interval labels |
| Web | Placebo or sham labels on attack-free data | Not found |
| Web | Seizure prediction surrogates | Andrzejak et al. 2003 and later work |
| GitHub | Issues on the benchmark repository | 1, described above |

Gaps: IEEE Xplore and Google Scholar were not searched directly. Most citing papers were judged by title only. The [CANDLe](https://doi.org/10.1007/978-3-032-42936-0_20) benchmark paper cites this work, but no abstract was available, so its contents are [UNKNOWN].
