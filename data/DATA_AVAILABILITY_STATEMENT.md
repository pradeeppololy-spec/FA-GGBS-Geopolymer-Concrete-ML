# Data availability statement — current repository release

The repository is publicly available at:

https://github.com/pradeeppololy-spec/FA-GGBS-Geopolymer-Concrete-ML

This release contains a preliminary, source-traceable Excel extraction and
executable scripts for dataset auditing, response-specific CSV export, and
exploratory RF/GPR validation. The response-specific CSV files can be generated
locally by running `scripts/03_export_response_datasets.py`; they are not
currently committed as a separate complete data release.

The deposited workbook is not the complete 265-observation GPC modelling
dataset or the full 326-entry inventory described in the manuscript. Some
response coverage is incomplete, and selected overlapping source-table entries
require reconciliation against the original laboratory records. Missing or
untested values have not been imputed or fabricated.

Accordingly, this repository release supports inspection of the available
partial extraction and the documented workflow; it does not, by itself, permit
exact reproduction of all manuscript analyses. The complete processed dataset
and final reproducibility materials should be deposited as a versioned release
after source-level verification and any required institutional clearance. A
persistent archive DOI should then be added here and to the manuscript.
