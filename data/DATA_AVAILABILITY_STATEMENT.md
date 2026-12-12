# Data availability

## Manuscript-ready statement (use only when the full deposit is complete)

**Data availability:** The processed modelling dataset, comprising the 265 GPC observations used for regression and sorting and the verified 326-entry dataset inventory, together with the Python scripts required to reproduce leave-one-composition-group-out (LOMO) and leave-one-fibre-level-out (LOFO) validation, permutation-sensitivity analysis, and 28-day non-dominated sorting, will be deposited in a public repository before publication, subject to institutional requirements governing the underlying laboratory records. The repository name, persistent version-specific DOI, and access link will be provided in the final published article.

Use this future-tense statement only while the complete deposit is being prepared. After the files have been deposited and checked, replace it with an availability statement identifying the actual repository record, version, DOI, and access link.

## Current repository status

The project repository is available at:

https://github.com/pradeeppololy-spec/FA-GGBS-Geopolymer-Concrete-ML

The current GitHub repository contains a preliminary, source-traceable Excel extraction; dataset audit and response-export scripts; RF/GPR validation code for random 5-fold, LOMO, and LOFO evaluation; an RF permutation-sensitivity script; a seven-objective 28-day Pareto-sorting script; and a strict validator and schema for the complete 326-entry release.

The deposited workbook is not the complete 265-observation GPC modelling dataset or the verified 326-entry inventory. Some response coverage is incomplete. In particular, 16 of the 25 flexural-strength values in the current 28-day grid are not transcribed. Selected overlapping source-table entries also require reconciliation against the original laboratory records. The current repository therefore does not yet contain the data required to run every manuscript analysis to completion. The Pareto script intentionally stops when the seven-objective 25-row grid is incomplete or not source-verified.

The scripts are analysis implementations, not evidence that the full manuscript analysis has been reproduced. The permutation-sensitivity script follows the manuscript's within-LOMO-training-fold RF procedure; the Pareto script follows the stated seven objectives and dominance rule. Both require complete, source-verified input data. Missing or untested values have not been imputed or fabricated.

## Required completion before publication

1. Complete and reconcile the 265 GPC response observations against the original laboratory records.
2. Verify the 15 GPC bond-strength entries and 46 M45 reference entries.
3. Prepare the three source-traceable CSV files specified in `data/RELEASE_DATA_SCHEMA.md`.
4. Run `python scripts/06_validate_complete_release.py` and resolve every validation error.
5. Run the RF/GPR validation, permutation-sensitivity, and 28-day Pareto analyses on the final verified data; archive fold assignments, predictions, metrics, sensitivity outputs, Pareto fronts, warnings, and software metadata.
6. Obtain any required institutional clearance for public release of the underlying laboratory records.
7. Create a versioned public archive, verify its DOI, and cite the actual DOI and repository URL in the final manuscript.

The current GitHub repository is a research workspace and preliminary reproducibility package, not yet the completed public data deposit.
