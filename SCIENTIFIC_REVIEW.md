# Scientific review — WCASET 2026

## What is supported

| Finding | Evidence | Scientific contribution |
|---|---|---|
| Direct TD3 underperforms PID in the tested implementation | NB01 cell 29, IAE 4.861857 vs 69.995761–103.114319 | Negative result motivates retaining feedback; not a general ranking of TD3 and PID. |
| Reactive residual explains most of the observed absolute contrast | NB02 cell 26, IAE 4.552636 → 2.535354 → 2.449908 | A reactive learned comparator distinguishes the large descriptive reactive contrast from the small forecast contrast (95.94% and 4.06% of observed absolute reduction). Not a causal decomposition. |
| Forecast sensitivity is small in one fixed-profile test | NB02 cell 29, endpoints 2.697982 and 2.703762 | +0.214% endpoint variation; no general robustness claim. |
| Information configurations matter | NB04 cells 14,15,22; risk oracle IAE changes −1.99%, −5.32%, −9.66% vs reactive | Diagnostic evidence for consequence-oriented information; quality and representation confounded. |
| Larger correction is not necessarily useful | V2 hard: 58.39% reactive, 63.86% disturbance, 77.47% risk; IAE changes 0, +4.15%, −9.66% | Motivates state-dependent information authority, does not measure or implement it. |

## Positioning against prior work
The supplied corpus already contains solar prediction, constrained MPC, thermal RL and tracking/effort comparisons. Residual RL and decision-oriented prediction also predate this study. The defensible increment is the joint synthetic experimental analysis of reactive residual versus forecast-informed residual control, alternative information configurations and requested correction magnitude. The literature review is not exhaustive, and global priority cannot be established without a targeted independent search for HVAC residual RL with forecast ablation, matched information quality and decision-value analysis.

## Remaining gaps
1. Match exact and noisy inputs across disturbance, thermal and risk representations; independent random streams.
2. Multiple independent training seeds with uncertainty intervals and paired evaluation. Current seed/scenario episodes are not independent training replications.
3. Tune the comparator objectives jointly; new IAE-tuned PID and matched LP-MPC now provide stronger synthetic references, but model and objective assumptions differ from TD3.
4. Extend the paired fixed-pulse diagnostic to independently trained reactive/predictive policies, matched forecast quality, and closed-loop decision rules. V2 does not establish online authority.
5. Standard-to-hard transfer without retraining; validation in a measurement-calibrated simulator; physical power/comfort model.
6. Verify publication and anonymization policies before conference submission.

## Reproduction status
324 stored metric values, 48 noise-sweep values and seven diagnostic rows checked against archived outputs in this revision. Historical conventional replication: 102 metric comparisons; historical short training: 14 three-episode smoke tests. No new full TD3 training was performed. The funding statement follows the author's declaration. No advanced thesis V3–V5 results included; historical early authority (NB03) has been restored.

## New decision-level evidence
The paired pulse experiment goes beyond comparing average magnitudes: initial thermal and PID states, disturbances and process noise are matched. It identifies a narrow case where exact future information reveals a possible crossing missed by persistence. The 13 such states exhibit a mean reduction of 2.452 min in prospective band violations, 0.023111 degrees C hours in IAE, and an increase of 0.000457 in the effort proxy. Across the 2,846 states with neither prediction crossing, the mean band benefit is 0.011 min. The difference is descriptive across strata; it does not isolate the added value of future inputs to TD3. No online authority rule or full closed-loop advantage is established. This provides a conditional, partial answer to the title and preserves V3 as future work.

## Reviewer-driven additions
The restored early adaptive split fails against reactive/basic residual control. The tuned PID substantially reduces the claimed gain over conventional feedback. The matched MPC experiment removes training-seed and architecture differences within its own comparison: exact future improves IAE by only 0.97% but lowers IAVU by 18.34%, and forecast-specific action contrast is nonzero in 69.48% of visited states. MPC has much higher command activity than TD3 and uses a known model. These experiments address comparator weakness and operational authority, not independent TD3 training replication or the representation-quality confounding. The pulse result remains exploratory (13 states across four episodes).
