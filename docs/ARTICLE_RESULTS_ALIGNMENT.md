# Article–notebook numerical alignment

Reference: the PID–RL-focused WCASET revision (12-page PDF and Word render). Audit of archived computational results, not a new training run.

- 4 notebook files matched the GitHub blob identities at commit `469b2bc88be5fbdf67ff6f60cd4b7fcfd60c6dcf`.
- 480 numeric comparisons between notebook outputs and archived CSVs passed (historical tables at source precision; supplementary diagnostics at six displayed decimals).
- 212 numeric entries across the seven manuscript tables matched the source values at the reported rounding precision. All 42 data rows matched in both rendered PDFs, and the Word numeric tables matched the LaTeX tables.
- Original notebook code, outputs, datasets and results remain unchanged. No manuscript or LaTeX source is included in this repository.

## Evidence

| File | Purpose |
|---|---|
| [article_table_alignment.csv](../evidence/article_table_alignment.csv) | Reported values, underlying source values and rounding checks for 7 tables. |
| [notebook_output_alignment.csv](../evidence/notebook_output_alignment.csv) | Direct comparisons against saved output cells (zero-based notebook cell/output indices). |
| [rl_value_comparisons.csv](../evidence/rl_value_comparisons.csv) | Relative changes computed from archived values; negative means lower metric. |

## Main comparisons

| Comparison | IAE change | IAVU change | Effort proxy change |
|---|---:|---:|---:|
| V1 noisy-future residual vs original PID | -46.19% | +26.02% | +0.62% |
| V1 noisy-future residual vs reactive residual | -3.37% | -7.28% | +0.27% |
| V2 hard risk oracle vs tuned PID | -11.67% | -13.71% | -4.53% |
| V2 hard risk oracle vs exact-future MPC | +256.41% | -61.26% | -0.64% |

Changes are calculated as 100 × (method/reference − 1). The MPC has better tracking under the tested objective, while the residual RL policy offers lower command activity. The oracle uses privileged information. Historical policies have one training run each; comparisons are descriptive, not statistically confirmed. Energy proxy is not measured electricity.
