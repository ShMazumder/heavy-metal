# Post-results amendment for the source-reviewed edition

The following amendment was written after seeing earlier results. The historical plan below cannot establish prospective registration. Treat all estimates as exploratory.

* Evaluate each target with at least 45 observations, 12 coordinates and five reports. Mark targets with at least 80 observations, 16 coordinates and six reports as having greater support. Publish all fixed estimators. Restrict nested tuning to coordinate grouping.
* Score each named holdout on the observations actually tested. Audit intersections of station, coordinate, report and river. Only forward testing enforces simultaneous station, coordinate and report separation. Suppress temporal results below the stated sample requirements.
* Use log10 of the larger of the concentration and the matrix floor. Invert using fold-specific training residual smearing. Report native and log metrics and retain held predictions. Withdraw coverage claims from pooled conformal residuals.
* Treat nickel as an exploratory case selected after inspecting results. Compare row and river weighting and GPS-only scoring. Do not interpret repeated spatial partitions as independent evidence.
* Assess transfer for the fitted CatBoost family. Failure of any of six component metals to achieve positive held-river log R² blocks composite risk estimation. Applicability masks measure predictor similarity alone.

## Historical protocol

# Paper 5 Pre-Specified Analysis Plan (Before Execution)

**Manuscript:** `manuscripts/sediment_spatial_ml/main.tex` (*Journal of Hazardous Materials*)  
**Code:** [train_and_benchmark.py](../../src/studies/sediment_spatial_ml/train_and_benchmark.py), [build_features.py](../../src/features/build_features.py), [metrics.py](../../src/features/metrics.py)  
**Purpose:** Lock every spatial cross-validation, temporal split, gating, and risk-reporting rule *before* executing and inspecting new results, avoiding forking-paths optimism across the `107` sediment rows (`37` unique coordinates) and `84` primary Core-4 water rows (`23` unique coordinates).

---

## 1. Pre-Specified Validation Regimes

1. **Coordinate-Grouped 5-Fold CV (`CoordGrouped_5Fold`):** Retained strictly as an *in-corridor spatial baseline* grouped by exact rounded coordinates (`Coord_Group`), explicitly acknowledging that neighboring sites within the same industrial river corridor retain spatial autocorrelation.
2. **Spatial-Distance Block CV (`SpatialBlock_10km`, `SpatialBlock_25km`, `SpatialBlock_50km`):**
   - Cluster all unique training coordinates in UTM Zone 45N (`utm_x_km`, `utm_y_km`, `EPSG:32645`) using `DBSCAN(eps=B_km, min_samples=1)` for three pre-specified minimum-separation scales: `B_km in {10.0, 25.0, 50.0}`. Using `DBSCAN` guarantees that any two observations assigned to different spatial blocks are separated by at least `B_km` Euclidean distance in metric UTM coordinates.
   - Partition blocks across `GroupKFold(n_splits=min(5, n_unique_blocks))`. If `n_unique_blocks < 2` at `50 km`, record `Skipped_Too_Few_Blocks` rather than falling back silently.
   - Report the full spread (`median` and `min–max` across `10, 25, 50 km` blocks) rather than cherry-picking one block radius.
3. **Leave-One-River-Out (`LORO`) & Leave-One-Study-Out (`LOSO`):** Unchanged; tests out-of-basin and out-of-publication transferability.
4. **Leakage-Free Forward-Time Split (`ForwardTime_2016Plus`):**
   - Training subset: `Sampling_Year <= 2015`.
   - Candidate test subset (`Sampling_Year >= 2016`): **must exclude** any row sharing a `Station_UID`, `Coord_Group`, or `Study_ID` with the training subset (`zero_overlap == True`).
   - Minimum support gate: require `n_train >= 20`, `n_test >= 12`, `n_test_coords >= 5`, and `n_test_studies >= 2` *after* disjoint filtering. If unmet for a matrix/metal, **omit `ForwardTime_2016Plus` cleanly** (record `Dropped_Insufficient_Disjoint_Support`) instead of evaluating overlapping stations.

---

## 2. Model Set & Regularization Rules

- Keep the `11`-estimator benchmark suite (with nested `GroupKFold` Optuna tuning in `CatBoost_Optuna` over `CoordGrouped_5Fold`), while explicitly reporting winner's-curse sensitivity across `37` unique coordinates alongside simple baselines (`FoldMean`, `RiverMean`, `ElasticNet`, `OrdinaryKriging_UTM45N`).
- Surface Water (`N = 84` Core-4 rows across `23` unique coords) remains strictly a negative-transferability contrast.

---

## 3. Per-Metal Gating, AOA & Hakanson RI Suppression Rule

- **AOA interpretation:** Canonical Meyer–Pebesma (2021) Area of Applicability (linear TreeSHAP weights, all-pairwise training distance normalization, CV-fold exclusion) measures multivariate predictor-space coverage (`DI <= threshold`), **not** predictive accuracy. It must be interpreted jointly with `SpatialBlock` and `LORO` $R^2_{\log}$.
- **Multi-Metal Hakanson RI Monte Carlo Rule (Replacing the 1-Metal Rule):**
  - Computing composite 6-metal Hakanson `RI` (`As, Cd, Cr, Cu, Ni, Pb`) requires out-of-basin skill across the elements driving `RI` (especially `Cd`, which carries $T_r = 30$ over $C_0 = 0.10\text{ mg/kg}$ and dominates $>80\%$ of `RI`).
  - Pre-specified gate: **Suppress national multi-metal 10k-MC `Hakanson RI` extrapolation (`Sediment_MC_Risk_Suppressed = 1`) unless all target `RI` metals achieve `LORO R2_log > 0` (i.e., `Positive_LORO_Metals == len(RI_metals)`).**
  - Under this rule, if `Positive_LORO_Metals < 6`, `train_and_benchmark.py` does **not** emit a composite 6-metal `RI` risk map; instead it summarizes AOA coverage and individual-metal transferability (`Ni` and any metal passing `SpatialBlock` / `LORO > 0`), framing Paper 5 candidly around what `107` literature rows can and cannot support.

---

## 4. Mandatory Automated Regression Tests (`tests/test_prediction_model.py`)

Before trusting pipeline outputs:
1. Assert **zero `Station_UID`, `Coord_Group`, and `Study_ID` overlap** between train and test folds across `SpatialBlock_*`, `LORO`, `LOSO`, and `ForwardTime_2016Plus` (or confirm `ForwardTime` is omitted when disjoint support is insufficient).
2. Assert **strict minimum Euclidean UTM distance separation `>= B_km`** between train and test blocks in `DBSCAN` spatial blocks.
3. Assert **`Sediment_MC_Risk_Suppressed == 1`** whenever fewer than all component `RI` metals pass `LORO R2_log > 0`.
