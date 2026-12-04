# Notebook roadmap

The core experiment is currently implemented as reusable Python modules in `src/` so it can be run from the command line and reproduced consistently.

Suggested notebook extensions:

1. `01_data_exploration.ipynb` — inspect feature distributions, missing values, and class balance.
2. `02_model_training.ipynb` — explore model settings and training behaviour.
3. `03_model_comparison.ipynb` — analyse metrics, confusion matrices, and ROC curves.

Keep final experiment logic in `src/` so notebook exploration does not become the only way to reproduce results.
