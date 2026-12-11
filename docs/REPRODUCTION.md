# Reproduction checklist

1. Install dependencies from `requirements.txt` in a clean environment.
2. Execute Part II, section A of `WCASET_Conference_Notebooks/04_PAPER1_NB04_information_value_oracle_semantic_benchmark.ipynb` from the repository root; verify 78 profiles and 11,232 rows.
3. Run `python evidence/verify_reconstructed_figures.py` (324 archived values, 48 noise values and seven magnitude rows).
4. Execute Part II, sections B and C of `WCASET_Conference_Notebooks/04_PAPER1_NB04_information_value_oracle_semantic_benchmark.ipynb`. The paired script checks its noiseless rollout against the original oracle and uses seed 20261211 for 16 matched noise draws per state.
5. Run `python evidence/export_partitions.py` and `python figures/generate_compact_findings.py`.
6. Execute Part II, sections D–F of notebook 4 for held-out PID tuning, matched MPC and NB03 profiles/episode sensitivity.
7. Optional: run `python evidence/replicate.py` for conventional simulation and short TD3 training tests. For full training, work on copies of the historical notebooks. Their outputs are historical and full independent retraining remains outstanding.

The source archive contains three historical training snapshots with saved numeric outputs; 52 original PNGs from the first three snapshots are separately tracked (plus 22 from NB03). Keep the source snapshots intact for reproducibility. A changed library/hardware setup may affect fresh floating-point values and learning runs. The selected model is synthetic and uncalibrated; no real-world deployment is implied.

`evidence/nb03_source.zip` contains the restored NB03 source snapshot, with 22 separate original PNGs. Four training notebooks in total; notebook 4 also contains deterministic diagnostics. MPC full state CSV is generated on demand and its archived 21 episode partitions are available in `evidence/mpc_authority_states/`.
