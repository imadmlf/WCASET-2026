# Experimental progression

## Environment
Single zone, 144 transitions at five minutes, reference 25 °C, band 23–26 °C. Outdoor temperature, occupancy and solar forcing are synthetic exogenous inputs. Indoor temperature is policy-dependent. Standard per-step coefficients are 0.018, 0.016, 0.00030 and 0.022; hard V2 uses 0.012, 0.020, 0.00036 and 0.020. Actuator command is clipped to 0–100 with a ±10-point slew limit in residual experiments and a first-order response (0.35 standard, 0.22 hard).

## Direct baseline
PID is the comparator. Three TD3 policies choose a command increment using current state, exact future summaries or noisy summaries. Historical training: 160 episodes after PID warm start, 15 multi-scenario evaluation episodes. The negative result motivates retaining PID; it does not establish that direct RL is generally inferior.

## V1
The residual policy requests PID + 8 × action, action in [-1,1]. Compare PID, PID+feedforward, reactive, perfect-future and noisy-future residuals. 180 training episodes per agent, 18 multi-scenario evaluation episodes. The fixed scenario noise sweep examines one policy, not general robustness.

## Early adaptive authority (historical NB03)
Five separately trained variants, 300 episodes each; 21 evaluation episodes. The split branches use scales 4 and 7 pp, positive predictive multiplier 1+0.95×event pressure, closing/opening gates and smoothing. Adaptive improves calibrated split but fails against simpler reactive/basic policies; this is not an isolated multiplier ablation.

## V2
Future disturbance uses noisy mean/max features; thermal and risk oracles use a deterministic PID rollout with exact future disturbances. Four residual policies and two conventional references are compared. Standard 220 and hard 240 training episodes per agent, 21 evaluation episodes per benchmark. Oracle quality and representation are confounded; hard agents are retrained, not transferred.

## Authority diagnostics
Magnitude: mean absolute requested residual / 8 × 100; not forecast-specific authority or saturation frequency. Paired: clone the PID state including controller memory and actuator state, compare unchanged PID with +8-point first-step pulse, then PID in both branches. Horizon six steps; common noise draws, exact exogenous disturbances, persistence comparator. Outputs are conditional local outcomes, not an online adaptive rule.

Part II of notebook 4, `WCASET_Conference_Notebooks/04_PAPER1_NB04_information_value_oracle_semantic_benchmark.ipynb`, groups data generation, the two original diagnostics and the new comparator experiments without retraining TD3. The paired experiment implementation is embedded and also available as `evidence/paired_authority.py`. The archive `evidence/source_notebooks.zip` contains the three historical repository snapshots, with historical figures stored separately.

## Reviewer comparators
PID: 121 candidates, 21 calibration profiles (2001–2003), 21 separate hard evaluation episodes. LP-MPC: six-step horizon, L1 tracking + 0.003 absolute slew, 0–100 command and ±10-point slew limits, exact plant model; compare exact future and persistence with identical process draws. Same-state authority is |u_exact−u_persistence|/8 on persistence-MPC states. No TD3 retraining.
