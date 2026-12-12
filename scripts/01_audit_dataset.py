"""
Dataset audit for the FA-GGBS geopolymer concrete project.

Run from the repository root:
    python scripts/01_audit_dataset.py

This script checks the uploaded preliminary workbook. It does not train models,
impute missing values, interpolate untested combinations, or claim that the
partial workbook is the complete 265-record modelling dataset.
"""

from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = ROOT / "data" / "FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx"
OUTPUT_DIR = ROOT / "results"
REPORT_PATH = OUTPUT_DIR / "dataset_audit_report.txt"

EXPECTED_SHEETS = [
    "README",
    "28d_Grid",
    "Strength_Age_0Fibre",
    "RCPT_WA_28_56d",
    "Bond_Strength",
    "Dataset_Status",
]

KEY_COLUMNS = [
    "Mix_ID",
    "FA_replacement_pct",
    "GGBS_replacement_pct",
    "Steel_fibre_volume_pct",
    "Curing_age_days",
]


def main():
    if not WORKBOOK.exists():
        print(f"ERROR: Workbook not found: {WORKBOOK}")
        sys.exit(1)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    xls = pd.ExcelFile(WORKBOOK)
    lines = []
    lines.append("FA-GGBS PRELIMINARY DATASET AUDIT")
    lines.append("=" * 40)
    lines.append(f"Workbook: {WORKBOOK.name}")
    lines.append("Status: preliminary extraction; not the complete modelling dataset.")
    lines.append("")

    missing_sheets = [s for s in EXPECTED_SHEETS if s not in xls.sheet_names]
    lines.append("WORKSHEET CHECK")
    lines.append(f"Found worksheets: {', '.join(xls.sheet_names)}")
    lines.append(f"Missing expected worksheets: {missing_sheets or 'None'}")
    lines.append("")

    audit_failed = bool(missing_sheets)

    for sheet_name in EXPECTED_SHEETS:
        if sheet_name not in xls.sheet_names or sheet_name == "README":
            continue

        df = pd.read_excel(WORKBOOK, sheet_name=sheet_name)
        lines.append(f"[{sheet_name}]")
        lines.append(f"Rows (excluding header): {len(df)}")
        absent_keys = [c for c in KEY_COLUMNS if c not in df.columns]
        if absent_keys:
            lines.append(f"Missing key columns: {absent_keys}")
            audit_failed = True
        else:
            missing_keys = int(df[KEY_COLUMNS].isna().any(axis=1).sum())
            lines.append(f"Rows with one or more missing identifiers: {missing_keys}")
            if missing_keys:
                audit_failed = True

        response_columns = [
            c for c in df.columns
            if c not in KEY_COLUMNS and c not in {"Source_table", "Data_status"}
        ]
        for col in response_columns:
            if pd.api.types.is_numeric_dtype(df[col]):
                missing = int(df[col].isna().sum())
                lines.append(f"  {col}: missing {missing} / {len(df)}")
        if "Data_status" in df.columns:
            lines.append("Data status counts:")
            for label, count in df["Data_status"].fillna("Unlabelled").value_counts().items():
                lines.append(f"  {label}: {count}")
        lines.append("")

    if "Dataset_Status" in xls.sheet_names:
        status = pd.read_excel(WORKBOOK, sheet_name="Dataset_Status")
        lines.append("[Dataset_Status notes]")
        for _, row in status.iterrows():
            component = row.get("Dataset_component", "")
            expected = row.get("Manuscript_inventory_count_or_expected", "")
            caveat = row.get("Status_and_caveat", "")
            lines.append(f"- {component} | expected/inventory: {expected} | {caveat}")
        lines.append("")

    lines.append("MODELLING GATE")
    lines.append(
        "Do not run RF/GPR model fitting on this workbook as if it were the "
        "complete 265-record dataset. Resolve source discrepancies, complete "
        "the response-specific records, and confirm observation/group identifiers first."
    )
    lines.append(
        "This audit is descriptive only. It does not determine whether each "
        "observation is scientifically valid."
    )

    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"\nAudit report saved to: {REPORT_PATH}")

    # A non-zero exit status signals that the expected workbook structure
    # or row identifiers need attention. Partial response values are reported,
    # not automatically treated as an error.
    if audit_failed:
        sys.exit(2)


if __name__ == "__main__":
    main()
