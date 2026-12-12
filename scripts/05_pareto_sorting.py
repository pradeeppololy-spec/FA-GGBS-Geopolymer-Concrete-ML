#!/usr/bin/env python3
"""Deterministic seven-objective Pareto sorting of the measured 28-day grid.

Requires exactly 25 complete, source-verified rows (five compositions x five
fibre levels), with all seven manuscript objectives measured. No imputation,
interpolation, tolerance, normalization, or synthetic rows are used.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd

MAXIMIZE = ["Compressive_strength_MPa", "Split_tensile_strength_MPa",
            "Flexural_strength_MPa"]
MINIMIZE = ["RCPT_charge_C", "Water_absorption_pct",
            "Acid_attack_weight_loss_pct",
            "Acid_attack_compressive_strength_loss_pct"]
KEYS = ["Mix_ID", "FA_replacement_pct", "GGBS_replacement_pct",
        "Steel_fibre_volume_pct", "Curing_age_days"]
OBJECTIVES = MAXIMIZE + MINIMIZE

def dominates(a, b):
    weak = all(a[c] >= b[c] for c in MAXIMIZE) and all(a[c] <= b[c] for c in MINIMIZE)
    strict = any(a[c] > b[c] for c in MAXIMIZE) or any(a[c] < b[c] for c in MINIMIZE)
    return weak and strict

def non_dominated_sort(frame):
    remaining = list(frame.index)
    ranks = {}
    rank = 1
    while remaining:
        front = []
        for i in remaining:
            if not any(dominates(frame.loc[j], frame.loc[i])
                       for j in remaining if j != i):
                front.append(i)
        if not front:
            raise RuntimeError("No Pareto front found; inspect objective values.")
        for i in front:
            ranks[i] = rank
        remaining = [i for i in remaining if i not in front]
        rank += 1
    result = frame.copy()
    result["Pareto_front"] = pd.Series(ranks)
    return result.sort_values(["Pareto_front", "Mix_ID", "Steel_fibre_volume_pct"])

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", default="data/FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx")
    p.add_argument("--sheet", default="28d_Grid")
    p.add_argument("--output-dir", default="results/pareto")
    p.add_argument("--allow-unverified", action="store_true",
                   help="Override source-status gate for a clearly labelled exploratory run.")
    a = p.parse_args()
    input_path = Path(a.input)
    if input_path.suffix.lower() in {".csv", ".gz"}:
        data = pd.read_csv(input_path, compression="infer")
    else:
        data = pd.read_excel(input_path, sheet_name=a.sheet)
    missing_cols = [c for c in KEYS + OBJECTIVES if c not in data]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
    if len(data) != 25:
        raise ValueError(f"Expected exactly 25 measured grid rows; found {len(data)}.")
    if data.duplicated(["Mix_ID", "Steel_fibre_volume_pct", "Curing_age_days"]).any():
        raise ValueError("Duplicate mixture/fibre/age keys detected.")
    if data.Curing_age_days.nunique() != 1 or data.Curing_age_days.iloc[0] != 28:
        raise ValueError("Input must contain only the measured 28-day grid.")
    if data.Mix_ID.nunique() != 5 or data.Steel_fibre_volume_pct.nunique() != 5:
        raise ValueError("Expected five binder compositions and five fibre levels.")
    for c in OBJECTIVES:
        data[c] = pd.to_numeric(data[c], errors="coerce")
    missing = data[OBJECTIVES].isna().sum()
    if missing.any():
        raise ValueError("Incomplete seven-objective grid; missing values: " +
                         str(missing[missing > 0].to_dict()))
    if "verification_status" in data and not a.allow_unverified:
        status = data.verification_status.fillna("").astype(str).str.strip().str.lower()
        good = status.eq("verified")
        if not good.all():
            raise ValueError(f"{int((~good).sum())} rows are not independently verified; sorting blocked.")
    if "Data_status" in data and not a.allow_unverified:
        status = data.Data_status.fillna("").astype(str).str.strip().str.lower()
        good = status.eq("verified") | status.str.startswith("verified;")
        if not good.all():
            raise ValueError(f"{int((~good).sum())} rows are not explicitly marked verified; sorting blocked.")
    result = non_dominated_sort(data)
    out = Path(a.output_dir); out.mkdir(parents=True, exist_ok=True)
    result.to_csv(out / "pareto_all_fronts.csv", index=False)
    result[result.Pareto_front == 1].to_csv(out / "pareto_front_1.csv", index=False)
    print(result[KEYS + OBJECTIVES + ["Pareto_front"]].to_string(index=False))
    print(f"Outputs written to {out}")

if __name__ == "__main__":
    main()
