#!/usr/bin/env python3
"""Export response-specific CSV extracts from the preliminary workbook.

Each source worksheet remains separate. The script does not merge overlapping
sheets, reconcile discrepancies, impute missing values, or create observations.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path
import pandas as pd

KEYS = ["Mix_ID", "FA_replacement_pct", "GGBS_replacement_pct",
        "Steel_fibre_volume_pct", "Curing_age_days"]
RESPONSES = {
    "28d_Grid": [
        "Compressive_strength_MPa", "Split_tensile_strength_MPa",
        "Flexural_strength_MPa", "RCPT_charge_C", "Water_absorption_pct",
        "Acid_attack_weight_loss_pct",
        "Acid_attack_compressive_strength_loss_pct",
    ],
    "Strength_Age_0Fibre": [
        "Compressive_strength_MPa", "Split_tensile_strength_MPa",
    ],
    "RCPT_WA_28_56d": ["RCPT_charge_C", "Water_absorption_pct"],
    "Bond_Strength": ["Bond_strength_MPa"],
}

def safe_name(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", value)

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx")
    parser.add_argument("--output-dir", default="data/processed")
    args = parser.parse_args()

    source = Path(args.input)
    output = Path(args.output_dir)
    if not source.is_file():
        parser.error(f"Workbook not found: {source}")
    output.mkdir(parents=True, exist_ok=True)

    workbook = pd.ExcelFile(source)
    inventory = []
    for sheet, targets in RESPONSES.items():
        if sheet not in workbook.sheet_names:
            raise ValueError(f"Required worksheet is missing: {sheet}")
        frame = pd.read_excel(source, sheet_name=sheet)
        for target in targets:
            required = KEYS + [target]
            missing = [column for column in required if column not in frame.columns]
            if missing:
                raise ValueError(f"{sheet}: missing columns {missing}")

            extras_available = [c for c in ["Source_table", "Data_status"] if c in frame.columns]
            part = frame[KEYS + [target] + extras_available].copy()
            part[target] = pd.to_numeric(part[target], errors="coerce")
            n_source = len(part)
            n_missing = int(part[target].isna().sum())
            part = part.loc[part[target].notna()].copy()
            part["Composition_Group"] = part["Mix_ID"].astype(str)
            part["Source_Sheet"] = sheet

            model_columns = [
                "GGBS_replacement_pct", "Steel_fibre_volume_pct",
                "Curing_age_days", "Composition_Group", target,
            ]
            part = part[model_columns + [c for c in part.columns if c not in model_columns]]
            filename = f"{safe_name(sheet)}__{safe_name(target)}.csv"
            part.to_csv(output / filename, index=False)
            inventory.append({
                "source_sheet": sheet,
                "response": target,
                "source_rows": n_source,
                "exported_measured_rows": len(part),
                "rows_without_response": n_missing,
                "output_file": filename,
                "status": "partial source-sheet extract; verify source notes before modelling",
            })

    inventory_frame = pd.DataFrame(inventory)
    inventory_frame.to_csv(output / "export_inventory.csv", index=False)
    print(inventory_frame.to_string(index=False))
    print(f"\nWrote {len(inventory)} response-specific CSV files to {output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
