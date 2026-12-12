# Processed response-specific extracts

Generate these CSV files from the workbook by running
`data/FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx` using
`python scripts/03_export_response_datasets.py` from the repository root. The
CSV files are generated locally under `data/processed/`; they are not committed
as a separate data release in this repository version.

## Important

The files are source-sheet-specific extracts, not the complete manuscript
modelling dataset. Overlapping sheets have deliberately not been merged because
some overlapping values require source-level reconciliation. The separate CSVs
preserve `Source_table`, `Data_status`, and `Source_Sheet` fields.

| Source worksheet | Response | Exported rows | Notes |
|---|---:|---:|---|
| 28d_Grid | Compressive strength | 25 | 28-day subset |
| 28d_Grid | Split tensile strength | 25 | 28-day subset |
| 28d_Grid | Flexural strength | 9 | 16 of 25 cells were untranscribed |
| 28d_Grid | RCPT | 25 | 28-day subset |
| 28d_Grid | Water absorption | 25 | 28-day subset |
| 28d_Grid | Acid-attack weight loss | 25 | 28-day subset |
| 28d_Grid | Acid-attack strength loss | 25 | 28-day subset |
| Strength_Age_0Fibre | Compressive strength | 20 | Selected entries carry verification notes |
| Strength_Age_0Fibre | Split tensile strength | 20 | Selected entries carry verification notes |
| RCPT_WA_28_56d | RCPT | 50 | 28- and 56-day subset |
| RCPT_WA_28_56d | Water absorption | 50 | 28- and 56-day subset |
| Bond_Strength | Bond strength | 15 | Descriptive; not part of the seven modelled responses |

The 28-day sheet and the age/fibre sheets overlap at some experimental
conditions. Do not concatenate their records until values are reconciled against
the primary source. The manuscript's inventory reports 265 GPC observations
across seven responses, but these CSV files do not yet constitute that complete
inventory.

No blank target was filled, no untested combination was generated, and no
synthetic data were added.
