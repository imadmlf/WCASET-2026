# Figures

`historical/` contains the 52 original execution images extracted byte-for-byte from the three source notebooks; `../evidence/historical_figure_manifest.csv` maps them to cells and outputs. Derived PNGs in this directory depict baseline and V1 IAE, V1 noise sensitivity, V2 hard IAE, tracking/activity, magnitude and paired diagnostics. `generate_compact_findings.py` recreates the compact result figures from saved CSVs; `generate_demonstrative_figures.py` and `generate_compact_comparison.py` generate alternate comparative plots. `../evidence/paired_authority.py` regenerates the paired diagnostic. Figures generated in PDF format locally are not part of the code-only Git snapshot.

`historical/NB03/` adds 22 original PNGs (74 historical images total); `nb03_adaptive.png` is a chart from the saved multi-scenario table. `v2_hard_tuned_pid.png` and `strong_reference_comparison.png` show updated comparator results.
