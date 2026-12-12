# Research scripts

## Available scripts

1. `01_audit_dataset.py` — audits the structure and missing values in the preliminary Excel workbook and writes a report under `results/`.
2. `02_train_models.py` — RF/GPR framework for random 5-fold, LOMO, and LOFO validation on one response-specific CSV. Source-verification flags require an explicit exploratory override. This is not evidence of a full manuscript reproduction when used with the partial workbook extracts.
3. `03_export_response_datasets.py` — exports response-specific CSV files from the workbook, keeping source worksheets separate and preserving source/provenance notes.

## Not yet implemented as a verified reproduction

- Fold-wise permutation sensitivity analysis matching the manuscript.
- The seven-objective non-dominated sorting workflow on the complete 28-day grid.
- Full out-of-fold prediction tables and manuscript-matched performance tables.
- Automated reconciliation of duplicate or discrepant source-table values.

Do not merge overlapping response extracts or claim exact reproduction until the complete source data and the unresolved source entries have been verified.
