#!/usr/bin/env python3
"""Train RF and GPR models with random, leave-one-composition-out, and
leave-one-fibre-dosage-out validation on a complete response-specific dataset.

This script deliberately expects a prepared long-form CSV. The repository's
current Excel workbook is a preliminary partial extraction and is NOT a valid
input for reproducing the manuscript's full modelling dataset.

Required CSV columns:
    GGBS_replacement_pct
    Steel_fibre_volume_pct
    Curing_age_days
    Composition_Group
    <response column selected with --target>

Use one CSV per response. Do not combine different response sheets into one
target column unless the records and missingness have been independently
verified. No imputation, interpolation, or synthetic augmentation is applied.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import warnings

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.ensemble import RandomForestRegressor
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, WhiteKernel
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold, LeaveOneGroupOut
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


FEATURES = [
    "GGBS_replacement_pct",
    "Steel_fibre_volume_pct",
    "Curing_age_days",
]
GROUP_COLUMN = "Composition_Group"
FIBRE_COLUMN = "Steel_fibre_volume_pct"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run RF/GPR validation on a complete response-specific CSV."
    )
    parser.add_argument("--input", required=True, help="Path to response-specific CSV.")
    parser.add_argument("--target", required=True, help="Exact response column name.")
    parser.add_argument(
        "--output-dir", default="results/model_runs", help="Directory for CSV/JSON outputs."
    )
    parser.add_argument(
        "--allow-preliminary",
        action="store_true",
        help=("Explicitly allow a preliminary/incomplete dataset. "
              "Do not use this for manuscript-level performance claims."),
    )
    return parser.parse_args()


def load_and_validate(path: Path, target: str, allow_preliminary: bool) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"Input CSV not found: {path}")

    frame = pd.read_csv(path)
    required = FEATURES + [GROUP_COLUMN, target]
    missing_columns = [column for column in required if column not in frame.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    if "Data_status" in frame.columns:
        status_text = frame["Data_status"].fillna("").astype(str).str.lower()
        flagged = status_text.str.contains("verify|discrepancy|not verified|unverified", regex=True)
        if flagged.any() and not allow_preliminary:
            raise ValueError(
                f"{int(flagged.sum())} rows carry source-verification notes. "
                "Resolve them against the original records, or use --allow-preliminary "
                "for explicitly exploratory analysis."
            )
    if "verification_status" in frame.columns:
        not_verified = ~frame["verification_status"].fillna("").astype(str).str.lower().eq("verified")
        if not_verified.any() and not allow_preliminary:
            raise ValueError(
                f"{int(not_verified.sum())} rows are transcribed but not independently verified. "
                "Resolve against the original laboratory records, or use --allow-preliminary "
                "for explicitly exploratory analysis."
            )

    frame = frame[required].copy()
    for column in FEATURES + [target]:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")

    missing_counts = frame[required].isna().sum()
    if missing_counts.any():
        details = missing_counts[missing_counts > 0].to_dict()
        raise ValueError(
            "Missing/non-numeric required values detected. Resolve against source data; "
            f"this script will not impute them. Counts: {details}"
        )

    if (frame[GROUP_COLUMN].astype(str).str.strip() == "").any():
        raise ValueError("Composition_Group contains blank values.")

    if len(frame) < 5:
        raise ValueError("At least five complete observations are required.")

    composition_count = frame[GROUP_COLUMN].nunique()
    fibre_count = frame[FIBRE_COLUMN].nunique()
    if composition_count < 2:
        raise ValueError("At least two composition groups are required for LOMO.")
    if fibre_count < 2:
        raise ValueError("At least two fibre dosage groups are required for LOFO.")

    if not allow_preliminary:
        if composition_count < 5:
            raise ValueError(
                f"Only {composition_count} composition groups found; expected five "
                "for the manuscript design. Check the prepared dataset or explicitly "
                "use --allow-preliminary for exploratory analysis."
            )
        if fibre_count < 5:
            raise ValueError(
                f"Only {fibre_count} fibre dosage groups found; expected five "
                "for the manuscript design. Check the prepared dataset or explicitly "
                "use --allow-preliminary for exploratory analysis."
            )

    return frame


def metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, float]:
    return {
        "R2": float(r2_score(y_true, y_pred)),
        "RMSE": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "MAE": float(mean_absolute_error(y_true, y_pred)),
    }


def make_models() -> dict[str, object]:
    rf = RandomForestRegressor(
        n_estimators=300,
        random_state=42,
        n_jobs=None,
    )

    # Feature scaling is fitted inside each training fold through the Pipeline.
    # GPR target normalization is performed by GaussianProcessRegressor.
    gpr = Pipeline(
        steps=[
            ("scale", StandardScaler()),
            (
                "model",
                GaussianProcessRegressor(
                    kernel=RBF(length_scale=np.ones(len(FEATURES))) + WhiteKernel(),
                    normalize_y=True,
                    n_restarts_optimizer=3,
                    random_state=42,
                ),
            ),
        ]
    )
    return {"RF": rf, "GPR": gpr}


def evaluate_scheme(
    model: object,
    X: pd.DataFrame,
    y: pd.Series,
    splits: list[tuple[np.ndarray, np.ndarray]],
    scheme: str,
    model_name: str,
    groups: pd.Series | None = None,
) -> tuple[dict, list[dict], list[dict]]:
    y_true_all: list[float] = []
    y_pred_all: list[float] = []
    fold_rows: list[dict] = []
    prediction_rows: list[dict] = []

    for fold_number, (train_idx, test_idx) in enumerate(splits, start=1):
        estimator = clone(model)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            estimator.fit(X.iloc[train_idx], y.iloc[train_idx])
            predictions = estimator.predict(X.iloc[test_idx])

        y_true = y.iloc[test_idx].to_numpy(dtype=float)
        y_pred = np.asarray(predictions, dtype=float)
        y_true_all.extend(y_true.tolist())
        y_pred_all.extend(y_pred.tolist())

        heldout_labels = (
            sorted(set(groups.iloc[test_idx].astype(str)))
            if groups is not None else []
        )
        heldout_label = ";".join(heldout_labels)
        fold_result = {
            "model": model_name,
            "validation": scheme,
            "fold": fold_number,
            "heldout_group": heldout_label,
            "n_train": int(len(train_idx)),
            "n_test": int(len(test_idx)),
            **metrics(y_true, y_pred),
            "warnings": " | ".join(str(item.message) for item in caught),
        }
        fold_rows.append(fold_result)
        for local_position, row_index in enumerate(test_idx):
            prediction_rows.append({
                "model": model_name,
                "validation": scheme,
                "fold": fold_number,
                "row_index": int(row_index),
                "heldout_group": (
                    str(groups.iloc[row_index]) if groups is not None else ""
                ),
                "y_true": float(y_true[local_position]),
                "y_pred": float(y_pred[local_position]),
                "residual_true_minus_pred": float(
                    y_true[local_position] - y_pred[local_position]
                ),
            })

    pooled = {
        "model": model_name,
        "validation": scheme,
        "n_observations": int(len(y_true_all)),
        **metrics(np.asarray(y_true_all), np.asarray(y_pred_all)),
    }
    return pooled, fold_rows, prediction_rows


def main() -> int:
    args = parse_args()
    input_path = Path(args.input)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        data = load_and_validate(input_path, args.target, args.allow_preliminary)
    except Exception as exc:
        print(f"DATA VALIDATION FAILED: {exc}", file=sys.stderr)
        return 2

    X = data[FEATURES]
    y = data[args.target].astype(float)

    random_cv = KFold(n_splits=5, shuffle=True, random_state=42)
    lomo_cv = LeaveOneGroupOut()
    lofo_cv = LeaveOneGroupOut()

    schemes = {
        "random_5fold": list(random_cv.split(X, y)),
        "LOMO_composition": list(lomo_cv.split(X, y, groups=data[GROUP_COLUMN])),
        "LOFO_fibre_dosage": list(lofo_cv.split(X, y, groups=data[FIBRE_COLUMN])),
    }

    pooled_rows: list[dict] = []
    fold_rows: list[dict] = []
    prediction_rows: list[dict] = []
    for model_name, model in make_models().items():
        for scheme_name, split_list in schemes.items():
            group_values = (
                data[GROUP_COLUMN] if scheme_name == "LOMO_composition"
                else data[FIBRE_COLUMN] if scheme_name == "LOFO_fibre_dosage"
                else None
            )
            pooled, folds, predictions = evaluate_scheme(
                model, X, y, split_list, scheme_name, model_name, group_values
            )
            pooled_rows.append(pooled)
            fold_rows.extend(folds)
            prediction_rows.extend(predictions)

    stem = input_path.stem
    pooled_path = output_dir / f"{stem}_{args.target}_pooled_metrics.csv"
    folds_path = output_dir / f"{stem}_{args.target}_fold_metrics.csv"
    metadata_path = output_dir / f"{stem}_{args.target}_run_metadata.json"
    predictions_path = output_dir / f"{stem}_{args.target}_oof_predictions.csv"
    group_metrics_path = output_dir / f"{stem}_{args.target}_lomo_group_metrics.csv"

    pd.DataFrame(pooled_rows).to_csv(pooled_path, index=False)
    pd.DataFrame(fold_rows).to_csv(folds_path, index=False)
    prediction_frame = pd.DataFrame(prediction_rows)
    prediction_frame.to_csv(predictions_path, index=False)
    lomo_predictions = prediction_frame[
        prediction_frame["validation"].eq("LOMO_composition")
    ]
    group_rows = []
    for (model_name, group_name), part in lomo_predictions.groupby(
        ["model", "heldout_group"]
    ):
        group_rows.append({
            "model": model_name,
            "heldout_composition": group_name,
            "n_test": int(len(part)),
            "RMSE": float(np.sqrt(mean_squared_error(part.y_true, part.y_pred))),
            "MAE": float(mean_absolute_error(part.y_true, part.y_pred)),
            "signed_bias_true_minus_pred": float(
                np.mean(part.y_true - part.y_pred)
            ),
        })
    pd.DataFrame(group_rows).to_csv(group_metrics_path, index=False)

    metadata = {
        "input_file": str(input_path),
        "target": args.target,
        "n_observations": int(len(data)),
        "n_composition_groups": int(data[GROUP_COLUMN].nunique()),
        "fibre_dosage_levels": sorted(
            float(value) for value in data[FIBRE_COLUMN].unique()
        ),
        "features": FEATURES,
        "validation": [
            "single shuffled 5-fold split (random_state=42)",
            "leave-one-composition-group-out",
            "leave-one-fibre-dosage-level-out",
        ],
        "models": {
            "RF": "300 trees; random_state=42; other scikit-learn defaults",
            "GPR": "StandardScaler within each training fold; anisotropic RBF + WhiteKernel; "
                   "normalize_y=True; 3 optimizer restarts",
        },
        "preliminary_data_override_used": bool(args.allow_preliminary),
        "warning": (
            "Exploratory results only if the input is incomplete or preliminary. "
            "Do not describe them as reproduction of the full manuscript dataset."
        ),
        "no_imputation_or_interpolation": True,
    }
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    print("Completed model evaluation.")
    print(f"Pooled metrics: {pooled_path}")
    print(f"Fold metrics:   {folds_path}")
    print(f"OOF predictions:{predictions_path}")
    print(f"LOMO group metrics: {group_metrics_path}")
    print(f"Run metadata:   {metadata_path}")
    print("\nPooled out-of-fold metrics:")
    print(pd.DataFrame(pooled_rows).to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
