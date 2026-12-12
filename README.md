# Group-aware validation and generalization limits of machine-learning models for steel-fibre-reinforced FA–GGBS geopolymer concrete

This repository accompanies the manuscript by B. Rajini, D. Neeraja, Pololy Pradeep Kumar, and M. Reddy Manju Bhargav.

## Current release status

**The repository now contains a 326-entry source-transcribed candidate inventory and the main analysis scripts. It is not yet a fully verified or exact manuscript reproduction package.** The source files supplied for this work contain conflicting values. Those conflicts are recorded rather than silently reconciled.

The candidate inventory was transcribed from the supplied thesis tables:
- 265 GPC observations across seven modelling responses;
- 15 GPC bond-strength observations;
- 46 M45 OPC reference entries;
- total: 326 property entries.

The candidate data use `verification_status=transcribed_thesis_table`. This status must not be changed to `verified` until the values have been checked against original laboratory records and the discrepancies have been resolved by the authors.

## Data files

| File | Contents |
|---|---|
| `data/gpc_model_observations.csv.gz` | 265 long-format GPC response observations |
| `data/gpc_bond_strength.csv.gz` | 15 GPC bond-strength observations |
| `data/m45_reference_observations.csv.gz` | 46 M45 OPC reference entries |
| `data/pareto_28day_candidate_grid.csv.gz` | 25-row, seven-response 28-day candidate grid |
| `data/source_discrepancy_register.csv.gz` | 57 row-level discrepancies between source tables |
| `data/source_discrepancy_log.md` | Explanation of unresolved source conflicts |
| `data/RELEASE_DATA_SCHEMA.md` | Final-release data schema and required counts |
| `data/FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx` | Original preliminary workbook; use the candidate CSV files for the expanded transcription |

Read compressed CSVs directly with pandas:
```python
import pandas as pd
df = pd.read_csv("data/gpc_model_observations.csv.gz", compression="infer")
```
Or decompress with `gzip -dk data/gpc_model_observations.csv.gz`.

## Dataset inventory

Expected GPC response counts:
- Compressive strength: 40
- Split tensile strength: 40
- Flexural strength: 25
- RCPT: 55
- Water absorption: 55
- Acid-attack weight loss: 25
- Acid-attack compressive-strength loss: 25

The 25-row 28-day candidate grid contains all seven measured response columns. The 25 flexural values were transcribed from thesis Table 5.9. No missing or untested values were estimated or interpolated.

## Research and model design

The three predictors are GGBS replacement percentage, steel-fibre volume fraction, and curing age. FA is represented by (100-mathrm{GGBS}), avoiding redundant constant-sum inputs. M45 OPC observations are descriptive reference records and are excluded from GPC model fitting.

The manuscript compares:
1. single shuffled 5-fold cross-validation (random_state = 42);
2. leave-one-composition-group-out (LOMO);
3. leave-one-fibre-level-out (LOFO).

RF uses 300 trees and random_state = 42, with other scikit-learn defaults. GPR uses an anisotropic RBF kernel plus WhiteKernel, fold-wise feature standardization, target normalization, and three optimizer restarts in cross-validation. The GPR model is more adaptive than the fixed RF configuration; interpret model comparisons accordingly.

## Reproducibility workflow

Install dependencies:
```bash
python -m pip install -r requirements.txt
```

Prepare one model-input CSV per response from the 265-row long-format file:
```bash
python scripts/07_prepare_model_inputs.py --allow-transcribed
```
The flag is required because the current source transcriptions are not independently verified. The generated files retain verification flags and are for exploratory checks only.

Run RF/GPR validation for one response:
```bash
python scripts/02_train_models.py --input data/model_inputs/Compressive_strength_MPa.csv --target Compressive_strength_MPa --allow-preliminary
```
The script writes pooled metrics, fold metrics, out-of-fold predictions, run metadata, and LOMO group-wise error summaries.

Run RF permutation sensitivity:
```bash
python scripts/04_permutation_sensitivity.py --input data/model_inputs/Compressive_strength_MPa.csv --target Compressive_strength_MPa --allow-preliminary
```
Run the script separately for each response with the complete response-specific observations. This is within-training-fold sensitivity analysis, not test-set permutation importance or causal attribution.

Run seven-objective Pareto sorting:
```bash
python scripts/05_pareto_sorting.py --input data/pareto_28day_candidate_grid.csv.gz --allow-unverified
```
The override is for a clearly labelled candidate-data check only. It must not be used to claim a final verified Pareto result.

Check the final 326-entry release:
```bash
python scripts/06_validate_complete_release.py --data-dir data
```
The validator is intentionally expected to reject the current candidate files because their rows are not marked independently verified. It should pass only after source reconciliation and verification.

## Known source conflicts

The current candidate data have unresolved conflicts:
- 38 of 40 compressive-strength conditions differ between manuscript Table 5a and thesis Tables 5.1/5.9.
- 10 zero-fibre RCPT composition-age entries differ between thesis Tables 5.6 and 5.10.
- 9 zero-fibre water-absorption composition-age entries differ between thesis Tables 5.5 and 5.11.
- The candidate RCPT composition group sizes do not match the held-out test sizes in manuscript Table 4.
- Candidate RCPT and water-absorption summary means do not exactly match manuscript Table 1.
- Some bond-strength precision is only available in rounded thesis-table form.

See `data/source_discrepancy_log.md` and `data/source_discrepancy_register.csv.gz`. These are author decisions requiring confirmation against the original laboratory records; scripts cannot resolve them automatically.

## Authors and citation

B. Rajini, D. Neeraja, Pololy Pradeep Kumar, and M. Reddy Manju Bhargav.

Please cite the associated manuscript when using the research design or findings. A versioned archive DOI has not yet been created. Add the DOI and version-specific archive URL to the manuscript after the final verified release is deposited.
