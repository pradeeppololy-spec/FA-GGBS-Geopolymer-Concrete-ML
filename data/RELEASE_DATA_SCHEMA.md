# Complete release data schema

The manuscript inventory is provided as three gzip-compressed, source-traceable CSV files. Load with pandas `read_csv(..., compression='infer')` or decompress with `gzip -dk`.
These are the candidate source-transcribed files currently committed to the repository. They must not be treated as verified until source conflicts have been resolved against the original laboratory records.

## 1. `gpc_model_observations.csv.gz` — exactly 265 rows

One row represents one measured GPC response at one mixture/fibre/age condition.
Expected response counts:

| Response code | Response | Expected rows |
|---|---|---:|
| fc | Compressive strength | 40 |
| fst | Split tensile strength | 40 |
| fflex | Flexural strength | 25 |
| rcpt | RCPT charge | 55 |
| wa | Water absorption | 55 |
| dm | Acid-attack weight loss | 25 |
| dFc | Acid-attack compressive-strength loss | 25 |
| | **Total** | **265** |

Required columns:

- `record_id`: unique stable identifier for this response observation.
- `Mix_ID`: stable binder-composition identifier, shared across fibre levels and ages.
- `FA_replacement_pct`, `GGBS_replacement_pct`: numeric percentages summing to 100.
- `Steel_fibre_volume_pct`: measured fibre volume fraction.
- `Curing_age_days`: measured curing age.
- `response_code`: one of `fc`, `fst`, `fflex`, `rcpt`, `wa`, `dm`, `dFc`.
- `response_name`: human-readable response name.
- `value`: measured tabulated value; never imputed.
- `unit`: response unit.
- `source_table`: original thesis/manuscript table identifier.
- `source_page`: source page or table page, where available.
- `verification_status`: current rows are `transcribed_thesis_table`; change to `verified` only after comparison with original laboratory records.
- `verification_note`: discrepancy resolution, correction, or exclusion note.

The combination of composition, fibre dosage, curing age, and response code
must be unique unless the source explicitly documents separate measurements.

## 2. `gpc_bond_strength.csv.gz` — exactly 15 rows

Required columns: `record_id`, `Mix_ID`, `FA_replacement_pct`,
`GGBS_replacement_pct`, `Steel_fibre_volume_pct`, `Curing_age_days`,
`response_code` (must be `fb`), `response_name`, `value`, `unit`,
`source_table`, `source_page`, `verification_status`, and
`verification_note`. Bond strength is descriptive and is not one of the seven
regression responses.

## 3. `m45_reference_observations.csv.gz` — exactly 46 rows

Required columns: `record_id`, `Mix_ID` (M45_OPC), `material_system` (M45 OPC),
`Steel_fibre_volume_pct`, `Curing_age_days`,
`response_code` (one of `fc`, `fst`, `fflex`, `rcpt`, `wa`, `fb`),
`response_name`, `value`, `unit`, `source_table`, `source_page`,
`verification_status`, and `verification_note`. Expected counts are 8 fc, 8 fst, 5 fflex, 11 RCPT,
11 WA, and 3 bond-strength entries. These reference entries must not be added
to the GPC regression dataset.

## Inventory arithmetic

`265 GPC model observations + 15 GPC bond-strength observations + 46 M45
reference observations = 326 entries`.

Do not count a single multi-response experimental condition as one row in this
long-format inventory: each response measurement is a separate property entry.
Do not create row identifiers or source citations retrospectively without
checking the original source record.

## 4. `pareto_28day_candidate_grid.csv.gz` — exactly 25 rows

This derived matrix contains one row for each measured 28-day composition × fibre combination and one column for each of the seven objective responses. It is pivoted from the long-format GPC response inventory and must reconcile to it exactly.

Maximize:
- `Compressive_strength_MPa`
- `Split_tensile_strength_MPa`
- `Flexural_strength_MPa`

Minimize:
- `RCPT_charge_C`
- `Water_absorption_pct`
- `Acid_attack_weight_loss_pct`
- `Acid_attack_compressive_strength_loss_pct`

The file currently contains thesis-transcribed candidate values and carries
`verification_status=transcribed_thesis_table`. It is not a verified
experimental grid. The Pareto script blocks it by default until all rows are
marked `verified`; `--allow-unverified` is reserved for explicitly labelled
exploratory checks.
