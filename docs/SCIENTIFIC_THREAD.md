# Scientific thread and reviewer response

| Step | Inherited gap | Evidence | Remaining gap |
|---|---|---|---|
| Direct TD3 | Direct learned actuation may fail | Historical negative baseline | Preserve conventional feedback |
| Residual TD3 | Stabilize action around PID | Reactive IAE improves vs original PID; noisy forecast adds 3.37% | Training-seed effect and utility of forecasts |
| Early adaptive authority (NB03) | Forecast correction not reliably beneficial | Split adaptive improves split calibrated, but loses to reactive/basic in IAE and J | Authority alone cannot establish relevance of inputs |
| Information configuration (NB04) | Examine information supplied to policy | Risk/thermal oracles improve IAE in hard setting | Accuracy and representation confounded |
| Diagnostic (NB05) | Averages do not identify useful states | Matched pulse, 13 exact-future-only states in four episodes | No online selector; overlap, rare events, privileged future |
| Tuned PID | Original comparator weak | Held-out IAE-tuned gains: 3.287 vs 5.204 | Joint objective tuning still missing |

| Matched MPC | Separate forecast-input effect from learning randomness | IAE 0.823 vs 0.815; 69.48% nonzero same-state contrasts | No learned-policy authority validation |

## Operational authority
Define feasible action contrast A_k = |u(x_k,F_k)-u(x_k,F_k^0)|/8 at a fixed state and fixed policy (same controller memory and constraints). F^0 denotes persistence. This is an operational definition, measured on the fixed MPC optimizer but not yet on the learned agents. The paired pulse measures the feasible intervention fraction |u_pulse-u_PID|/8 and paired outcome differences, not forecast-specific policy sensitivity. NB03's multiplier is a different implemented quantity; do not equate the two.

## Outstanding tests
Pre-register at least five independent training seeds per policy (same seed list, separate profile/forecast/process streams), paired held-out evaluation and uncertainty across training seeds. A 2×3 design (exact/noisy future × disturbance/thermal/risk representation) with common source trajectories and horizon indexing is required to test representation separately. Extend MPC objective comparisons and test the diagnostic on new episodes with a frozen trigger, using episode-level statistics. None of these outstanding tests is claimed complete.
