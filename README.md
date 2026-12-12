# Group-aware validation and generalization limits of machine-learning models for steel-fibre-reinforced FA–GGBS geopolymer concrete

This repository accompanies the manuscript by B. Rajini, D. Neeraja, Pololy Pradeep Kumar, and M. Reddy Manju Bhargav.

## Repository contents and current status

**This is a reproducibility package in progress, not yet a complete reproduction of every manuscript result.** The repository contains a preliminary, source-traceable Excel extraction; response-specific export and audit scripts; RF/GPR random, LOMO and LOFO validation; an RF permutation-sensitivity script; a seven-objective Pareto-sorting script; and a strict 326-entry release validator. The workbook does not contain the complete 265-observation GPC modelling dataset described in the manuscript.

The manuscript inventory reports 265 GPC observations across seven modelled responses, 15 GPC bond-strength observations, and 46 Portland-cement M45 reference entries (326 entries in the full inventory). The current workbook has partial coverage and known source-table discrepancies. The response CSVs therefore retain their source-sheet identity and provenance. They must not be combined across sheets without resolving duplicate-condition discrepancies against the original laboratory records.

## Research scope

The study examines Random Forest (RF) and Gaussian Process Regression (GPR) for ambient-cured steel-fibre-reinforced fly ash (FA)–ground granulated blast-furnace slag (GGBS) geopolymer concrete.

The three model inputs are:
- GGBS replacement level (%), with FA = 100 − GGBS;
- steel-fibre volume fraction (%); and
- curing age (days).

The Portland-cement M45 reference is descriptive only and is excluded from FA–GGBS composition-generalization models.

The manuscript compares:
1. single shuffled 5-fold cross-validation (random_state = 42);
2. leave-one-composition-group-out (LOMO); and
3. leave-one-fibre-level-out (LOFO).

RF uses 300 trees and random_state = 42, with remaining scikit-learn defaults. GPR uses an anisotropic RBF kernel with a WhiteKernel noise term, fold-wise input standardization, target normalization, and three optimizer restarts in cross-validation. GPR is more adaptive than fixed-parameter RF because it optimizes kernel hyperparameters within each training fold; comparisons should be interpreted with this asymmetry in mind.

## Data

- `data/FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx` — preliminary workbook and its status notes.
- `data/processed/` — instructions for generating response-specific CSV extracts locally; outputs remain separate by source worksheet to avoid silently reconciling conflicting duplicate conditions.
- `data/MODEL_INPUT_FORMAT.md` — required input schema and preparation rules.
- `data/DATA_AVAILABILITY_STATEMENT.md` — accurate statement of the present public deposit.

The 28-day grid has 25 rows, but the flexural-strength column has only nine transcribed values; 16 cells remain untranscribed. The other response sheets have separate age/fibre coverage. Selected multi-age strength entries are flagged for source verification, and bond-strength notes retain the distinction between rounded table values and the manuscript inventory. No missing value has been imputed, interpolated, or fabricated.

**Do not concatenate the 28-day grid with the 0%-fibre multi-age sheet or the RCPT/WA 28/56-day sheet until overlapping conditions have been reconciled against the source records.** The same principle applies to any other apparent duplicates.

## Reproducibility workflow

From the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/01_audit_dataset.py
python scripts/03_export_response_datasets.py --input data/FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx
```

The export script writes separate CSV files under `data/processed/` and an export inventory. These are partial source-sheet extracts, not the complete 265-row modelling dataset. They are not merged because some source sheets overlap. Source-sheet, source-table, and data-status information is retained.

The model script requires a response-specific CSV with columns `GGBS_replacement_pct`, `Steel_fibre_volume_pct`, `Curing_age_days`, `Composition_Group`, and the selected response. Example exploratory run using the 28-day partial compressive-strength extract:

```bash
python scripts/02_train_models.py --input data/processed/28d_Grid__Compressive_strength_MPa.csv --target Compressive_strength_MPa --allow-preliminary
```

The `--allow-preliminary` flag is an explicit override for exploratory analysis only. It does not certify data completeness or source accuracy. Do not report such exploratory results as reproduction of the manuscript's full analysis.

## Validation and interpretation limits

- The five FA:GGBS composition groups are the independent composition units for LOMO.
- The five fibre dosages are the grouping units for LOFO.
- Random 5-fold CV estimates interpolation among already represented compositions; it does not establish unseen-composition generalization.
- The manuscript reports only five independent composition groups, one random seed for random CV, and no confidence intervals or formal significance tests.
- The RF/GPR comparison is asymmetric because RF settings are fixed while GPR kernel hyperparameters are optimized within each training fold.
- Untested fibre–age combinations remain unobserved. Model predictions are not experimental measurements.
- The manuscript notes that raw specimen-level readings and uniform replicate counts were not available in the source tables.

## Authors and citation

B. Rajini, D. Neeraja, Pololy Pradeep Kumar, and M. Reddy Manju Bhargav.

Please cite the associated manuscript when using the research design or reported findings. Add the final bibliographic citation and a persistent archive DOI when these are assigned. The GitHub repository URL alone is not a persistent versioned archive identifier.


## Additional manuscript analyses

```bash
python scripts/04_permutation_sensitivity.py --input data/processed/RESPONSE.csv --target TARGET_COLUMN
python scripts/05_pareto_sorting.py --input data/FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx
python scripts/06_validate_complete_release.py --data-dir data
```

Run permutation sensitivity separately for each complete, source-verified response dataset. Pareto sorting requires all 25 measured 28-day combinations with all seven objectives complete and source-verified. The release validator requires the three complete CSV files specified in `data/RELEASE_DATA_SCHEMA.md`. These checks are expected to stop on the current partial release; this is an intentional safeguard, not a successful full-data run.
