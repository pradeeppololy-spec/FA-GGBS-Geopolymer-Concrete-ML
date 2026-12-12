# Methodology and Reproducibility Notes

## 1. Scope

This document records the modelling and validation procedure described in the research manuscript, “Group aware validation and generalization limits of machine learning models for steel fibre reinforced fly ash slag geopolymer concrete.” It is intended to make the reported workflow easier to inspect and reproduce.

The analysis compares Random Forest (RF) and Gaussian Process Regression (GPR) for ambient-cured steel-fibre-reinforced fly ash–ground granulated blast-furnace slag (FA–GGBS) geopolymer concrete.

> **Reproducibility status:** The repository contains executable dataset-audit and response-export scripts plus an RF/GPR validation framework. The complete source dataset and the full permutation-importance and non-dominated-sorting reproduction workflow are not yet deposited. The package must not be described as a complete reproduction until those items are verified.

## 2. Dataset structure and modelling variables

The manuscript describes five FA:GGBS binder compositions, five steel-fibre volume fractions, and multiple curing ages. Because FA and GGBS form a constant-sum binder composition, they are represented by one composition coordinate: GGBS replacement level. Steel-fibre volume fraction and curing age are the other two predictors.

The modelling input vector is therefore:

- x1: GGBS replacement level (composition coordinate)
- x2: steel-fibre volume fraction
- x3: curing age

The Portland-cement M45 reference is retained for descriptive benchmarking but excluded from composition-generalization models because it is chemically distinct from the FA–GGBS geopolymer system.

The manuscript reports multiple response properties. The abstract reports complete RF/GPR comparisons for five principal responses. The repository workbook is currently a **partial extraction** and must not be assumed to reproduce the complete modelling dataset or every response-level analysis.

## 3. Models

### 3.1 Random Forest regression

The reported RF configuration uses:

- Number of trees: 300
- Random state: 42
- Other settings: scikit-learn defaults

The RF configuration is fixed in advance. The manuscript states that RF hyperparameters were not tuned through an inner search or nested cross-validation.

### 3.2 Gaussian Process Regression

The reported GPR uses an anisotropic squared-exponential (RBF) covariance kernel combined with a WhiteKernel noise term. Each of the three standardized input dimensions has its own length-scale parameter. The kernel also includes signal-variance and noise-variance parameters.

Reported fitting settings:

- Input features standardized using training-fold means and standard deviations.
- Target normalization enabled (normalize_y=True) within each training fit.
- RBF length scales initialized at 1.0.
- RBF length-scale bounds reported as (1e-5, 1e5).
- L-BFGS-B optimizer.
- Three optimizer restarts within each cross-validation training fold.
- Five optimizer restarts for the separate full-data fit used only for the illustrative uncertainty surface in Figure 5.

The manuscript notes that exact custom WhiteKernel bounds and any convergence warnings or failed fits should be checked against the archived analysis script. Those implementation details are therefore not asserted here as independently verified.

## 4. Validation design

Three validation schemes are reported for each response and both models.

### 4.1 Random five-fold cross-validation

A single random five-fold partition is generated using random_state=42. It is not repeated across multiple random seeds.

Because observations from the same FA:GGBS composition may occur in both training and test folds, this scheme estimates interpolation among known compositions. It does not directly measure performance on a wholly unseen binder composition.

### 4.2 Leave-one-composition-group-out (LOMO)

LOMO uses GroupKFold, with FA:GGBS composition identity as the grouping variable. Each fold withholds one of the five compositions from training and uses it for testing.

This evaluates prediction for a binder composition absent from the corresponding training fold.

### 4.3 Leave-one-fibre-level-out (LOFO)

LOFO uses GroupKFold, with steel-fibre dosage as the grouping variable. Each fold withholds one fibre level while retaining all five binder compositions in the training data.

This evaluates prediction at an unseen fibre dosage within the binder compositions represented in training.

## 5. Leakage control and model-comparison qualification

The manuscript states that no hyperparameter search was performed using held-out observations. GPR preprocessing and hyperparameter optimization were performed within each training fold; held-out fold statistics were not used to standardize the inputs or fit the GPR hyperparameters.

The model configurations are not equally tuned: RF uses a fixed pre-specified configuration, whereas GPR re-optimizes its kernel hyperparameters by maximizing log marginal likelihood within each training fold. This difference in model adaptability should be considered when comparing RF and GPR results.

