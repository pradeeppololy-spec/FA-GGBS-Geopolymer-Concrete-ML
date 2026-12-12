#!/usr/bin/env python3
"""Strict pre-publication validation of the 326-entry manuscript data release."""
from pathlib import Path
import argparse
import pandas as pd

GPC_COUNTS = {"fc": 40, "fst": 40, "fflex": 25, "rcpt": 55, "wa": 55, "dm": 25, "dFc": 25}
M45_COUNTS = {"fc": 8, "fst": 8, "fflex": 5, "rcpt": 11, "wa": 11, "fb": 3}
GPC_REQUIRED = ["record_id", "Mix_ID", "FA_replacement_pct", "GGBS_replacement_pct",
 "Steel_fibre_volume_pct", "Curing_age_days", "response_code", "response_name",
 "value", "unit", "source_table", "source_page", "verification_status", "verification_note"]
BOND_REQUIRED = ["record_id", "Mix_ID", "FA_replacement_pct", "GGBS_replacement_pct",
 "Steel_fibre_volume_pct", "Curing_age_days", "response_code", "response_name",
 "value", "unit", "source_table", "source_page", "verification_status", "verification_note"]
M45_REQUIRED = ["record_id", "Mix_ID", "material_system", "Steel_fibre_volume_pct",
 "Curing_age_days", "response_code", "response_name", "value", "unit",
 "source_table", "source_page", "verification_status", "verification_note"]

def check_file(path, required, expected_rows, label):
    if not path.is_file():
        raise ValueError(f"Missing release file: {path}")
    df = pd.read_csv(path)
    missing = [c for c in required if c not in df]
    if missing:
        raise ValueError(f"{label}: missing columns {missing}")
    if len(df) != expected_rows:
        raise ValueError(f"{label}: expected {expected_rows} rows, found {len(df)}")
    if df[required].isna().any().any():
        counts = df[required].isna().sum()
        raise ValueError(f"{label}: missing required values {counts[counts>0].to_dict()}")
    if df.record_id.astype(str).duplicated().any():
        raise ValueError(f"{label}: duplicate record_id")
    status = df.verification_status.astype(str).str.strip().str.lower()
    if not status.eq("verified").all():
        raise ValueError(f"{label}: all rows must have verification_status=verified")
    if not pd.to_numeric(df.value, errors="coerce").notna().all():
        raise ValueError(f"{label}: non-numeric response value")
    return df

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data-dir", default="data")
    a = p.parse_args()
    root = Path(a.data_dir)
    gpc = check_file(root/"gpc_model_observations.csv.gz", GPC_REQUIRED, 265, "GPC model data")
    bond = check_file(root/"gpc_bond_strength.csv.gz", BOND_REQUIRED, 15, "GPC bond data")
    m45 = check_file(root/"m45_reference_observations.csv.gz", M45_REQUIRED, 46, "M45 reference data")
    actual_gpc = gpc.response_code.value_counts().to_dict()
    actual_m45 = m45.response_code.value_counts().to_dict()
    if actual_gpc != GPC_COUNTS:
        raise ValueError(f"GPC response inventory mismatch. Expected {GPC_COUNTS}; found {actual_gpc}")
    if set(bond.response_code.astype(str)) != {"fb"}:
        raise ValueError("GPC bond file must contain only response_code=fb")
    if actual_m45 != M45_COUNTS:
        raise ValueError(f"M45 response inventory mismatch. Expected {M45_COUNTS}; found {actual_m45}")
    fa = pd.to_numeric(gpc.FA_replacement_pct, errors="coerce")
    gg = pd.to_numeric(gpc.GGBS_replacement_pct, errors="coerce")
    if not ((fa + gg - 100).abs() < 1e-8).all():
        raise ValueError("GPC FA and GGBS percentages must sum to 100 for every row.")
    keys = ["Mix_ID", "Steel_fibre_volume_pct", "Curing_age_days", "response_code"]
    if gpc.duplicated(keys).any():
        raise ValueError("Duplicate GPC mixture/fibre/age/response observations detected.")
    total = len(gpc)+len(bond)+len(m45)
    print("PASS: source-verified data inventory")
    print(f"GPC model observations: {len(gpc)}")
    print(f"GPC bond observations: {len(bond)}")
    print(f"M45 reference entries: {len(m45)}")
    print(f"Total property entries: {total}")
    print("This validates counts, structure, and declared verification flags; it does not independently authenticate source values.")

if __name__ == "__main__":
    main()
