# Research Dataset

## Project

This folder contains a preliminary extraction of experimental results for the research on fly ash–ground granulated blast-furnace slag (FA–GGBS) geopolymer concrete and steel-fibre reinforcement.

## Available file

- **FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx** — a preliminary workbook containing extracted values and a record of dataset verification status.

## Workbook contents

The Excel workbook contains the following worksheets:

1. **README** — scope and notes about the workbook.
2. **28d_Grid** — extracted 28-day mechanical-property values across selected FA–GGBS compositions and steel-fibre volume fractions.
3. **Strength_Age_0Fibre** — strength values at selected curing ages for mixtures without steel fibre.
4. **RCPT_WA_28_56d** — extracted rapid chloride penetration and water-absorption values at 28 and 56 days.
5. **Bond_Strength** — extracted bond-strength values for the reported mixtures and curing ages.
6. **Dataset_Status** — notes on extraction coverage, source checks, and unresolved items.

## Response properties covered

The source research reports the following response properties:

- Compressive strength
- Split tensile strength
- Flexural strength
- Rapid chloride penetration
- Water absorption
- Acid-attack weight loss
- Acid-attack strength loss
- Bond strength

The uploaded workbook is a partial extraction. It does **not** yet contain the complete set of all reported observations for every response property.

## Verification and limitations

- Values were transcribed from the available thesis tables and manuscript information where identifiable.
- Some reported values differ between source tables. For example, the manuscript's 28-day compressive-strength grid lists 60.10 MPa for FA0-GGBS100 at 0% fibre, while thesis Table 5.1 lists 60.23 MPa for the same condition. The workbook retains the thesis value and flags source-level verification; this discrepancy must be resolved by the authors against the original laboratory record before final model fitting. Such discrepancies must not be silently reconciled.
- Some flexural-strength combinations are not available in the extracted source material and are left blank rather than estimated.
- Raw specimen-level readings and consistent replicate counts were not available for all results.
- Untested composition, fibre, or curing-age combinations are not to be interpreted as zero or filled by interpolation.
- The workbook must not be treated as the final complete 265-record geopolymer-concrete dataset or as a fully validated modelling dataset.

## Use of the workbook

Please retain the worksheet names and source/verification notes when using or extending the workbook. Before model development or publication, check each value against the original experimental records, resolve documented discrepancies, and record any corrections with their source.

## Status

**Current status: Preliminary extraction uploaded; full dataset verification and completion are pending.**
