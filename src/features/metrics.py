#!/usr/bin/env python3
"""
scripts/prediction_model/metrics.py

Publication statistical evaluation, Duan smearing back-transformation,
split-conformal / cluster-interval calibration, Meyer-Pebesma Area of
Applicability (AOA), and correlated Monte Carlo health risk helpers.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
from scipy.stats import spearmanr
from sklearn.cluster import DBSCAN
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error


def lins_ccc(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Lin's Concordance Correlation Coefficient (CCC)."""
    y_t = np.asarray(y_true, dtype=float)
    y_p = np.asarray(y_pred, dtype=float)
    if len(y_t) < 2:
        return float("nan")
    mu_t, mu_p = np.mean(y_t), np.mean(y_p)
    var_t, var_p = np.var(y_t), np.var(y_p)
    if var_t + var_p + (mu_t - mu_p) ** 2 == 0:
        return float("nan")
    cov = np.mean((y_t - mu_t) * (y_p - mu_p))
    return float((2.0 * cov) / (var_t + var_p + (mu_t - mu_p) ** 2))


def duan_smearing_factor(train_log_residuals: np.ndarray, max_cap: float = 10.0) -> float:
    """Compute Duan (1983) smearing factor from training-fold log10 residuals."""
    smear = float(np.mean(10.0 ** np.clip(train_log_residuals, -4.0, 2.0)))
    return float(np.clip(smear, 1.0, max_cap))


def evaluate_predictions(
    y_true_native: np.ndarray,
    y_pred_log: np.ndarray,
    eps: float = 1e-4,
    smear_factor: float | np.ndarray = 1.0,
) -> dict[str, float]:
    """Compute comprehensive dual-scale regression accuracy metrics."""
    y_t = np.asarray(y_true_native, dtype=float)
    y_log_t = np.log10(np.clip(y_t, eps, None))
    y_log_p = np.asarray(y_pred_log, dtype=float)

    # Back-transform to native concentration scale with training-fold Duan smearing
    y_native_p = np.clip((10.0 ** np.clip(y_log_p, -6.0, 6.0)) * smear_factor, 0.0, None)

    if np.std(y_native_p) < 1e-12 or np.std(y_t) < 1e-12:
        rho = 0.0
    else:
        rho, _ = spearmanr(y_t, y_native_p)
    return {
        "R2_log": float(r2_score(y_log_t, y_log_p)),
        "RMSE_log": float(root_mean_squared_error(y_log_t, y_log_p)),
        "MAE_log": float(mean_absolute_error(y_log_t, y_log_p)),
        "CCC_log": lins_ccc(y_log_t, y_log_p),
        "R2_native": float(r2_score(y_t, y_native_p)),
        "RMSE_native": float(root_mean_squared_error(y_t, y_native_p)),
        "MAE_native": float(mean_absolute_error(y_t, y_native_p)),
        "Bias_native": float(np.mean(y_native_p - y_t)),
        "CCC_native": lins_ccc(y_t, y_native_p),
        "Spearman_rho": float(rho) if np.isfinite(rho) else 0.0,
    }


def split_conformal_interval_coverage(
    y_log_true: np.ndarray,
    y_log_oof_pred: np.ndarray,
    groups: np.ndarray,
    alpha: float = 0.10,
) -> dict[str, float]:
    """
    Evaluate group-aware leave-one-group-out conformal prediction interval coverage (PICP)
    on out-of-fold log10 predictions.
    """
    abs_res = np.abs(y_log_true - y_log_oof_pred)
    unique_groups = np.unique(groups)
    covered = np.zeros(len(y_log_true), dtype=bool)
    q_widths = np.zeros(len(y_log_true), dtype=float)

    for g in unique_groups:
        in_g = groups == g
        cal_res = abs_res[~in_g]
        if len(cal_res) == 0:
            q_val = float(np.quantile(abs_res, 1.0 - alpha))
        else:
            n_cal = len(cal_res)
            level = min(1.0, ((1.0 - alpha) * (n_cal + 1.0)) / n_cal)
            q_val = float(np.quantile(cal_res, level, method="higher"))
        q_widths[in_g] = q_val
        covered[in_g] = abs_res[in_g] <= q_val

    return {
        "Target_Coverage": 1.0 - alpha,
        "Empirical_PICP": float(np.mean(covered)),
        "Mean_Log10_HalfWidth": float(np.mean(q_widths)),
        "Mean_Mult_Factor": float(10.0 ** np.mean(q_widths)),
    }


