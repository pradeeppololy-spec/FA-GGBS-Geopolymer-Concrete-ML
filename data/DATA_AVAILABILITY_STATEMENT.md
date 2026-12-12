# Data availability

## Manuscript-ready statement (for use after the complete deposit is published)

**Data availability:** The processed modelling dataset, comprising the 265 GPC observations used for regression and sorting and the verified 326-entry dataset inventory, together with the Python scripts required to reproduce leave-one-composition-group-out (LOMO) and leave-one-fibre-level-out (LOFO) validation, permutation-sensitivity analysis, and 28-day non-dominated sorting, will be deposited in a public repository before publication, subject to institutional requirements governing the underlying laboratory records. The repository name, persistent version-specific DOI, and access link will be provided in the final published article.

**Important:** Use this future-tense statement only while the complete deposit is being prepared. Once the files have been deposited and checked, replace it with an availability statement that identifies the actual repository record, version, DOI, and access link. Do not describe the dataset as verified or the analyses as reproducible until the source records, scripts, and outputs have been checked.

## Current GitHub repository release

The project repository is currently available at:

https://github.com/pradeeppololy-spec/FA-GGBS-Geopolymer-Concrete-ML

The current GitHub release contains a preliminary, source-traceable Excel extraction and scripts for dataset auditing, response-specific CSV export, and exploratory RF/GPR validation. It is not yet the complete 265-observation GPC modelling dataset or the verified 326-entry inventory. Some response coverage is incomplete, and selected overlapping source-table entries require reconciliation against the original laboratory records. The current release also does not yet provide verified, complete implementations and outputs for all four analyses named in the manuscript-ready statement.

Accordingly, the current GitHub repository should be treated as a project workspace and preliminary reproducibility package, not as the completed public data deposit. Missing or untested values must not be imputed or fabricated to make the dataset appear complete. Response-specific extracts must remain traceable to their source worksheets until overlapping conditions and discrepancies have been resolved.

## Checklist before final publication

- [ ] Reconcile the complete 265-observation GPC modelling dataset against the original laboratory records and source tables.
- [ ] Verify the 326-entry inventory, including the GPC bond-strength and M45 OPC reference records, and document how each category is counted.
- [ ] Resolve duplicate-condition discrepancies and document any exclusions or corrections.
- [ ] Confirm that every modelled response has the required observations, units, predictors, group identifiers, and source provenance.
- [ ] Complete and test the LOMO and LOFO validation scripts.
- [ ] Complete and test the permutation-sensitivity analysis script.
- [ ] Complete and test the 28-day non-dominated-sorting script, including the objective directions and treatment of constraints.
- [ ] Run the scripts from a clean environment and check that the deposited outputs can be regenerated.
- [ ] Add a data dictionary, software/dependency information, run instructions, and a record of random seeds and model settings.
- [ ] Obtain any required institutional clearance for public release of the underlying laboratory records.
- [ ] Create a versioned public archive (for example, a repository release linked to a DOI-minting archive), verify that the DOI resolves to the deposited version, and cite that DOI in the manuscript.
- [ ] Replace the planned statement above with the final statement containing the actual repository name, DOI, version, and access link.

