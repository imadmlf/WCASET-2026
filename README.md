# WCASET 2026 — When Should Forecast Information Influence Thermal Control?

**Imad Maalouf** · ENSAM Meknes, Moulay Ismail University, Morocco · [ORCID](https://orcid.org/0009-0008-9545-8474).

This repository contains the computational experiments for the conference: synthetic single-zone thermal control, direct TD3, bounded residual TD3, future-information representations, and two preliminary authority-related diagnostics. It contains **no manuscript, LaTeX sources, slides, administrative records, real-building data, or advanced V3–V5 methods**.

## Research question and scientific progression

Can future information improve a feasible thermal control decision beyond what conventional and learned reactive feedback already achieve? Forecast accuracy is not equivalent to decision value. The experimental progression is:

```mermaid
flowchart TD
    A[Synthetic disturbances and constrained thermal model] --> B[PID vs direct incremental TD3]
    B -->|Direct RL underperforms in this setting| C[V1: PID plus bounded residual TD3]
    C -->|Small additional forecast contrast| D[V2: disturbance, thermal and risk representations]
    D --> E[Residual-bound utilization diagnostic]
    E --> F[Paired PID vs fixed cooling-pulse diagnostic]
    F --> G[Conditional evidence; adaptive authority remains open]
```

## Notebook guide — execution order

| Notebook | Purpose | Outputs |
|---|---|---|
| [1 — Direct TD3](WCASET_Conference_Notebooks/01_PAPER1_NB01_negative_baseline_TD3_incremental_forecast.ipynb) | PID vs reactive/perfect/noisy direct TD3 | Historical training and evaluation tables, plots |
| [2 — Residual TD3](WCASET_Conference_Notebooks/02_PAPER1_NB02_residual_PID_TD3_forecast_breakthrough.ipynb) | V1 bounded residual learning | Fixed/multi-scenario results, noise sensitivity |
| [3 — Future representation](WCASET_Conference_Notebooks/04_PAPER1_NB04_information_value_oracle_semantic_benchmark.ipynb) | V2 reactive, disturbance, thermal and risk variants | Fixed, standard and hard results |
| [4 — Diagnostics](04_Diagnostics.ipynb) | Generate synthetic profiles; evaluate requested residual amplitude; run the paired cooling-pulse experiment | 78 profiles, 11,232 rows, seven amplitude rows, 2,867 states from 21 episodes, grouped results and plots |

The first three entries retain the historical filenames (NB01, NB02, original NB04); the fourth is a new consolidated supporting notebook. The original numbering gap belongs to an excluded advanced experiment. The three original training notebooks preserve computational source cells and saved numeric/table outputs (V2 export cell made portable outside Colab); embedded PNG outputs were extracted to `figures/historical/` (52 figures; manifest includes original cell/output coordinates). These figures are historical execution artifacts, not new training runs.

## Repository layout

```text
WCASET-2026/
  04_Diagnostics.ipynb         # fourth notebook: data generation and both diagnostics
  WCASET_Conference_Notebooks/  # three historical training notebooks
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

Open and execute `04_Diagnostics.ipynb` from the repository root. It contains the complete paired intervention implementation and the other two supporting analyses. To regenerate the partitioned CSVs after the data notebook and paired script: `python evidence/export_partitions.py`. Full unpartitioned CSVs are generated locally and ignored by Git. The tracked `evidence/source_notebooks.zip` contains the three repository source snapshots with numeric outputs (PNG outputs are separately archived in `figures/historical/`); the verifier recreates it locally if absent. To reproduce conventional-controller simulations and short TD3 tests, run `python evidence/replicate.py`. This optional command runs 14 three-episode tests; it does not reproduce full historical training. For full training, execute the three original notebooks separately; retain the historical output snapshots in a separate copy. CPU or GPU PyTorch may be used; hardware and software differences may change results. Dependencies are not a frozen historical environment.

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