def compute_aoa_dissimilarity(
    X_train: np.ndarray,
    X_query: np.ndarray,
    feature_weights: np.ndarray | None = None,
    cv_folds: np.ndarray | None = None,
) -> tuple[np.ndarray, float]:
    """
    Canonical Meyer & Pebesma (2021) Area of Applicability (AOA) Dissimilarity Index (DI):
      1) Standardize predictors using training mean and sample SD (sigma_j).
      2) Apply linear importance weights w_j directly: X^sw = w_j * X^s (Eq. 1).
      3) Normalize distances by d_bar, the arithmetic mean of ALL pairwise off-diagonal
         training distances (Eq. 2).
      4) Compute training DI using nearest neighbor OUTSIDE the same CV fold (Section 2.5),
         or excluding identical coordinate/feature rows when cv_folds is omitted.
      5) Threshold DI_thresh = min(max(DI_train), Q3 + 1.5 * IQR) (boxplot upper whisker).
    """
    n_train = X_train.shape[0]
    mu = np.mean(X_train, axis=0)
    sd = np.std(X_train, axis=0, ddof=1) if n_train > 1 else np.ones(X_train.shape[1])
    sd = np.where(sd < 1e-8, 1.0, sd)

    Xt = (X_train - mu) / sd
    Xq = (X_query - mu) / sd

    if feature_weights is not None:
        w = np.clip(np.asarray(feature_weights, dtype=float), 0.0, None)
        if np.sum(w) > 0:
            w = w / np.mean(w)
            Xt = Xt * w
            Xq = Xq * w

    d_train = cdist(Xt, Xt, metric="euclidean")
    if n_train > 1:
        tri_u = np.triu_indices(n_train, k=1)
        all_pairwise = d_train[tri_u]
        mean_pairwise = float(np.mean(all_pairwise)) if len(all_pairwise) > 0 else 1.0
    else:
        mean_pairwise = 1.0
    if mean_pairwise < 1e-8:
        mean_pairwise = 1.0

    d_oo_fold = d_train.copy()
    np.fill_diagonal(d_oo_fold, np.inf)
    if cv_folds is not None:
        folds_arr = np.asarray(cv_folds)
        same_fold = folds_arr[:, None] == folds_arr[None, :]
        d_oo_fold = np.where(same_fold, np.inf, d_oo_fold)
    else:
        d_oo_fold = np.where(d_oo_fold < 1e-9, np.inf, d_oo_fold)

    nn_train = np.min(d_oo_fold, axis=1)
    nn_train = nn_train[np.isfinite(nn_train)]
    if len(nn_train) == 0:
        d_fallback = np.where(d_train < 1e-9, np.inf, d_train)
        np.fill_diagonal(d_fallback, np.inf)
        nn_train = np.min(d_fallback, axis=1)
        nn_train = nn_train[np.isfinite(nn_train)]

    di_train = nn_train / mean_pairwise if len(nn_train) > 0 else np.array([0.0])
    q3, q1 = np.percentile(di_train, [75, 25])
    whisker_hi = float(q3 + 1.5 * (q3 - q1))
    di_thresh = float(min(np.max(di_train), whisker_hi))

    dists_q = cdist(Xq, Xt, metric="euclidean")
    di_query = np.min(dists_q, axis=1) / mean_pairwise

    return di_query, di_thresh


def project_nearest_psd(cov_mat: np.ndarray, min_eig: float = 1e-6) -> np.ndarray:
    """Symmetrize and clip negative eigenvalues from pairwise residual covariances."""
    sym = 0.5 * (cov_mat + cov_mat.T)
    eigvals, eigvecs = np.linalg.eigh(sym)
    eigvals = np.clip(eigvals, min_eig, None)
    return (eigvecs * eigvals) @ eigvecs.T


# USEPA Oral Reference Doses (RfD, mg/kg-day) & Cancer Slope Factors (CSF, (mg/kg-day)^-1)
USEPA_ORAL_RFD = {
    "As": 0.0003,
    "Cd": 0.0005,
    "Cr": 0.0030,  # Conservative Cr(VI) screening RfD
    "Cu": 0.0400,
    "Ni": 0.0200,
    "Pb": 0.0035,
}
USEPA_ORAL_CSF = {
    "As": 1.5,
    "Cd": 0.38,
    "Cr": 0.5,
    "Pb": 0.0085,
}


