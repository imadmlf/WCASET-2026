# Reproduction checklist

1. Install dependencies from `requirements.txt` in a clean environment.
2. Execute section A of `04_Diagnostics.ipynb` from the repository root; verify 78 profiles and 11,232 rows.
3. Run `python evidence/verify_reconstructed_figures.py` (324 archived values, 48 noise values and seven magnitude rows).
4. Execute sections B and C of `04_Diagnostics.ipynb`. The paired script checks its noiseless rollout against the original oracle and uses seed 20261211 for 16 matched noise draws per state.
5. Run `python evidence/export_partitions.py` and `python figures/generate_compact_findings.py`.
6. Optional: run `python evidence/replicate.py` for conventional simulation and short TD3 training tests. For full training, work on copies of the historical notebooks. Their outputs are historical and full independent retraining remains outstanding.

The source archive contains three historical training snapshots with saved numeric outputs; 52 original PNGs are separately tracked. Keep the source snapshots intact for reproducibility. A changed library/hardware setup may affect fresh floating-point values and learning runs. The selected model is synthetic and uncalibrated; no real-world deployment is implied.
