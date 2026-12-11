# Results and audit trail

- `controller_results.csv`: all 36 historical controller means across seven tables. `source` denotes notebook index, cell index and output index (zero-based cells/outputs).
- `notebook_*_output_*.csv`: extracted archived tables, including training/diagnostic summaries and the six-point noise sweep.
- `Authority_Diagnostic_Results.csv`: seven derived magnitude results from V1 and V2 hard.
- `paired_states/`: 2,867 individual PID-visited states, partitioned by scenario/seed. `paired_authority_persistence.csv` and `paired_authority_summary.csv` summarize conditional effects.
- `pid_replication.csv`, `saved_value_check.csv`, `td3_smoke.csv`: prior conventional reproduction, archived-value checks and short TD3 tests.
- `reconstruction_saved_values_check.csv` / `reconstruction_noise_check.csv`: 324 and 48 checks.
- `historical_figure_manifest.csv`: original PNG provenance and SHA-256.

IAE = integrated absolute temperature error (°C·h); ISE = squared error (°C²·h); ITAE = time-weighted absolute error (°C·h²); IAVU = time-weighted command variation, not movement count; E_proxy = integrated squared normalized actuator command, not electricity; out-of-band time is temperature-band duration, not a comprehensive occupant comfort metric; J_rel is a dimensionless episode-normalized composite score available in V2.

Paired-state fields: `T`, `cmd`, `eff`, `I`, `prev` describe the initial thermal/controller state; `forecast_max` is noiseless exact-future PID rollout maximum; crossing flags distinguish exact and persistence; `delta_cmd_first` is feasible first-step command difference; `benefit_iae`, `benefit_band_min` are PID minus pulse; `extra_effort` is pulse minus PID. Positive benefit favors the pulse; positive extra effort is a penalty. Means use 16 shared noise draws. States are clustered, not independent replications.

New evidence: `nb03_cell_*.csv` preserves historical NB03 tables; `nb03_source.zip` and `nb03_figure_manifest.csv` document the restored source and 22 images. `pid_tuning_*` contains 121 gain candidates and held-out outcomes. `mpc_*` contains matched model-based episode metrics and same-state action contrasts (full CSV generated, 21 partitions tracked). `paired_crossing_episode_sensitivity.csv` shows four episode means and leave-one-episode-out descriptive means.
