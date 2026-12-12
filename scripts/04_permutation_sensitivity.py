#!/usr/bin/env python3
"""Manuscript-aligned RF permutation sensitivity analysis.

Importance is the decrease in training-fold R² after independently permuting
one predictor. It is computed on each four-composition LOMO training partition
(30 repeats per predictor), plus a separate 50-repeat full-data descriptive
check. This is an in-sample sensitivity diagnostic, not out-of-sample
permutation importance or a causal effect. Independent permutation of fibre
and age can create unmeasured combinations in this incomplete factorial design.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
from sklearn.model_selection import LeaveOneGroupOut

FEATURES = ["GGBS_replacement_pct", "Steel_fibre_volume_pct", "Curing_age_days"]
GROUP = "Composition_Group"

def importance_for_fit(model, X, y, repeats, rng, fold_label):
    baseline = float(r2_score(y, model.predict(X)))
    rows = []
    for feature in FEATURES:
        scores = []
        for repeat in range(1, repeats + 1):
            permuted = X.copy()
            permuted[feature] = rng.permutation(permuted[feature].to_numpy())
            score = float(r2_score(y, model.predict(permuted)))
            scores.append(baseline - score)
            rows.append({"partition": fold_label, "feature": feature,
                         "repeat": repeat, "baseline_train_R2": baseline,
                         "permuted_train_R2": score, "delta_R2": baseline-score})
    return rows

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", required=True)
    p.add_argument("--target", required=True)
    p.add_argument("--output-dir", default="results/permutation")
    p.add_argument("--repeats", type=int, default=30)
    p.add_argument("--full-data-repeats", type=int, default=50)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--allow-preliminary", action="store_true")
    a = p.parse_args()
    if a.repeats < 1 or a.full_data_repeats < 1:
        p.error("Repeat counts must be positive.")
    data = pd.read_csv(a.input)
    required = FEATURES + [GROUP, a.target]
    missing = [c for c in required if c not in data]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    if "Data_status" in data and not a.allow_preliminary:
        flagged = data.Data_status.fillna("").astype(str).str.lower().str.contains(
            "verify|discrepancy|not verified|unverified")
        if flagged.any():
            raise ValueError(f"{int(flagged.sum())} rows require source verification.")
    if "verification_status" in data and not a.allow_preliminary:
        not_verified = ~data.verification_status.fillna("").astype(str).str.lower().eq("verified")
        if not_verified.any():
            raise ValueError(f"{int(not_verified.sum())} rows are not independently verified.")
    data = data[required].copy()
    for c in FEATURES + [a.target]:
        data[c] = pd.to_numeric(data[c], errors="coerce")
    if data.isna().any().any():
        raise ValueError("Missing/non-numeric model values; no imputation is performed.")
    if data[GROUP].nunique() != 5:
        raise ValueError("Expected five composition groups for manuscript LOMO.")
    if data[GROUP].value_counts().min() < 2:
        raise ValueError("Each composition group must contain at least two rows.")
    X, y = data[FEATURES], data[a.target].astype(float)
    rng = np.random.default_rng(a.seed)
    logo = LeaveOneGroupOut()
    all_rows = []
    for fold, (train, test) in enumerate(logo.split(X, y, groups=data[GROUP]), 1):
        Xtr, ytr = X.iloc[train], y.iloc[train]
        model = RandomForestRegressor(n_estimators=300, random_state=42)
        model.fit(Xtr, ytr)
        heldout = str(data.iloc[test][GROUP].iloc[0])
        all_rows += importance_for_fit(model, Xtr, ytr, a.repeats, rng,
                                       f"LOMO_fold_{fold}_heldout_{heldout}")
    full_model = RandomForestRegressor(n_estimators=300, random_state=42)
    full_model.fit(X, y)
    all_rows += importance_for_fit(full_model, X, y, a.full_data_repeats,
                                   rng, "full_data_descriptive_check")
    out = Path(a.output_dir); out.mkdir(parents=True, exist_ok=True)
    raw = pd.DataFrame(all_rows)
    raw.to_csv(out / "permutation_sensitivity_raw.csv", index=False)
    fold_rows = raw[raw.partition.str.startswith("LOMO_fold")]
    # First average the 30 shuffles within each held-out-composition fold;
    # then summarize those five fold-level means as mean ± SD across folds.
    fold_means = (fold_rows.groupby(["partition", "feature"]).delta_R2
                  .mean().reset_index(name="fold_mean_delta_R2"))
    fold_means.to_csv(out / "permutation_sensitivity_lomo_fold_means.csv", index=False)
    summary = (fold_means.groupby("feature").fold_mean_delta_R2
               .agg(mean_delta_R2="mean", sd_delta_R2="std", n="count").reset_index())
    summary.to_csv(out / "permutation_sensitivity_lomo_summary.csv", index=False)
    full = (raw[raw.partition.eq("full_data_descriptive_check")]
            .groupby("feature").delta_R2
            .agg(mean_delta_R2="mean", sd_delta_R2="std", n="count").reset_index())
    full.to_csv(out / "permutation_sensitivity_full_data_check.csv", index=False)
    print(summary.to_string(index=False))
    print(f"Outputs written to {out}")

if __name__ == "__main__":
    main()
