#!/usr/bin/env python3
"""
src/studies/sediment_spatial_ml/train_and_benchmark.py

Spatial-transferability validation benchmark across coordinate-grouped,
DBSCAN spatial-block (10/25/50 km), leave-one-river-out (LORO),
leave-one-study-out (LOSO), and disjoint forward-time splits, paired with
group-aware cross-fitted Duan smearing calibration, TreeSHAP attribution,
Meyer-Pebesma Area of Applicability (AOA) predictor-similarity masking across
Bangladesh-masked HydroRIVERS reaches, and a per-metal LORO gate suppressing
composite multi-metal Hakanson RI mapping when transfer fails.
"""

from __future__ import annotations

import argparse
import os
import sys
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import shap
from catboost import CatBoostRegressor
import lightgbm as lgb
import xgboost as xgb
from pykrige.ok import OrdinaryKriging
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import ElasticNetCV
from sklearn.model_selection import GroupKFold, LeaveOneGroupOut
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR

# Ensure imports work regardless of CWD
THIS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(THIS_DIR, "..", "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from src.common.benchmarks import HAKANSON_TR, SEDIMENT_UCC_BASELINES, WATER_BENCHMARKS
from src.features.build_features import (
    INFERENCE_FEATURES,
    OUT_DIR,
    SEASONAL_INFERENCE_FEATURES,
    build_all_tables,
)
from src.features.metrics import (
    compute_aoa_dissimilarity,
    cross_fitted_duan_smearing,
    duan_smearing_factor,
    evaluate_predictions,
    filter_disjoint_forward_time_indices,
    make_spatial_block_labels,
    project_nearest_psd,
    should_run_multimetal_ri_mc,
)

FIG_DIR_P5 = os.path.join(ROOT_DIR, "manuscripts", "sediment_spatial_ml")

warnings.filterwarnings("ignore", category=UserWarning)
SEED = 42


def _make_models(seed: int = SEED) -> dict[str, object]:
    """Build baseline and gradient-boosted regression models (fit strictly inside CV folds)."""
    return {
        "ElasticNet": Pipeline([
            ("scaler", StandardScaler()),
            ("reg", ElasticNetCV(cv=3, random_state=seed, max_iter=5000)),
        ]),
        "SVR_RBF": Pipeline([
            ("scaler", StandardScaler()),
            ("reg", SVR(kernel="rbf", C=1.0, epsilon=0.1)),
        ]),
        "RandomForest": RandomForestRegressor(
            n_estimators=150, max_depth=6, min_samples_leaf=3, random_state=seed, n_jobs=1
        ),
        "XGBoost": xgb.XGBRegressor(
            n_estimators=120, max_depth=4, learning_rate=0.05, reg_lambda=5.0,
            subsample=0.8, colsample_bytree=0.8, random_state=seed, n_jobs=1, verbosity=0,
        ),
        "LightGBM": lgb.LGBMRegressor(
            n_estimators=120, max_depth=4, learning_rate=0.05, min_child_samples=5,
            reg_lambda=5.0, subsample=0.8, colsample_bytree=0.8, random_state=seed, n_jobs=1, verbose=-1,
        ),
        "CatBoost": CatBoostRegressor(thread_count=1, allow_writing_files=False,
            iterations=150, depth=4, learning_rate=0.05, l2_leaf_reg=5.0,
            random_seed=seed, verbose=0,
        ),
    }


def _fit_predict_kriging_utm45n(
    utm_train_km: np.ndarray,
    y_train: np.ndarray,
    utm_val_km: np.ndarray,
    rng_seed: int = SEED,
) -> np.ndarray:
    """
    Fit Ordinary Kriging in metric UTM Zone 45N coordinates strictly on training fold points.
    Aggregates exact duplicate training coordinates prior to variogram fitting to ensure
    a non-singular Kriging system.
    """
    df_k = pd.DataFrame({
        "x": np.round(utm_train_km[:, 0], 4),
        "y": np.round(utm_train_km[:, 1], 4),
        "val": y_train,
    }).groupby(["x", "y"], as_index=False)["val"].mean()

    if len(df_k) < 6 or np.std(df_k["val"].values) < 1e-8:
        return np.full(len(utm_val_km), float(np.mean(y_train)))

    try:
        ok = OrdinaryKriging(
            df_k["x"].values,
            df_k["y"].values,
            df_k["val"].values,
            variogram_model="spherical",
            verbose=False,
            enable_plotting=False,
            nlags=min(10, max(4, len(df_k) // 3)),
        )
        z_pred, _ = ok.execute("points", utm_val_km[:, 0], utm_val_km[:, 1])
        preds = np.asarray(z_pred, dtype=float)
        if not np.all(np.isfinite(preds)):
            preds = np.where(np.isfinite(preds), preds, float(np.mean(y_train)))
        return preds
    except Exception:
        return np.full(len(utm_val_km), float(np.mean(y_train)))


def _tune_catboost_inner(
    X_train: np.ndarray,
    y_log_train: np.ndarray,
    groups_train: np.ndarray,
    n_trials: int = 12,
    seed: int = SEED,
) -> dict[str, float | int]:
    """Optional nested Optuna hyperparameter search inside the outer training fold."""
    import optuna

    optuna.logging.set_verbosity(optuna.logging.WARNING)
    n_unique = len(np.unique(groups_train))
    n_splits = min(3, n_unique)
    if n_splits < 2:
        return {"iterations": 150, "depth": 4, "learning_rate": 0.05, "l2_leaf_reg": 5.0}

    gkf = GroupKFold(n_splits=n_splits)

    def objective(trial: optuna.Trial) -> float:
        params = {
            "iterations": trial.suggest_int("iterations", 80, 220),
            "depth": trial.suggest_int("depth", 3, 5),
            "learning_rate": trial.suggest_float("learning_rate", 0.02, 0.12, log=True),
            "l2_leaf_reg": trial.suggest_float("l2_leaf_reg", 1.0, 15.0, log=True),
            "random_seed": seed,
            "verbose": 0,
        }
        oof = np.zeros(len(y_log_train))
        for tr, va in gkf.split(X_train, y_log_train, groups=groups_train):
            m = CatBoostRegressor(thread_count=1, allow_writing_files=False, **params)
            m.fit(X_train[tr], y_log_train[tr])
            oof[va] = m.predict(X_train[va])
        return float(np.sqrt(np.mean((y_log_train - oof) ** 2)))

    sampler = optuna.samplers.TPESampler(seed=seed)
    study = optuna.create_study(direction="minimize", sampler=sampler)
    study.optimize(objective, n_trials=n_trials)
    best = study.best_params
    best["random_seed"] = seed
    best["verbose"] = 0
    return best


def run_cv_regime(
    sub: pd.DataFrame,
    target_col: str,
    features: list[str],
    splits: list[tuple[np.ndarray, np.ndarray]],
    regime_name: str,
    metal_label: str,
    matrix_label: str,
    eps: float = 1e-4,
    tune_nested: bool = False,
) -> tuple[list[dict], np.ndarray, np.ndarray]:
    """
    Evaluate all model families + baselines on exact identical CV splits.
    Returns (metric_rows, catboost_oof_log_preds, y_log_true).
    """
    X = sub[features].values.astype(float)
    y_native = sub[target_col].values.astype(float)
    y_log = np.log10(np.clip(y_native, eps, None))
    utm_km = sub[["utm_x_km", "utm_y_km"]].values.astype(float)
    rivers = sub["River"].values
    groups = sub["Coord_Group"].values

    model_names = [
        "FoldMean",
        "RiverMean",
        "ElasticNet",
        "SVR_RBF",
        "RandomForest",
        "XGBoost",
        "LightGBM",
        "CatBoost",
    ]
    if tune_nested:
        model_names.append("CatBoost_Optuna")
    model_names.extend(["OrdinaryKriging_UTM45N", "RegressionKriging_CAT"])
    oof_preds = {m: np.full(len(sub), np.nan, dtype=float) for m in model_names}
    smear_per_model = {m: [] for m in model_names}
    smear_methods = {m: "" for m in model_names}
    eval_mask = np.zeros(len(sub), dtype=bool)

    fold_id = np.full(len(sub), -1)
    fold_smear = {m: np.ones(len(sub)) for m in model_names}
    for fold, (tr_idx, va_idx) in enumerate(splits):
        if np.any(eval_mask[va_idx]) or np.intersect1d(tr_idx, va_idx).size:
            raise ValueError("Repeated or overlapping validation rows")
        fold_id[va_idx] = fold
        manifest = sub.iloc[np.r_[tr_idx, va_idx]][["Obs_ID","Station_UID","Study_ID","Coord_Group","River","Sampling_Year","utm_x_km","utm_y_km"]].copy()
        manifest["Role"] = ["train"] * len(tr_idx) + ["test"] * len(va_idx)
        manifests.append(manifest.assign(Matrix=matrix_label, Metal=metal_label, Regime=regime_name, Fold=fold))
        eval_mask[va_idx] = True
        X_tr, X_va = X[tr_idx], X[va_idx]
        y_tr_log = y_log[tr_idx]
        grp_tr = groups[tr_idx]
        riv_tr = rivers[tr_idx]
        utm_tr, utm_va = utm_km[tr_idx], utm_km[va_idx]

        # 1. FoldMean (cross-fitted inner Coord_Group smearing)
        mu_tr = float(np.mean(y_tr_log))
        oof_preds["FoldMean"][va_idx] = mu_tr
        s_fm, m_fm, _ = cross_fitted_duan_smearing(
            y_tr_log, grp_tr, lambda ti, vi: np.full(len(vi), float(np.mean(y_tr_log[ti])))
        )
        smear_per_model["FoldMean"].append(s_fm)
        smear_methods["FoldMean"] = m_fm

        # 2. RiverMean (falls back to global training mean on held-out rivers; cross-fitted smearing)
        riv_means = (
            pd.DataFrame({"r": riv_tr, "y": y_tr_log})
            .groupby("r")["y"]
            .mean()
            .to_dict()
        )
        oof_preds["RiverMean"][va_idx] = [riv_means.get(r, mu_tr) for r in rivers[va_idx]]

        def _fit_pred_rivmean(ti: np.ndarray, vi: np.ndarray) -> np.ndarray:
            mu_in = float(np.mean(y_tr_log[ti]))
            rm_in = pd.DataFrame({"r": riv_tr[ti], "y": y_tr_log[ti]}).groupby("r")["y"].mean().to_dict()
            return np.array([rm_in.get(r, mu_in) for r in riv_tr[vi]], dtype=float)

        s_rm, m_rm, _ = cross_fitted_duan_smearing(y_tr_log, grp_tr, _fit_pred_rivmean)
        smear_per_model["RiverMean"].append(s_rm)
        smear_methods["RiverMean"] = m_rm

        # 3. ML architectures (cross-fitted inner Coord_Group smearing; never in-sample)
        models = _make_models(SEED)
        tuned_params = None
        if tune_nested:
            tuned_params = _tune_catboost_inner(X_tr, y_tr_log, grp_tr, n_trials=10, seed=SEED)
            models["CatBoost_Optuna"] = CatBoostRegressor(thread_count=1, allow_writing_files=False, **tuned_params)

        def _make_clone(name: str):
            if name == "CatBoost_Optuna" and tuned_params is not None:
                return CatBoostRegressor(thread_count=1, allow_writing_files=False, **tuned_params)
            return _make_models(SEED)[name]

        cat_tr_preds = None
        cb_inner_cache: dict[tuple[bytes, bytes], tuple[np.ndarray, np.ndarray]] = {}
        for m_name, model in models.items():
            model.fit(X_tr, y_tr_log)
            va_hat = model.predict(X_va)
            oof_preds[m_name][va_idx] = va_hat
            if m_name == "CatBoost":
                cat_tr_preds = model.predict(X_tr)

            def _fit_pred_ml(ti: np.ndarray, vi: np.ndarray, _name: str = m_name) -> np.ndarray:
                m_in = _make_clone(_name)
                m_in.fit(X_tr[ti], y_tr_log[ti])
                preds_vi = m_in.predict(X_tr[vi])
                if _name == "CatBoost":
                    cb_inner_cache[(ti.tobytes(), vi.tobytes())] = (y_tr_log[ti] - m_in.predict(X_tr[ti]), preds_vi)
                return preds_vi

            s_ml, m_ml, _ = cross_fitted_duan_smearing(y_tr_log, grp_tr, _fit_pred_ml)
            smear_per_model[m_name].append(s_ml)
            smear_methods[m_name] = m_ml

        # 4. Ordinary Kriging in metric UTM 45N (unit smearing)
        ok_va = _fit_predict_kriging_utm45n(utm_tr, y_tr_log, utm_va)
        oof_preds["OrdinaryKriging_UTM45N"][va_idx] = ok_va
        smear_per_model["OrdinaryKriging_UTM45N"].append(1.0)
        smear_methods["OrdinaryKriging_UTM45N"] = "Unit_OK"

        # 5. Hybrid Regression Kriging (CatBoost trend + UTM 45N residual Kriging; cross-fitted smearing)
        res_tr = y_tr_log - cat_tr_preds
        res_ok_va = _fit_predict_kriging_utm45n(utm_tr, res_tr, utm_va)
        oof_preds["RegressionKriging_CAT"][va_idx] = oof_preds["CatBoost"][va_idx] + res_ok_va

        def _fit_pred_rk(ti: np.ndarray, vi: np.ndarray) -> np.ndarray:
            key = (ti.tobytes(), vi.tobytes())
            if key in cb_inner_cache:
                res_in, cb_vi = cb_inner_cache[key]
            else:
                cb_in = _make_models(SEED)["CatBoost"]
                cb_in.fit(X_tr[ti], y_tr_log[ti])
                res_in = y_tr_log[ti] - cb_in.predict(X_tr[ti])
                cb_vi = cb_in.predict(X_tr[vi])
            return cb_vi + _fit_predict_kriging_utm45n(utm_tr[ti], res_in, utm_tr[vi])

        s_rk, m_rk, _ = cross_fitted_duan_smearing(y_tr_log, grp_tr, _fit_pred_rk)
        smear_per_model["RegressionKriging_CAT"].append(s_rk)
        smear_methods["RegressionKriging_CAT"] = m_rk

        for name in model_names:
            fold_smear[name][va_idx] = smear_per_model[name][-1]

    rows = []
    evaluated = sub.iloc[np.flatnonzero(eval_mask)]
    y_eval_native = y_native[eval_mask]

    for m_name in model_names:
        preds_log = oof_preds[m_name][eval_mask]
        avg_smear = float(np.mean(smear_per_model[m_name])) if smear_per_model[m_name] else 1.0
        metrics_d = evaluate_predictions(y_eval_native, preds_log, eps=eps, smear_factor=fold_smear[m_name][eval_mask])
        predictions.append(evaluated[["Obs_ID","River","Coord_Group","Is_Tier1_GPS"]].assign(
            Matrix=matrix_label, Metal=metal_label, Regime=regime_name, Fold=fold_id[eval_mask],
            Model=m_name, Observed=y_eval_native, Predicted_log=preds_log,
            Predicted_native=10**np.clip(preds_log,-6,6)*fold_smear[m_name][eval_mask],
            Smear=fold_smear[m_name][eval_mask],
            Smearing_Method=smear_methods[m_name]))
        rows.append({
            "Matrix": matrix_label,
            "Metal": metal_label,
            "CV_Regime": regime_name,
            "Model": m_name,
            "N_Eval": int(np.sum(eval_mask)),
            "Unique_Coords": int(evaluated["Coord_Group"].nunique()),
            "Rivers": int(evaluated["River"].nunique()),
            "Studies": int(evaluated["Study_ID"].nunique()),
            "Duan_Smearing": round(avg_smear, 4),
            "Smearing_Method": smear_methods[m_name],
            **{k: round(v, 4) for k, v in metrics_d.items()},
        })

    return rows, oof_preds["CatBoost"][eval_mask], y_log[eval_mask]


def evaluate_matrix(
    df: pd.DataFrame,
    reaches_df: pd.DataFrame,
    matrix_label: str,
    targets: dict[str, str],
    eps: float,
    tune_nested: bool = False,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Run all CV regimes, train full models, score Bangladesh-masked reaches + AOA + risk."""
    bench_rows = []
    shap_rows = []
    reach_out = reaches_df[
        ["HYRIV_ID", "NEXT_DOWN", "MAIN_RIV", "ORD_STRA", "DIS_AV_CMS", "UPLAND_SKM", "Reach_Lat", "Reach_Lon"]
    ].copy()

    features = SEASONAL_INFERENCE_FEATURES if matrix_label == "Water" else INFERENCE_FEATURES
    # For reach-level national baseline prediction (dry/annual conservative baseline for water)
    reaches_X_df = reaches_df.copy()
    if matrix_label == "Water":
        reaches_X_df["season_winter_dry"] = 1.0
        reaches_X_df["season_premonsoon_summer"] = 0.0
        reaches_X_df["season_monsoon_wet"] = 0.0

    X_reaches = reaches_X_df[features].values.astype(float)

    pred_log_means = {}
    coord_oof_residuals = {}
    primary_metals = []

    for el, col in targets.items():
        sub = df.dropna(subset=[col] + features).copy().reset_index(drop=True)
        n_obs = len(sub)
        n_coords = sub["Coord_Group"].nunique()
        n_rivers = sub["River"].nunique()
        n_studies = sub["Study_ID"].nunique()
        if n_obs < 45 or n_coords < 12 or n_studies < 5:
            print(f"  [SKIP] {matrix_label} {el}: N={n_obs}, coords={n_coords}, studies={n_studies}")
            continue

        support_tier = "Primary" if (n_obs >= 80 and n_coords >= 16 and n_studies >= 6) else "Exploratory"
        print(f"  [MODEL] {matrix_label} {el} ({support_tier}): N={n_obs}, coords={n_coords}, rivers={n_rivers}, studies={n_studies}")

        # 1. Coordinate-Grouped 5-fold CV
        gkf = GroupKFold(n_splits=min(5, n_coords))
        coord_splits = list(gkf.split(sub, sub[col], groups=sub["Coord_Group"]))
        r_coord, oof_cb_coord, y_log_coord = run_cv_regime(
            sub, col, features, coord_splits, "CoordGrouped_5Fold", el, matrix_label, eps=eps, tune_nested=tune_nested
        )
        for row in r_coord:
            row["Support_Tier"] = support_tier
        bench_rows.extend(r_coord)

        # Store station-level CatBoost OOF residuals for correlated covariance
        sub_res = sub[["Station_UID"]].copy()
        sub_res[el] = y_log_coord - oof_cb_coord
        coord_oof_residuals[el] = sub_res.groupby("Station_UID")[el].mean()

        # 1b. Pre-Specified Spatial-Distance Block CV (10, 25, 50 km DBSCAN min-separation blocks)
        utm_sub_km = sub[["utm_x_km", "utm_y_km"]].values.astype(float)
        for radius_km in (10.0, 25.0, 50.0):
            blk_labels = make_spatial_block_labels(utm_sub_km, block_radius_km=radius_km)
            n_blocks = int(len(np.unique(blk_labels)))
            if n_blocks < 2:
                print(f"    [SKIP SpatialBlock_{int(radius_km)}km] {matrix_label} {el}: only {n_blocks} block")
                continue
            blk_gkf = GroupKFold(n_splits=min(5, n_blocks))
            blk_splits = list(blk_gkf.split(sub, sub[col], groups=blk_labels))
            r_blk, _, _ = run_cv_regime(
                sub, col, features, blk_splits, f"SpatialBlock_{int(radius_km)}km", el, matrix_label, eps=eps, tune_nested=False
            )
            for row in r_blk:
                row["Support_Tier"] = support_tier
            bench_rows.extend(r_blk)

        # 2. Leave-One-River-Out (LORO)
        logo = LeaveOneGroupOut()
        loro_splits = list(logo.split(sub, sub[col], groups=sub["River"]))
        r_loro, _, _ = run_cv_regime(
            sub, col, features, loro_splits, "LORO", el, matrix_label, eps=eps, tune_nested=False
        )
        for row in r_loro:
            row["Support_Tier"] = support_tier
        bench_rows.extend(r_loro)

        # 3. Leave-One-Study-Out (LOSO)
        loso_splits = list(logo.split(sub, sub[col], groups=sub["Study_ID"]))
        r_loso, _, _ = run_cv_regime(
            sub, col, features, loso_splits, "LOSO", el, matrix_label, eps=eps, tune_nested=False
        )
        for row in r_loso:
            row["Support_Tier"] = support_tier
        bench_rows.extend(r_loso)

        # 4. Strict Disjoint Forward-Time Split (Train <=2015, Test >=2016 with zero Station_UID/Coord/Study overlap)
        yr_tr, yr_te, ft_diag = filter_disjoint_forward_time_indices(
            sub, cutoff_year=2015, min_train=20, min_test=12, min_test_coords=5, min_test_studies=2
        )
        if ft_diag["eligible"]:
            r_time, _, _ = run_cv_regime(
                sub, col, features, [(yr_tr, yr_te)], "ForwardTime_Disjoint", el, matrix_label, eps=eps, tune_nested=False
            )
            for row in r_time:
                row["Support_Tier"] = support_tier
            bench_rows.extend(r_time)
        else:
            print(
                f"    [DROP ForwardTime_2016Plus] {matrix_label} {el}: "
                f"disjoint test={ft_diag['n_test_disjoint']} (dropped {ft_diag['n_test_dropped_overlap']} overlapping rows), "
                f"coords={ft_diag['n_test_coords']}, studies={ft_diag['n_test_studies']}"
            )

        # Full-data Champion CatBoost + TreeSHAP + National Reach Prediction + AOA
        X_all = sub[features].values.astype(float)
        y_all_log = np.log10(np.clip(sub[col].values.astype(float), eps, None))
        cb_full = CatBoostRegressor(thread_count=1, allow_writing_files=False,
            iterations=150, depth=4, learning_rate=0.05, l2_leaf_reg=5.0, random_seed=SEED, verbose=0
        )
        cb_full.fit(X_all, y_all_log)

        def _fit_pred_full_cb(ti: np.ndarray, vi: np.ndarray) -> np.ndarray:
            cb_in = CatBoostRegressor(thread_count=1, allow_writing_files=False,
                iterations=150, depth=4, learning_rate=0.05, l2_leaf_reg=5.0, random_seed=SEED, verbose=0
            )
            cb_in.fit(X_all[ti], y_all_log[ti])
            return cb_in.predict(X_all[vi])

        full_smear, full_smear_method, _ = cross_fitted_duan_smearing(
            y_all_log, sub["Coord_Group"].values, _fit_pred_full_cb
        )
        reach_out[f"full_smear_{el}"] = round(float(full_smear), 4)
        reach_out[f"full_smear_method_{el}"] = full_smear_method

        explainer = shap.TreeExplainer(cb_full)
        shap_vals = explainer.shap_values(X_all)
        mean_abs_shap = np.mean(np.abs(shap_vals), axis=0)
        for f_name, sv in zip(features, mean_abs_shap):
            shap_rows.append({
                "Matrix": matrix_label,
                "Metal": el,
                "Feature": f_name,
                "Mean_Abs_SHAP_Log10": round(float(sv), 5),
            })

        pred_reach_log = cb_full.predict(X_reaches)
        pred_reach_native = np.clip((10.0 ** np.clip(pred_reach_log, -6.0, 6.0)) * full_smear, 0.0, None)
        reach_out[f"pred_{el}_log10"] = np.round(pred_reach_log, 4)
        reach_out[f"pred_{el}_native"] = np.round(pred_reach_native, 4)

        # Canonical Meyer-Pebesma (2021) Area of Applicability with CV-fold exclusion
        coord_fold_ids = np.zeros(len(sub), dtype=int)
        for fold_idx, (_, va_idx) in enumerate(coord_splits):
            coord_fold_ids[va_idx] = fold_idx
        di_vals, di_thresh = compute_aoa_dissimilarity(
            X_all, X_reaches, feature_weights=mean_abs_shap, cv_folds=coord_fold_ids
        )
        reach_out[f"DI_{el}"] = np.round(di_vals, 3)
        reach_out[f"In_AOA_{el}"] = (di_vals <= di_thresh).astype(int)

        if el in ("As", "Cd", "Cr", "Cu", "Ni", "Pb"):
            pred_log_means[el] = pred_reach_log
            primary_metals.append(el)

        # Correlated multi-metal risk propagation across Bangladesh-masked reaches
    if primary_metals:
        res_df = pd.DataFrame({m: coord_oof_residuals[m] for m in primary_metals}).dropna(how="all")
        cov_mat = res_df.cov().fillna(0.0).values
        # Fallback diagonal variance if single-metal overlap missing
        for i, m in enumerate(primary_metals):
            if not np.isfinite(cov_mat[i, i]) or cov_mat[i, i] <= 0:
                cov_mat[i, i] = float(np.var(coord_oof_residuals[m].dropna()))

        aoa_cols = [f"In_AOA_{m}" for m in primary_metals if f"In_AOA_{m}" in reach_out.columns]
        if aoa_cols:
            reach_out["In_AOA_All"] = reach_out[aoa_cols].min(axis=1)

        if matrix_label == "Water":
            # Retain Primary Water strictly as a negative-transferability & AOA contrast;
            # skip probabilistic water risk forecasting where OOF R2 <= 0
            reach_out["Water_MC_Risk_Suppressed"] = 1
        elif matrix_label == "Sediment":
            # Guard 10k-MC Hakanson RI extrapolation: require positive LORO skill on ALL RI component metals
            bench_sed_df = pd.DataFrame(bench_rows)
            loro_sub = bench_sed_df[
                (bench_sed_df["CV_Regime"] == "LORO") & (bench_sed_df["Metal"].isin(primary_metals))
            ]
            loro_sub = loro_sub[loro_sub["Model"] == "CatBoost"]
            loro_by_metal = loro_sub.groupby("Metal")["R2_log"].max().to_dict() if not loro_sub.empty else {}
            allow_ri, ri_diag = should_run_multimetal_ri_mc(loro_by_metal, ["As","Cd","Cr","Cu","Ni","Pb"])
            loro_best_r2 = float(ri_diag["max_loro_r2"])
            n_loro_pos_metals = int(ri_diag["n_positive"])

            in_aoa = reach_out[reach_out["In_AOA_All"] == 1] if "In_AOA_All" in reach_out.columns else reach_out.iloc[0:0]
            if not allow_ri:
                print(
                    f"  [GUARD] Suppressing national 10k-MC Hakanson RI extrapolation: "
                    f"{n_loro_pos_metals}/{len(primary_metals)} metals achieved positive LORO R2 "
                    f"({ri_diag['positive_loro_metals']}, max LORO R2={loro_best_r2:.3f})."
                )
                reach_out["Sediment_MC_Risk_Suppressed"] = 1
                mc_summary = pd.DataFrame([{
                    "Subset": "Suppressed_Incomplete_LORO_Transferability",
                    "N_Reaches": int(len(in_aoa)),
                    "Share_Pct": round(float(len(in_aoa) / len(reach_out) * 100.0), 2),
                    "MC_Iterations": 0,
                    "Max_LORO_R2": round(loro_best_r2, 4),
                    "Positive_LORO_Metals": n_loro_pos_metals,
                    "Required_LORO_Metals": len(primary_metals),
                    "RI_Mean_of_Reach_Medians": np.nan,
                    "RI_Median_of_Reach_Medians": np.nan,
                    "RI_P95_Mean": np.nan,
                    "Mean_Prob_RI_ge_600": np.nan,
                }])
                mc_summary.to_csv(os.path.join(OUT_DIR, "sediment_mc_aoa_summary.csv"), index=False)
            else:
                # Correlated 10,000-iteration Hakanson RI Monte Carlo simulation strictly within validated AOA
                reach_out["Sediment_MC_Risk_Suppressed"] = 0
                rng = np.random.default_rng(SEED)
                n_iter = 10000
                cov_psd = project_nearest_psd(cov_mat, min_eig=1e-6)
                draws = rng.multivariate_normal(np.zeros(len(primary_metals)), cov_psd, size=n_iter).astype(np.float32)
                tr_vec = np.array([HAKANSON_TR[m] for m in primary_metals], dtype=np.float32)
                ucc_vec = np.array([SEDIMENT_UCC_BASELINES[m] for m in primary_metals], dtype=np.float32)
                mean_mat = np.column_stack([pred_log_means[m] for m in primary_metals]).astype(np.float32)

                ri_med = np.zeros(len(reach_out))
                ri_p95 = np.zeros(len(reach_out))
                prob_very_high = np.zeros(len(reach_out))
                chunk = 512
                for s in range(0, len(reach_out), chunk):
                    e = min(s + chunk, len(reach_out))
                    c_sim = np.power(np.float32(10.0), np.clip(mean_mat[s:e, None, :] + draws[None, :, :], -4.0, 5.0))
                    ri_sim = np.sum((c_sim / ucc_vec[None, None, :]) * tr_vec[None, None, :], axis=2)
                    ri_med[s:e] = np.median(ri_sim, axis=1)
                    ri_p95[s:e] = np.percentile(ri_sim, 95, axis=1)
                    prob_very_high[s:e] = np.mean(ri_sim >= 600.0, axis=1)

                reach_out["Hakanson_RI_MC_Median"] = np.round(ri_med, 2)
                reach_out["Hakanson_RI_MC_P95"] = np.round(ri_p95, 2)
                reach_out["Prob_Very_High_Risk_RI600"] = np.round(prob_very_high, 4)

                in_aoa = reach_out[reach_out["In_AOA_All"] == 1] if "In_AOA_All" in reach_out.columns else reach_out.iloc[0:0]
                mc_summary = pd.DataFrame([{
                    "Subset": "Within_AOA_Sediment",
                    "N_Reaches": int(len(in_aoa)),
                    "Share_Pct": round(float(len(in_aoa) / len(reach_out) * 100.0), 2),
                    "MC_Iterations": n_iter,
                    "Max_LORO_R2": round(loro_best_r2, 4),
                    "Positive_LORO_Metals": n_loro_pos_metals,
                    "RI_Mean_of_Reach_Medians": round(float(in_aoa["Hakanson_RI_MC_Median"].mean()), 2) if len(in_aoa) else np.nan,
                    "RI_Median_of_Reach_Medians": round(float(in_aoa["Hakanson_RI_MC_Median"].median()), 2) if len(in_aoa) else np.nan,
                    "RI_P95_Mean": round(float(in_aoa["Hakanson_RI_MC_P95"].mean()), 2) if len(in_aoa) else np.nan,
                    "Mean_Prob_RI_ge_600": round(float(in_aoa["Prob_Very_High_Risk_RI600"].mean()), 4) if len(in_aoa) else np.nan,
                }, {
                    "Subset": "Unmasked_All_Reaches_Reference",
                    "N_Reaches": int(len(reach_out)),
                    "Share_Pct": 100.0,
                    "MC_Iterations": n_iter,
                    "Max_LORO_R2": round(loro_best_r2, 4),
                    "Positive_LORO_Metals": n_loro_pos_metals,
                    "RI_Mean_of_Reach_Medians": round(float(reach_out["Hakanson_RI_MC_Median"].mean()), 2),
                    "RI_Median_of_Reach_Medians": round(float(reach_out["Hakanson_RI_MC_Median"].median()), 2),
                    "RI_P95_Mean": round(float(reach_out["Hakanson_RI_MC_P95"].mean()), 2),
                    "Mean_Prob_RI_ge_600": round(float(reach_out["Prob_Very_High_Risk_RI600"].mean()), 4),
                }])
                mc_summary.to_csv(os.path.join(OUT_DIR, "sediment_mc_aoa_summary.csv"), index=False)

    return pd.DataFrame(bench_rows), pd.DataFrame(shap_rows), reach_out


def generate_summary_figures(bench_df: pd.DataFrame, shap_df: pd.DataFrame, reach_sed: pd.DataFrame | None) -> None:
    """Create 300 DPI publication diagnostic figures."""
    # Fig 1: Interpolative CoordGrouped vs Out-of-Basin LORO & LOSO Transferability
    sub = bench_df[
        (bench_df["Model"].isin(["CatBoost", "RandomForest", "ElasticNet", "OrdinaryKriging_UTM45N", "RegressionKriging_CAT"]))
        & (bench_df["CV_Regime"].isin(["CoordGrouped_5Fold", "SpatialBlock_25km", "LORO", "LOSO"]))
    ].copy()

    if not sub.empty:
        fig, axes = plt.subplots(1, 2, figsize=(14, 5.5), dpi=300)
        for ax, mat in zip(axes, ["Sediment", "Water"]):
            dm = sub[(sub["Matrix"] == mat) & (sub["Model"] == "CatBoost")]
            if dm.empty:
                ax.axis("off")
                continue
            piv = dm.pivot(index="Metal", columns="CV_Regime", values="R2_log").reindex(
                columns=["CoordGrouped_5Fold", "SpatialBlock_25km", "LOSO", "LORO"]
            )
            piv_plot = piv.clip(lower=-1.5)
            piv_plot.plot(kind="bar", ax=ax, color=["#2E7D32", "#1565C0", "#FB8C00", "#C62828"], edgecolor="black", width=0.75)
            ax.axhline(0.0, color="black", linewidth=1.0, linestyle="--")
            ax.set_title(f"{mat}: CatBoost Generalization Hierarchy ($R^2_{{\\log10}}$)", fontweight="bold")
            ax.set_ylabel("Out-of-Fold $R^2$ (log10 scale; clipped at -1.5)")
            ax.set_ylim(-1.6, 0.85)
            ax.grid(axis="y", linestyle=":", alpha=0.5)
            ax.legend(title="Validation Regime", fontsize=8.5)
        plt.tight_layout()
        os.makedirs(FIG_DIR_P5, exist_ok=True)
        fig.savefig(os.path.join(OUT_DIR, "fig_cv_transferability.png"), dpi=300, bbox_inches="tight")
        fig.savefig(os.path.join(FIG_DIR_P5, "fig_cv_transferability.png"), dpi=300, bbox_inches="tight")
        plt.close(fig)

    # Fig 2: Dual-Panel Mean TreeSHAP Drivers (Sediment vs Surface Water Contrast)
    if not shap_df.empty:
        sed_shap = shap_df[shap_df["Matrix"] == "Sediment"]
        wat_shap = shap_df[shap_df["Matrix"] == "Water"]
        if not sed_shap.empty:
            fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.2), dpi=300)
            for ax, sub_s, title, col in [
                (axes[0], sed_shap, "Bed Sediment Top 10 Drivers (Mean |TreeSHAP|)", "#1565C0"),
                (axes[1], wat_shap, "Surface Water Contrast Top 10 Drivers (Mean |TreeSHAP|)", "#00838F"),
            ]:
                if sub_s.empty:
                    ax.axis("off")
                    continue
                top_f = sub_s.groupby("Feature")["Mean_Abs_SHAP_Log10"].mean().sort_values(ascending=True).tail(10)
                top_f.plot(kind="barh", ax=ax, color=col, edgecolor="black")
                ax.set_title(title, fontweight="bold")
                ax.set_xlabel("Mean |SHAP| impact on log10(concentration)")
                ax.grid(axis="x", linestyle=":", alpha=0.5)
            plt.tight_layout()
            fig.savefig(os.path.join(OUT_DIR, "fig_shap_drivers.png"), dpi=300, bbox_inches="tight")
            fig.savefig(os.path.join(FIG_DIR_P5, "fig_shap_drivers.png"), dpi=300, bbox_inches="tight")
            plt.close(fig)

    # Fig 3: Canonical Meyer-Pebesma AOA Applicability Coverage Map across Bangladesh-masked Reaches
    if reach_sed is not None and "In_AOA_All" in reach_sed.columns:
        import json as _json
        import geopandas as _gpd
        from shapely.geometry import shape as _shape

        bd_path = os.path.join(ROOT_DIR, "data", "raw", "bangladesh_boundary.geojson")
        bd_gdf = None
        if os.path.exists(bd_path):
            bd_geom = _shape(_json.loads(open(bd_path, encoding="utf-8").read())["geometry"])
            bd_gdf = _gpd.GeoDataFrame(geometry=[bd_geom], crs="EPSG:4326")

        mc_path = os.path.join(OUT_DIR, "sediment_mc_aoa_summary.csv")
        n_pos, n_req = 0, 6
        if os.path.exists(mc_path):
            mc_r = pd.read_csv(mc_path).iloc[0]
            n_pos = int(mc_r["Positive_LORO_Metals"])
            n_req = int(mc_r["Required_LORO_Metals"])

        fig, ax = plt.subplots(figsize=(7.5, 8.5), dpi=300)
        if bd_gdf is not None:
            bd_gdf.boundary.plot(ax=ax, color="#37474F", linewidth=0.9, zorder=3)
        out_aoa = reach_sed[reach_sed["In_AOA_All"] == 0]
        in_aoa = reach_sed[reach_sed["In_AOA_All"] == 1]
        pct_in = 100.0 * len(in_aoa) / len(reach_sed)
        ax.scatter(out_aoa["Reach_Lon"], out_aoa["Reach_Lat"], c="#CFD8DC", s=1.4, label=f"Outside AOA ({len(out_aoa):,} reaches, {100.0 - pct_in:.1f}%)")
        if "Prob_Very_High_Risk_RI600" in reach_sed.columns and reach_sed.get("Sediment_MC_Risk_Suppressed", pd.Series([0])).iloc[0] == 0:
            sc = ax.scatter(in_aoa["Reach_Lon"], in_aoa["Reach_Lat"], c=in_aoa["Prob_Very_High_Risk_RI600"], cmap="YlOrRd", vmin=0, vmax=1, s=2.2, label=f"Within AOA ({len(in_aoa):,} reaches)")
            plt.colorbar(sc, ax=ax, label="P(Hakanson RI >= 600) via 10k-MC")
            ax.set_title(f"Bangladesh Bed-Sediment Risk Screening with AOA\n({len(reach_sed):,} HydroRIVERS reaches inside Bangladesh)", fontweight="bold")
        else:
            ax.scatter(in_aoa["Reach_Lon"], in_aoa["Reach_Lat"], c="#1565C0", s=2.2, label=f"Within AOA ({len(in_aoa):,} reaches, {pct_in:.1f}%)")
            ax.set_title(
                f"Bangladesh HydroRIVERS Area of Applicability (Meyer-Pebesma 2021)\n"
                f"Composite RI Suppressed ({n_pos}/{n_req} CatBoost Targets > 0 LORO R²; Similarity Only)",
                fontweight="bold", fontsize=10.5
            )
        ax.set_xlabel("Longitude (°E)")
        ax.set_ylabel("Latitude (°N)")
        ax.set_aspect("equal")
        ax.legend(loc="lower left", fontsize=8.5, markerscale=4)
        plt.tight_layout()
        fig.savefig(os.path.join(OUT_DIR, "fig_aoa_coverage.png"), dpi=300, bbox_inches="tight")
        fig.savefig(os.path.join(FIG_DIR_P5, "fig_aoa_coverage.png"), dpi=300, bbox_inches="tight")
        plt.close(fig)


manifests = []
predictions = []

def main() -> None:
    manifests.clear()
    predictions.clear()
    parser = argparse.ArgumentParser(description="Train & benchmark Track A heavy metal prediction models.")
    parser.add_argument("--matrix", choices=["sediment", "water", "both"], default="both")
    parser.add_argument("--tune", action="store_true", help="Enable nested Optuna hyperparameter search")
    args = parser.parse_args()

    print("=" * 78)
    print("BANGLADESH RIVER METAL SPATIAL-TRANSFER VALIDATION & AOA PIPELINE")
    print("=" * 78)

    sed_df, wat_df, reaches_df = build_all_tables()
    all_bench, all_shap = [], []
    reach_sed = None
    reach_wat = None

    if args.matrix in ("sediment", "both"):
        print("\n--- Benchmarking Bed Sediment Models (mg/kg dw) ---")
        sed_targets = {
            "Pb": "Pb_mg_kg_dw",
            "Cr": "Cr_mg_kg_dw",
            "Cd": "Cd_mg_kg_dw",
            "Cu": "Cu_mg_kg_dw",
            "Ni": "Ni_mg_kg_dw",
            "As": "As_mg_kg_dw",
        }
        b_sed, s_sed, reach_sed = evaluate_matrix(
            sed_df, reaches_df, "Sediment", sed_targets, eps=1e-3, tune_nested=args.tune
        )
        all_bench.append(b_sed)
        all_shap.append(s_sed)
        reach_sed.to_parquet(os.path.join(OUT_DIR, "national_reaches_sediment_aoa_mc.parquet"), index=False)

    if args.matrix in ("water", "both"):
        print("\n--- Benchmarking Surface Water Models (mg/L) ---")
        wat_targets = {
            "Pb": "Pb_mg_L",
            "Cr": "Cr_mg_L",
            "Cd": "Cd_mg_L",
            "As": "As_mg_L",
            "Cu": "Cu_mg_L",
            "Ni": "Ni_mg_L",
        }
        b_wat, s_wat, reach_wat = evaluate_matrix(
            wat_df, reaches_df, "Water", wat_targets, eps=1e-4, tune_nested=args.tune
        )
        all_bench.append(b_wat)
        all_shap.append(s_wat)
        reach_wat.to_parquet(os.path.join(OUT_DIR, "national_reaches_water_aoa_mc.parquet"), index=False)

    bench_df = pd.concat(all_bench, ignore_index=True)
    shap_df = pd.concat(all_shap, ignore_index=True)
    pd.concat(manifests).to_csv(os.path.join(OUT_DIR, "fold_manifest.csv"), index=False)
    pd.concat(predictions).to_csv(os.path.join(OUT_DIR, "held_predictions.csv"), index=False)
    bench_df.to_csv(os.path.join(OUT_DIR, "cv_benchmark_all_models.csv"), index=False)
    shap_df.to_csv(os.path.join(OUT_DIR, "treeshap_feature_importance.csv"), index=False)

    # Generate AOA summary table
    aoa_rows = []
    for label, rdf in [("Sediment", reach_sed), ("Water", reach_wat)]:
        if rdf is not None and "In_AOA_All" in rdf.columns:
            in_pct = float(rdf["In_AOA_All"].mean() * 100.0)
            aoa_rows.append({
                "Matrix": label,
                "Total_Reaches": len(rdf),
                "Within_AOA_Reaches": int(rdf["In_AOA_All"].sum()),
                "Within_AOA_Pct": round(in_pct, 2),
                "Outside_AOA_Masked_Pct": round(100.0 - in_pct, 2),
            })
    if aoa_rows:
        pd.DataFrame(aoa_rows).to_csv(os.path.join(OUT_DIR, "aoa_coverage_summary.csv"), index=False)

    generate_summary_figures(bench_df, shap_df, reach_sed)
    print("\nSaved all outputs under data/results/sediment_spatial_ml/")
    print("PIPELINE COMPLETE.")


if __name__ == "__main__":
    main()
