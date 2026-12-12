# Research scripts

## Available analyses

1. `01_audit_dataset.py` — audits workbook structure, missing values, and status notes.
2. `02_train_models.py` — RF/GPR random 5-fold, LOMO, and LOFO validation on one response-specific CSV. Writes pooled and fold metrics, all out-of-fold predictions, run metadata, and per-held-out-composition LOMO RMSE, MAE, and signed bias.
3. `03_export_response_datasets.py` — exports separate response-specific CSVs by source worksheet without merging overlapping tables.
4. `04_permutation_sensitivity.py` — RF within-training-fold permutation sensitivity, following manuscript Section 3.7: 30 permutations per feature in each four-composition LOMO training partition and a separate 50-repeat full-data descriptive check. Reports mean and SD of decrease in training R². This is not test-set permutation importance or causal attribution.
5. `05_pareto_sorting.py` — deterministic seven-objective non-dominated sorting of the measured 25-row 28-day grid. It refuses incomplete or unverified inputs by default.
6. `06_validate_complete_release.py` — strict pre-publication check of the 265 GPC model records, 15 GPC bond records, and 46 M45 reference records (326 total), including response counts, required provenance fields, and verification flags.

## Run commands

```bash
python scripts/01_audit_dataset.py
python scripts/03_export_response_datasets.py
python scripts/02_train_models.py --input data/processed/28d_Grid__Compressive_strength_MPa.csv --target Compressive_strength_MPa --allow-preliminary
python scripts/04_permutation_sensitivity.py --input data/processed/28d_Grid__Compressive_strength_MPa.csv --target Compressive_strength_MPa --allow-preliminary
python scripts/05_pareto_sorting.py
```

The preliminary flag is for diagnostics only. Do not use results from incomplete or unverified extracts as manuscript-level results. The permutation script must be run on the appropriate complete response-specific modelling data, not blindly on the 28-day-only extract for responses with multi-age coverage.

## Current blockers

The deposited workbook is incomplete: the 28-day grid contains 25 rows, but 16 flexural-strength values are untranscribed. Consequently, script 05 is expected to stop on the current workbook. This is intentional. Do not use `--allow-unverified` to produce a manuscript result; that flag is only for explicitly labelled debugging or exploratory checks.

The complete 265 GPC response observations and verified 326-entry inventory are not yet present in the repository. Do not claim complete reproduction until the source data are reconciled and the full scripts are run successfully.