The random five-fold scheme can place observations from the same composition in both training and test partitions. Therefore, random-split results should not be interpreted as equivalent to unseen-composition validation. LOMO is the direct composition-group holdout test described in the manuscript.

## 6. Performance metrics

Predictive performance is evaluated using the coefficient of determination (R²), root-mean-square error (RMSE), and mean absolute error (MAE).

For measured values y_i, predictions yhat_i, sample mean ybar, and n observations:

- R² = 1 - sum((y_i - yhat_i)²) / sum((y_i - ybar)²)
- RMSE = sqrt(sum((y_i - yhat_i)²) / n)
- MAE = sum(abs(y_i - yhat_i)) / n

The manuscript reports pooled cross-validation metrics calculated from out-of-fold predictions across the corresponding validation partitions.

## 7. Interpretation and limits

The manuscript describes fold-wise permutation analysis in the corrected feature space and non-dominated sorting on the complete measured 28-day grid. The reported non-dominated combination is a result on the experimentally observed grid; it is not a continuous optimum.

There are only five independent FA:GGBS composition groups. The manuscript therefore treats the validation results as descriptive and cautions against strong claims about extrapolation to unseen compositions. It also notes that confidence intervals and formal significance testing were not provided for the reported comparisons.

## 8. Reproduction checklist

Before claiming an exact reproduction, a user should:

1. Obtain the complete, source-checked modelling dataset. The workbook currently in data/ is preliminary and partial.
2. Confirm the exact observation rows used for each response and the grouping labels for composition and fibre dosage.
3. Confirm the software environment and package versions used by the archived analysis.
4. Implement the three validation schemes exactly as described, preserving group boundaries for LOMO and LOFO.
5. Fit all preprocessing steps using training data only within each fold.
6. Use the reported RF configuration and GPR kernel/optimizer settings.
7. Generate out-of-fold predictions and calculate R², RMSE, and MAE.
8. Record random seeds, fold assignments, warnings, failed fits, and any deviations from the manuscript.
9. Compare the resulting tables and figures with the manuscript before describing the workflow as reproduced.

## 9. Source and unresolved implementation details

This document is based on the corresponding modelling and validation descriptions in the research manuscript. The following items require confirmation from the archived scripts or complete experimental records before exact reproduction:

- Exact response-specific observation lists and row identifiers.
- Exact WhiteKernel bounds, if custom bounds were used.
- Whether any GPR convergence warnings or failed optimizer restarts were logged.
- Exact package versions and complete environment specification.
- Exact fold assignments and saved out-of-fold predictions.

Do not infer missing observations, replace missing values with zero, or interpolate untested composition–fibre–age combinations when reconstructing the experimental dataset.

## 10. Executable permutation sensitivity and non-dominated sorting

The repository includes `scripts/04_permutation_sensitivity.py` and
`scripts/05_pareto_sorting.py`.

The permutation script follows Section 3.7: RF is fitted on each four-composition
LOMO training partition; each of the three predictors is independently shuffled
30 times; and the decrease in training-fold R² is summarized across the five
LOMO folds as mean ± SD. A separate full-data 50-repeat calculation is retained
as a descriptive check. These are in-sample sensitivity diagnostics, not
out-of-sample importance or causal effects. Independent permutation of fibre
dosage and age can create unmeasured combinations in the incomplete experimental
design.

The Pareto script follows Section 3.8. It maximizes compressive, split-tensile,
and flexural strengths and minimizes RCPT charge, water absorption, acid-attack
weight loss, and acid-attack compressive-strength loss. It uses weak inequalities
on all objectives and at least one strict inequality for dominance; identical
objective vectors do not dominate each other. Sorting is performed on the
measured point values without normalization, tolerance, or uncertainty bands.
The script requires 25 complete, source-verified 28-day rows and therefore
correctly refuses to produce a result from the current partial workbook.

Commands:

```bash
python scripts/04_permutation_sensitivity.py --input data/processed/RESPONSE.csv --target TARGET_COLUMN
python scripts/05_pareto_sorting.py --input data/FA_GGBS_Geopolymer_Concrete_Verified_Dataset_v1.xlsx
```

Run the permutation analysis separately for each response with complete,
source-verified observations. Do not use the partial 28-day extract to stand in
for the full multi-age response dataset. The current repository still lacks the
complete 265-response dataset and verified 326-entry inventory.
