# Model input CSV format

## Purpose

Use this format to prepare a clean, response-specific CSV for
`scripts/02_train_models.py`. The repository's current Excel workbook is a
preliminary partial extraction. Do not assume it contains all observations
listed in the manuscript or use it to claim a full reproduction.

Template: [model_input_template.csv](model_input_template.csv)

## Required columns

| Column | Meaning | Rule |
|---|---|---|
| `GGBS_replacement_pct` | GGBS replacement percentage | Numeric value taken from the source |
| `Steel_fibre_volume_pct` | Steel fibre volume percentage | Numeric value taken from the source |
| `Curing_age_days` | Curing age in days | Numeric value taken from the source |
| `Composition_Group` | FA:GGBS composition identifier | Same label across fibre dosages and curing ages for the same composition |
| Response column | One measured response | Use the exact response name as the column header |

## One response per CSV

Prepare a separate CSV for each response. Use one of these exact response headers
where applicable:

- `Compressive_strength_MPa`
- `Split_tensile_strength_MPa`
- `Flexural_strength_MPa`
- `RCPT_charge_C`
- `Water_absorption_pct`
- `Acid_attack_weight_loss_pct`
- `Acid_attack_compressive_strength_loss_pct`
- `Bond_strength_MPa`

For example, the supplied template uses
`Compressive_strength_MPa`. For a split-tensile dataset, replace that final
header with `Split_tensile_strength_MPa` and place the corresponding measured
values in that column.

## Composition group rule

The composition group represents the FA:GGBS blend only. It must not change
when steel-fibre dosage or curing age changes. For example, records belonging
to the same FA0-GGBS100 composition should use the same group label
`FA0-GGBS100` at every fibre dosage and age.

Do not use a unique row number, test specimen number, or a label that changes
with fibre dosage as the composition group. The group definition controls the
LOMO validation and must reflect the actual composition.

## Data preparation checks

1. Keep only measured observations for the selected response.
2. Keep the original source values and units.
3. Use one row per valid observation in the selected response dataset.
4. Do not create rows for untested combinations.
5. Do not fill blank values using averages, interpolation, or estimates.
6. Do not merge duplicate-looking records until their source tables and
   measurement identities have been checked.
7. Preserve a separate source-tracking file or spreadsheet with the source
   table/page for every value. The model CSV schema does not include this
   provenance column, but the research record should retain it.
8. Check that all five composition groups and the intended fibre dosage levels
   are represented before running manuscript-level validation.

## Running the script

From the repository root, install the packages listed in `requirements.txt`,
then run (replace the file path if needed):

```bash
python scripts/02_train_models.py --input data/your_response.csv --target Compressive_strength_MPa
```

For a different response, use its exact column header after `--target`.

The script writes pooled metrics, fold-wise metrics, and run metadata under
`results/model_runs/`.

## Important limitation

The script checks the CSV structure and group coverage, but it cannot verify
whether the entered values accurately represent the source experiment. The
researcher must verify every record against the manuscript/thesis source before
model fitting. Results from a preliminary or incomplete file must be described
as exploratory, not as the final manuscript evaluation.
