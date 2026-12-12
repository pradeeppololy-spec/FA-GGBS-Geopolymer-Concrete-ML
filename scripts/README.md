# Research scripts

## Available scripts

1. `01_audit_dataset.py` — audits the preliminary Excel workbook.
2. `02_train_models.py` — RF/GPR random 5-fold, LOMO, and LOFO validation. Writes pooled and fold metrics, out-of-fold predictions, run metadata, and per-held-out-composition LOMO RMSE, MAE, and signed bias. By default, refuses data not marked `verified`.
3. `03_export_response_datasets.py` — exports separate response-specific CSVs from the preliminary workbook without merging overlapping sheets.
4. `04_permutation_sensitivity.py` — RF within-training-fold permutation sensitivity: 30 permutations per predictor in each LOMO training fold and a separate 50-repeat full-data descriptive check. First averages the 30 permutations within each LOMO fold, then reports mean ± SD across the five fold means. This is not test-set permutation importance or causal attribution.
5. `05_pareto_sorting.py` — seven-objective non-dominated sorting of the 25-row 28-day grid. Accepts Excel or CSV/CSV.GZ and refuses unverified inputs by default.
6. `06_validate_complete_release.py` — strict pre-publication check of 265 GPC model records, 15 GPC bond records, and 46 M45 reference records (326 total). It requires every row to be marked `verified`.
7. `07_prepare_model_inputs.py` — creates one modelling CSV per response from the 265-row long-format GPC dataset. By default, requires verified rows; `--allow-transcribed` is for exploratory checks only.

## Commands

```bash
# Prepare response-wise files for exploratory inspection of current thesis transcriptions
python scripts/07_prepare_model_inputs.py --allow-transcribed

# RF/GPR validation for a single response (exploratory override is explicit)
python scripts/02_train_models.py --input data/model_inputs/Compressive_strength_MPa.csv --target Compressive_strength_MPa --allow-preliminary

# Fold-wise permutation sensitivity for the same response
python scripts/04_permutation_sensitivity.py --input data/model_inputs/Compressive_strength_MPa.csv --target Compressive_strength_MPa --allow-preliminary

# Candidate Pareto front (exploratory only; current rows are not independently verified)
python scripts/05_pareto_sorting.py --input data/pareto_28day_candidate_grid.csv.gz --allow-unverified

# Final data-release gate; expected to reject current transcribed status
python scripts/06_validate_complete_release.py --data-dir data
```

Repeat model and permutation runs separately for each of the seven GPC responses. M45 reference entries and GPC bond-strength entries are not part of the seven-response regression set.

## Current verification status

The complete-count candidate CSV files are in `data/`, but their row status is `transcribed_thesis_table`. They are not independently verified. Do not use exploratory outputs as final manuscript metrics. See `data/source_discrepancy_log.md` before selecting any source values.