def simulate_correlated_water_risk_mc(
    pred_log_means: dict[str, np.ndarray],
    residual_cov_log: np.ndarray,
    metal_order: list[str],
    n_iter: int = 10000,
    seed: int = 42,
) -> dict[str, np.ndarray]:
    """
    Propagate correlated log10 concentration uncertainty through 10,000 Monte Carlo
    simulations across reaches to compute adult drinking-water Hazard Index (HI) and
    Carcinogenic Risk (CR) probabilities.
    Parameters match standard USEPA adult exposure defaults:
      IR = 2.0 L/day, EF = 365 days/yr, ED = 30 yr, BW = 70 kg, AT_nc = 30*365, AT_c = 70*365.
    """
    rng = np.random.default_rng(seed)
    n_reaches = len(next(iter(pred_log_means.values())))
    n_metals = len(metal_order)

    # Regularize covariance via PSD projection (handles pairwise missingness safely)
    cov_psd = project_nearest_psd(residual_cov_log, min_eig=1e-6)
    draws_eps = rng.multivariate_normal(
        mean=np.zeros(n_metals), cov=cov_psd, size=n_iter
    ).astype(np.float32)  # shape: (n_iter, n_metals)

    intake_factor_nc = np.float32((2.0 * 365.0 * 30.0) / (70.0 * 30.0 * 365.0))
    intake_factor_c = np.float32((2.0 * 365.0 * 30.0) / (70.0 * 70.0 * 365.0))

    hi_median = np.zeros(n_reaches)
    hi_p95 = np.zeros(n_reaches)
    prob_hi_gt1 = np.zeros(n_reaches)
    cr_median = np.zeros(n_reaches)
    prob_cr_gt1e4 = np.zeros(n_reaches)

    mean_mat = np.column_stack([pred_log_means[m] for m in metal_order]).astype(np.float32)
    rfd_vec = np.array([USEPA_ORAL_RFD[m] for m in metal_order], dtype=np.float32)
    csf_vec = np.array([USEPA_ORAL_CSF.get(m, 0.0) for m in metal_order], dtype=np.float32)

    chunk = 256
    for s in range(0, n_reaches, chunk):
        e = min(s + chunk, n_reaches)
        c_mg_l = np.power(np.float32(10.0), np.clip(mean_mat[s:e, None, :] + draws_eps[None, :, :], -6.0, 2.0))
        hi_sim = np.sum((c_mg_l * intake_factor_nc) / rfd_vec[None, None, :], axis=2)
        cr_sim = np.sum((c_mg_l * intake_factor_c) * csf_vec[None, None, :], axis=2)

        hi_median[s:e] = np.median(hi_sim, axis=1)
        hi_p95[s:e] = np.percentile(hi_sim, 95, axis=1)
        prob_hi_gt1[s:e] = np.mean(hi_sim > 1.0, axis=1)
        cr_median[s:e] = np.median(cr_sim, axis=1)
        prob_cr_gt1e4[s:e] = np.mean(cr_sim > 1e-4, axis=1)

    return {
        "HI_Adult_Median": hi_median,
        "HI_Adult_P95": hi_p95,
        "Prob_HI_gt_1": prob_hi_gt1,
        "CR_Adult_Median": cr_median,
        "Prob_CR_gt_1e4": prob_cr_gt1e4,
    }


def make_spatial_block_labels(utm_km: np.ndarray, block_radius_km: float) -> np.ndarray:
    """
    Cluster station UTM Zone 45N coordinates (km) using DBSCAN so observations in
    different spatial blocks are guaranteed to be separated by strictly > block_radius_km.
    """
    coords = np.asarray(utm_km, dtype=float)
    if len(coords) == 0:
        return np.array([], dtype=int)
    return DBSCAN(eps=float(block_radius_km), min_samples=1, metric="euclidean").fit_predict(coords)


