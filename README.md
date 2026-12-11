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
| [00 — Synthetic data](00_Synthetic_Data_Generation.ipynb) | Generate all 78 evaluation profiles from the historical generators; deterministic replay checks | 11,232 synthetic rows, profile manifest, example plot |
| [01 — Direct TD3](WCASET_Conference_Notebooks/01_PAPER1_NB01_negative_baseline_TD3_incremental_forecast.ipynb) | PID vs reactive/perfect/noisy direct TD3 | Historical training and evaluation tables, plots |
| [02 — Residual TD3](WCASET_Conference_Notebooks/02_PAPER1_NB02_residual_PID_TD3_forecast_breakthrough.ipynb) | V1 PID anchor with bounded corrections; noise sweep | Fixed/multi-scenario results, noise sensitivity |
| [04 — Future representation](WCASET_Conference_Notebooks/04_PAPER1_NB04_information_value_oracle_semantic_benchmark.ipynb) | V2 reactive, disturbance, thermal and risk variants | Fixed, standard and hard results |
| [Authority magnitude](Authority_Diagnostic_V1_V2.ipynb) | Derive mean absolute requested residual / 8 from saved tables | Seven diagnostic rows, horizontal bar plot |
| [Paired authority](Paired_Predictive_Authority_Diagnostic.ipynb) | Simulate two first-step decisions from identical PID-visited states | 2,867 states, grouped effects, plot |

Historical identifiers are retained for traceability; the omitted identifier belongs to an excluded advanced experiment. The three original training notebooks preserve computational source cells and saved numeric/table outputs (V2 export cell made portable outside Colab); embedded PNG outputs were extracted to `figures/historical/` (52 figures; manifest includes original cell/output coordinates). These figures are historical execution artifacts, not new training runs.

## Repository layout

```text
WCASET-2026/
  00_Synthetic_Data_Generation.ipynb
  WCASET_Conference_Notebooks/  # three historical training notebooks
  Authority_Diagnostic_V1_V2.ipynb
  Paired_Predictive_Authority_Diagnostic.ipynb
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

Open and execute the data and two diagnostic notebooks from the repository root. To regenerate the partitioned CSVs after the data notebook and paired script: `python evidence/export_partitions.py`. Full unpartitioned CSVs are generated locally and ignored by Git. The verification script recreates the source notebook ZIP locally if absent. To reproduce conventional-controller simulations and short TD3 tests, run `python evidence/replicate.py`. This optional command runs 14 three-episode tests; it does not reproduce full historical training. For full training, execute the three original notebooks separately; retain the historical output snapshots in a separate copy. CPU or GPU PyTorch may be used; hardware and software differences may change results. Dependencies are not a frozen historical environment.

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

## Documentation and provenance

- [Experiment guide](docs/EXPERIMENTS.md)
- [Data dictionary](data/README.md)
- [Results and verification](evidence/README.md)
- [Figure guide](figures/README.md)
- [Reproduction procedure](docs/REPRODUCTION.md)
- [Scientific scope and limitations](SCIENTIFIC_REVIEW.md)

AI assistance was used to organize and document this research and prepare derived analyses. Historical notebooks and their recorded outputs are distinguished from fresh deterministic diagnostics. Conference publication eligibility and double-blind requirements remain subject to the organizers' rules. No specific research funding was reported by the author.
