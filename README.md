# WCASET 2026 — When Should Forecast Information Influence Thermal Control?

**Imad Maalouf** · ENSAM Meknes, Moulay Ismail University, Morocco · [ORCID](https://orcid.org/0009-0008-9545-8474).

This repository contains the computational experiments for the conference: synthetic single-zone thermal control, direct TD3, bounded residual TD3, future-information representations, and two preliminary authority-related diagnostics. It contains **no manuscript, LaTeX sources, slides, administrative records, real-building data, or advanced V3–V5 methods**.

## Research question and scientific progression

Can future information improve a feasible thermal control decision beyond what conventional and learned reactive feedback already achieve? Forecast accuracy is not equivalent to decision value. The experimental progression is:

```mermaid
flowchart TD
    A[Synthetic disturbances and constrained thermal model] --> B[PID vs direct incremental TD3]
    B -->|Direct RL underperforms in this setting| C[V1: PID plus bounded residual TD3]
    C -->|Small additional forecast contrast| X[NB03: adaptive predictive authority]
    X -->|Split adaptive fails to beat reactive or basic| D[V2: disturbance, thermal and risk representations]
    D --> E[Residual-bound utilization diagnostic]
    E --> F[Paired PID vs fixed cooling-pulse diagnostic]
    F --> H[Matched MPC: exact future vs persistence]
    H --> G[Measurable action contrast; adaptive selection remains open]
```

## Notebook guide — execution order

| Notebook | Purpose | Outputs |
|---|---|---|
| [1 — Direct TD3](WCASET_Conference_Notebooks/01_PAPER1_NB01_negative_baseline_TD3_incremental_forecast.ipynb) | PID vs reactive/perfect/noisy direct TD3 | Historical training and evaluation tables, plots |
| [2 — Residual TD3](WCASET_Conference_Notebooks/02_PAPER1_NB02_residual_PID_TD3_forecast_breakthrough.ipynb) | V1 bounded residual learning | Fixed/multi-scenario results, noise sensitivity |
| [3 — Adaptive authority](WCASET_Conference_Notebooks/03_PAPER1_NB03_adaptive_predictive_authority_TD3_diagnostic.ipynb) | Early split adaptive TD3, historical v1.9 | Fixed, multi-scenario, noise sweep |
| [4 — Future representation](WCASET_Conference_Notebooks/04_PAPER1_NB04_information_value_oracle_semantic_benchmark.ipynb) | V2 reactive, disturbance, thermal and risk variants; Part II: synthetic generators, authority diagnostics, tuned PID and matched MPC | Fixed, standard and hard results; 100 profiles; 2,867 pulse states; 3,024 matched MPC states |

The historical NB01, NB02 and NB04 entries retain the historical filenames (NB01, NB02, original NB04); the supporting diagnostics are consolidated into Part II of notebook 4. The restored historical NB03 tests early adaptive authority; later methods remain excluded. The four historical training notebooks preserve computational source cells and saved numeric/table outputs (V2 export cell made portable outside Colab); embedded PNG outputs were extracted to `figures/historical/` (74 total historical figures; manifests includes original cell/output coordinates). These figures are historical execution artifacts, not new training runs.

## Repository layout

```text
WCASET-2026/
  WCASET_Conference_Notebooks/  # four historical training notebooks (notebook 4 includes the supporting diagnostics)
  data/                       # generated exogenous profiles by benchmark and seed
  evidence/                   # controller tables, checks, paired-state partitions, scripts
  figures/                    # regenerated comparisons and historical plots
  docs/                       # data dictionary, experiment guide and reproduction notes
  SCIENTIFIC_REVIEW.md
  requirements.txt
```

## Quick start

```bash
git clone https://github.com/imadmlf/WCASET-2026.git
cd WCASET-2026
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python evidence/verify_reconstructed_figures.py
python figures/generate_compact_findings.py
python evidence/paired_authority.py
jupyter notebook
```

Open `WCASET_Conference_Notebooks/04_PAPER1_NB04_information_value_oracle_semantic_benchmark.ipynb` and run Part II in a fresh kernel from the repository root, without running the historical training cells. It contains the complete paired intervention implementation and the magnitude, data, PID-tuning and MPC analyses. To regenerate the partitioned CSVs after the data notebook and paired script: `python evidence/export_partitions.py`. Full unpartitioned CSVs are generated locally and ignored by Git. The tracked `evidence/source_notebooks.zip` contains the three repository source snapshots with numeric outputs (PNG outputs are separately archived in `figures/historical/`); the verifier recreates it locally if absent. To reproduce conventional-controller simulations and short TD3 tests, run `python evidence/replicate.py`. This optional command runs 14 three-episode tests; it does not reproduce full historical training. For full training, execute the four historical notebooks separately; retain the historical output snapshots in a separate copy. CPU or GPU PyTorch may be used; hardware and software differences may change results. Dependencies are not a frozen historical environment.

## Main experimental findings

| Comparison | Result |
|---|---:|
| V1 reactive residual vs PID, IAE | −44.31% |
| V1 noisy residual vs reactive residual, IAE | −3.37% |
| V2 hard future disturbance vs reactive, IAE | +4.15% |
| V2 hard thermal oracle vs reactive, IAE | −7.56% |
| V2 hard risk oracle vs reactive, IAE | −9.66% |
| Paired diagnostic: exact-future-only crossing states | 13 of 2,867 |
| Mean band violation avoided in those states (30 min) | 2.452 min |

![V2 hard comparison](figures/v2_hard_iae.png)

![Residual bound use](figures/authority_magnitude.png)

![Paired decision diagnostic](figures/paired_authority.png)

The paired experiment uses a fixed +8 percentage-point cooling pulse for one step, then PID, and 16 matched process-noise draws per state. It is not a deployed selector or new TD3 policy. Oracles use exact simulator information. The crossing states are rare and clustered; adjacent horizons overlap. The aggregate comparisons do not identify a causal forecast effect or establish statistical superiority. No measured electrical savings, real-building validation, or general stability guarantee is claimed.

## Future work — measured-data extension (planned for this conference)

First: chronological data cleaning, model identification and held-out validation; rerun PID and reactive residual references in a calibrated simulator. Subsequent research stages retain the original historical identifiers in this roadmap only:

| Stage | Planned scientific question |
|---|---|
| NB05 | Learned semantic forecasting from available measurements rather than privileged future inputs |
| NB06 | Uncertainty-aware semantic forecasts under matched forecast conditions |
| NB07 | Closed-loop information-value diagnostics and paired comparisons |
| NB08 | Value-of-information-guided residual decisions |
| NB09 | Control-sufficient future representations |

No measured-building results, raw measured data, or advanced implementation is included in this conference repository. These are planned extensions relative to WCASET, not evidence of live deployment. Calibrated simulation is distinct from real-world control. Electrical energy savings require validated measurements.

## Documentation and provenance

- [Experiment guide](docs/EXPERIMENTS.md)
- [Data dictionary](data/README.md)
- [Results and verification](evidence/README.md)
- [Figure guide](figures/README.md)
- [Reproduction procedure](docs/REPRODUCTION.md)
- [Consolidated diagnostic execution validation](docs/DIAGNOSTIC_VALIDATION.md)
- [Scientific scope and limitations](SCIENTIFIC_REVIEW.md)

AI assistance was used to organize and document this research and prepare derived analyses. Historical notebooks and their recorded outputs are distinguished from fresh deterministic diagnostics. Conference publication eligibility and double-blind requirements remain subject to the organizers' rules. No specific research funding was reported by the author.

## Restored early adaptive authority and reviewer-driven checks

NB03 uses a distinct historical synthetic benchmark (21 episodes). Split adaptive IAE 2.939758 vs calibrated 3.099042, reactive 2.239955 and basic 2.403646. It improves the calibrated split but does not beat reactive or basic; J also worsens relative to basic. This motivates testing information configurations rather than merely increasing authority. See `evidence/nb03_cell_17.csv`, `figures/nb03_adaptive.png`, and `evidence/nb03_figure_manifest.csv` (22 restored images). The legacy source archive remains the three snapshots used for the original checks; the NB03 source snapshot is `evidence/nb03_source.zip`.

New deterministic PID tuning: 121 gain candidates on 21 calibration profiles (2001–2003), evaluated on 21 V2 hard profiles (1001–1003). Selected gains (30,12,1.6) with conditional integration; IAE 3.286880 vs original 5.203997, with higher effort and IAVU. `python evidence/pid_tuning.py`. The gain is much smaller against this stronger reference. No independent RL retraining has been performed. H3 remains an observational comparison, not a matched-quality representation effect. The 13 exact-future-only crossing states are exploratory, not a general trigger rule.

### Matched model-based comparator (new)

Six-step LP-MPC with known hard dynamics and fixed tracking/slew objective; both variants share identical 21 profiles, process noise and constraints. Persistence IAE 0.822573 vs exact-future 0.814596 (−0.97%); IAVU 3583.4 vs 2926.3 (−18.34%); band duration 3.33 min in both. Both exceed TD3 tracking performance but have much greater command activity. At 3,024 persistence-MPC states the fixed optimizer changes its feasible first action in 69.48% of cases (mean absolute difference 0.683 pp). This measures forecast-specific influence, not an adaptive RL mechanism. The new scripts are `evidence/mpc_comparator.py` and `evidence/reviewer_diagnostics.py`.

![Strong reference comparison](figures/strong_reference_comparison.png)

Part II of the conference notebook 4 contains the supporting diagnostics; the thesis roadmap NB05–NB09 retains its original distinct numbering. The 100 profiles are 78 legacy evaluation profiles plus 22 NB03 profiles; the additional 21 PID calibration profiles are generated on demand.

### Shared scientific message
Exact future V1 residual TD3 improves IAE by 3.20% relative to reactive TD3 (noisy future: 3.37%, separate training runs). Exact-future MPC improves IAE by 0.97% relative to persistence and reduces IAVU by 18.34%; 69.48% of same-state feasible commands differ. MPC is the stronger tracking baseline in the hard benchmark. These distinct protocols illustrate that forecast-specific action influence and objective-specific decision value are different.
