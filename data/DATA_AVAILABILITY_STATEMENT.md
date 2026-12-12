# Data availability

## Recommended manuscript wording for the current stage

**Data availability:** A source-transcribed candidate dataset comprising 265 GPC modelling observations, 15 GPC bond-strength observations, and 46 M45 reference entries (326 property entries in total), together with the Python scripts for random 5-fold, leave-one-composition-group-out (LOMO), leave-one-fibre-level-out (LOFO), permutation-sensitivity, and 28-day non-dominated-sorting analyses, is available in the project GitHub repository: https://github.com/pradeeppololy-spec/FA-GGBS-Geopolymer-Concrete-ML. The transcribed records are pending reconciliation against the original laboratory records; identified source-table discrepancies are documented in the repository. A verified, versioned data archive and persistent DOI will be provided after author verification and any required institutional clearance.

Use this wording only if the journal accepts disclosure that the dataset is a candidate transcription pending verification. If the journal requires a verified final dataset at submission, resolve the discrepancies and complete the archive before using a data-availability claim.

## Current contents

The repository includes:
- `data/gpc_model_observations.csv.gz`: 265 source-transcribed GPC response observations;
- `data/gpc_bond_strength.csv.gz`: 15 source-transcribed GPC bond-strength observations;
- `data/m45_reference_observations.csv.gz`: 46 source-transcribed M45 OPC reference entries;
- `data/pareto_28day_candidate_grid.csv.gz`: 25-row candidate grid containing all seven response objectives;
- `data/source_discrepancy_register.csv.gz` and `data/source_discrepancy_log.md`: row-level and explanatory conflict records;
- Python scripts for dataset preparation, RF/GPR validation, permutation sensitivity, Pareto sorting, and strict release validation.

The records are labelled `transcribed_thesis_table`, not `verified`. The source discrepancies include 38/40 compressive-strength differences between manuscript Table 5a and thesis Tables 5.1/5.9, 10 RCPT differences between thesis Tables 5.6 and 5.10, and 9 water-absorption differences between thesis Tables 5.5 and 5.11. RCPT group sizes and some summary statistics also require reconciliation.

## Before final publication

1. Resolve the source conflicts against original laboratory records or author-confirmed source sheets.
2. Confirm the intended row selection for each response and the manuscript LOMO group sizes.
3. Change record verification flags only after checking every row.
4. Run `python scripts/06_validate_complete_release.py --data-dir data`.
5. Run all model and sensitivity scripts on the verified response-specific datasets; archive fold assignments, predictions, metrics, warnings, and software metadata.
6. Create a versioned public archive, obtain and verify its DOI, and replace this provisional statement with the actual DOI and version-specific link.

A GitHub URL is provided above; a persistent archive DOI has not yet been created.
