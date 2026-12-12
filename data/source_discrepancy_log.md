# Source discrepancy audit

## Status

A 326-entry candidate inventory has been transcribed from the thesis tables and stored in the repository as compressed CSV files. These are **source transcriptions**, not independent verification against original laboratory sheets. The word `verified` is deliberately not used as the row status. The strict release validator therefore remains expected to fail until the authors confirm the records and update the status flags.

## Inventory reconstructed from thesis tables

| Dataset component | Rows | Source |
|---|---:|---|
| GPC model responses | 265 | Thesis Tables 5.1, 5.2, 5.4, 5.5, 5.6, 5.9, 5.10, 5.11 and 5.12 |
| GPC bond strength | 15 | Thesis Table 5.3 |
| M45 reference records | 46 | Thesis Tables 5.1–5.6 and 5.9–5.11 |
| **Total property entries** | **326** | 265 + 15 + 46 |

GPC response counts are 40 compressive strength, 40 split tensile strength, 25 flexural strength, 55 RCPT, 55 water absorption, 25 acid-attack weight loss, and 25 acid-attack compressive-strength loss.

The 25 flexural-strength values in the 28-day five-composition × five-fibre grid have now been transcribed from thesis Table 5.9. No blank or untested combination was filled by interpolation.

## Unresolved discrepancies identified

### 1. Compressive strength: manuscript Table 5a versus thesis Tables 5.1 and 5.9

A direct comparison of the 40 compressive-strength conditions listed in manuscript Table 5a with the corresponding thesis values in Tables 5.1 and 5.9 found **38 differing entries out of 40**. The detailed row-by-row comparison is in `source_discrepancy_register.csv.gz`.

There is an important cross-check: the manuscript Table 1 summary statistics for compressive strength (n = 48 including the eight M45 references; mean 42.68 MPa; SD 19.38 MPa; minimum 10.51 MPa; maximum 66.23 MPa) reproduce the thesis-derived values when the 40 GPC observations are combined with the eight M45 entries. This supports the thesis transcription as the source of those summary statistics, but it does **not** authorize replacing or ignoring the conflicting manuscript Table 5a values. The authors must identify which table is correct for the modelling run.

### 2. RCPT: thesis Tables 5.6 and 5.10

The zero-fibre baseline values in Table 5.6 differ from the corresponding 28- and 56-day entries in the fibre-dose grid in Table 5.10. Ten GPC composition-age pairs were identified in the direct comparison. The candidate modelling file uses Table 5.10 values for the 28-/56-day fibre grid and Table 5.6 values only for the 90-day zero-fibre records. This is a transparent working choice, not a verified reconciliation.

The candidate GPC RCPT set has 11 observations per composition. Manuscript Table 4 reports LOMO test-group sizes of 10, 12, 12, 12, and 9. Those group sizes do not match the current source-table reconstruction and must be reconciled before reproducing the manuscript metrics.

### 3. Water absorption: thesis Tables 5.5 and 5.11

The zero-fibre baseline values in Table 5.5 differ from the corresponding 28-/56-day fibre-grid values in Table 5.11 for nine composition-age pairs. The candidate modelling file uses Table 5.11 for the 28-/56-day fibre grid and Table 5.5 for 90-day zero-fibre records. This is also a provisional source-selection rule, not a verified reconciliation.

### 4. Summary-statistic cross-check

The thesis-derived candidate records plus the M45 references reproduce the manuscript Table 1 summary statistics for compressive strength, split tensile strength, and flexural strength to the displayed precision. RCPT and water-absorption summary means do not match the manuscript Table 1 values exactly. This is an additional reason not to label the entire candidate inventory as verified.

| Response | Manuscript Table 1 mean ± SD (all entries) | Candidate thesis transcription mean ± SD (all entries) |
|---|---:|---:|
| Compressive strength | 42.68 ± 19.38 MPa | 42.68 ± 19.38 MPa |
| Split tensile strength | 2.60 ± 1.02 MPa | 2.60 ± 1.02 MPa |
| Flexural strength | 4.93 ± 1.00 MPa | 4.93 ± 1.00 MPa |
| RCPT | 1805.6 ± 584.8 C | 1819.8 ± 584.8 C |
| Water absorption | 2.14 ± 0.92 % | 2.16 ± 0.91 % |

The above candidate statistics combine the GPC response records with the corresponding M45 reference records, matching the manuscript Table 1 `n all` convention. Values are calculated from the currently transcribed tables; they are not new experimental measurements.

### 5. Bond-strength precision

The thesis Table 5.3 displays bond-strength values rounded to two decimal places. The manuscript text refers to at least one value at greater precision (12.486 MPa). The original unrounded record is not available in the supplied source files. The candidate dataset therefore retains the displayed thesis-table precision and flags the limitation.

## Required author decisions before final release

1. Confirm whether thesis Tables 5.1/5.9 or manuscript Table 5a is authoritative for the 40 compressive-strength records.
2. Reconcile the RCPT zero-fibre values between Tables 5.6 and 5.10 and explain the manuscript LOMO group sizes.
3. Reconcile the water-absorption zero-fibre values between Tables 5.5 and 5.11.
4. Confirm the intended rounding precision for bond-strength records.
5. Compare all 326 transcribed entries with original laboratory records or signed source sheets.
6. Only after those checks, change `verification_status` from `transcribed_thesis_table` to `verified`, run `scripts/06_validate_complete_release.py`, and regenerate the final analysis outputs.

## Interpretation

The repository now contains a complete-count candidate inventory and the analysis code, but the dataset is not yet suitable for an unqualified claim of exact manuscript reproduction. The discrepancy register must accompany any internal review of the dataset and should not be omitted from the authors' verification process.
