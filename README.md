# WCASET 2026 — When Should Forecast Information Influence Thermal Control?

Imad Maalouf, ENSAM, Moulay Ismail University, Morocco. ORCID 0009-0008-9545-8474.

Scope: direct TD3 baseline, bounded residual TD3 (V1), future-information representation (V2), and a preliminary offline paired cooling-pulse diagnostic. No advanced V3 mechanism or real-data experiments are included.

## Research materials
The complete conference package (LaTeX, compiled manuscript, original notebooks, figures, evidence and reproduction scripts) is archived in the author's [Drive folder](https://drive.google.com/drive/folders/1ZNef3Qi569pRSN3XRxwMhmU8XrWiP_PS). Access to the archive depends on Drive permissions. This repository is being populated; the paired diagnostic script is included here. Extract the complete package at the repository root before running `python evidence/paired_authority.py`. See the README inside that package for dependencies and validation.

## New result
Across 2,867 in-band PID-visited states from 21 synthetic hard-benchmark episodes, 13 states had a predicted upper-band crossing under exact future disturbances but not under persistence. A fixed +8-point first-step cooling pulse followed by PID reduced expected time outside the band by 2.452 min over a 30-minute horizon in those states, with extra effort. Evaluation uses 16 paired process-noise draws per state. This is a local conditional result, not an online authority policy or evidence of general superiority.

## Integrity
Historical TD3 results are archived outputs, not newly replicated full training runs. AI assistance was used in preparing the research materials; conference eligibility and anonymization requirements must be verified.