def filter_disjoint_forward_time_indices(
    df: pd.DataFrame,
    cutoff_year: int = 2015,
    min_train: int = 20,
    min_test: int = 12,
    min_test_coords: int = 5,
    min_test_studies: int = 2,
) -> tuple[np.ndarray, np.ndarray, dict[str, object]]:
    """
    Build a strictly leak-free Forward-Time split (train <= cutoff_year, test > cutoff_year)
    with zero overlap on Station_UID, Coord_Group, or Study_ID.
    """
    years = pd.to_numeric(df["Sampling_Year"], errors="coerce")
    tr_mask = (years <= cutoff_year) & years.notna()
    te_cand_mask = (years > cutoff_year) & years.notna()

    tr_idx = np.where(tr_mask)[0]
    tr_uids = set(df.iloc[tr_idx]["Station_UID"].dropna().astype(str))
    tr_coords = set(df.iloc[tr_idx]["Coord_Group"].dropna().astype(str))
    tr_studies = set(df.iloc[tr_idx]["Study_ID"].dropna().astype(str))

    te_idx_raw = np.where(te_cand_mask)[0]
    keep_te = []
    for idx in te_idx_raw:
        row = df.iloc[idx]
        if (
            str(row["Station_UID"]) in tr_uids
            or str(row["Coord_Group"]) in tr_coords
            or str(row["Study_ID"]) in tr_studies
        ):
            continue
        keep_te.append(idx)
    te_idx = np.asarray(keep_te, dtype=int)

    te_df = df.iloc[te_idx] if len(te_idx) > 0 else df.iloc[0:0]
    n_test_coords = int(te_df["Coord_Group"].nunique()) if len(te_df) else 0
    n_test_studies = int(te_df["Study_ID"].nunique()) if len(te_df) else 0
    eligible = bool(
        len(tr_idx) >= min_train
        and len(te_idx) >= min_test
        and n_test_coords >= min_test_coords
        and n_test_studies >= min_test_studies
    )
    diag = {
        "n_train": int(len(tr_idx)),
        "n_test_raw": int(len(te_idx_raw)),
        "n_test_disjoint": int(len(te_idx)),
        "n_test_dropped_overlap": int(len(te_idx_raw) - len(te_idx)),
        "n_test_coords": n_test_coords,
        "n_test_studies": n_test_studies,
        "eligible": eligible,
    }
    return tr_idx, te_idx, diag


def should_run_multimetal_ri_mc(
    loro_r2_by_metal: dict[str, float],
    required_metals: list[str],
) -> tuple[bool, dict[str, object]]:
    """
    Pre-specified per-metal LORO gate: composite multi-metal Hakanson RI propagation
    requires positive out-of-basin skill (LORO R2_log > 0) for EVERY component metal.
    """
    pos_metals = [m for m in required_metals if float(loro_r2_by_metal.get(m, -999.0)) > 0.0]
    max_r2 = max((float(loro_r2_by_metal.get(m, -999.0)) for m in required_metals), default=-999.0)
    allow = len(required_metals) > 0 and len(pos_metals) == len(required_metals)
    return allow, {
        "positive_loro_metals": pos_metals,
        "n_positive": len(pos_metals),
        "n_required": len(required_metals),
        "max_loro_r2": max_r2,
    }


def cross_fitted_duan_smearing(
    y_log_train: np.ndarray,
    groups_train: np.ndarray,
    fit_predict_fn,
    max_splits: int = 5,
    max_cap: float = 10.0,
) -> tuple[float, str, np.ndarray]:
    """
    Estimate Duan (1983) smearing strictly from group-aware inner out-of-fold
    predictions within the outer training set (never reusing in-sample residuals).

    ``fit_predict_fn(tr_idx, va_idx)`` must fit solely on ``tr_idx`` and return
    predictions on ``va_idx``.
    """
    from sklearn.model_selection import GroupKFold

    y_arr = np.asarray(y_log_train, dtype=float)
    grp_arr = np.asarray(groups_train)
    unique_groups = np.unique(grp_arr)
    n_splits = min(max_splits, len(unique_groups))
    if n_splits < 2:
        return 1.0, "Fallback_Unit_SingleGroup", np.zeros(0, dtype=float)

    gkf = GroupKFold(n_splits=n_splits)
    oof_preds = np.full(len(y_arr), np.nan, dtype=float)
    for tr_in, va_in in gkf.split(y_arr, y_arr, groups=grp_arr):
        oof_preds[va_in] = np.asarray(fit_predict_fn(tr_in, va_in), dtype=float)

    if not np.all(np.isfinite(oof_preds)):
        raise ValueError("Non-finite inner out-of-fold predictions during smearing calibration")
    residuals = y_arr - oof_preds
    smear = duan_smearing_factor(residuals, max_cap=max_cap)
    return smear, f"CrossFitted_CoordGroup_{n_splits}Fold", residuals
