#!/usr/bin/env python3
"""
scripts/prediction_model/train_track_b_and_augmented.py

Executes:
  1. Nested Optuna hyperparameter tuning (--tune equivalent) on Primary Track A
     Sediment & Water models + Literature-Augmented Water benchmarking
     (P01-P28 + non-overlapping Hasi et al. 2025 Table 2 river corridors).
  2. Track B Soil-to-Crop Bioaccumulation & WHO Exceedance Modeling
     from Hasi et al. (2025) Tables 1 & 3 (grouped by Study Ref_Key & Division),
     including nested Optuna CatBoost tuning, classification AUROC/Brier,
     TreeSHAP attribution, and 10,000-MC probabilistic dietary THQ/HI risk.
"""

from __future__ import annotations

import os
import sqlite3
import sys
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import shap
from catboost import CatBoostClassifier, CatBoostRegressor
import lightgbm as lgb
import xgboost as xgb
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import ElasticNetCV, LogisticRegression
from sklearn.metrics import brier_score_loss, f1_score, roc_auc_score
from sklearn.model_selection import GroupKFold, LeaveOneGroupOut
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(THIS_DIR, "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from scripts.prediction_model.build_features import (
    INFERENCE_FEATURES,
    OUT_DIR,
    SEASONAL_INFERENCE_FEATURES,
    WGS84_TO_UTM45N,
    enrich_spatial_and_hydro_features,
)
from scripts.prediction_model.extract_literature_augmentations import RIVER_GAZETTEER_COORDS
from scripts.prediction_model.metrics import (
    compute_aoa_dissimilarity,
    duan_smearing_factor,
    evaluate_predictions,
    split_conformal_interval_coverage,
)
from scripts.prediction_model.train_and_benchmark import (
    _make_models,
    _tune_catboost_inner,
    evaluate_matrix,
    run_cv_regime,
)

warnings.filterwarnings("ignore")
SEED = 42

# WHO / FAO safe thresholds in edible crops (mg/kg dw) cited in Hasi et al. (2025)
WHO_CROP_LIMITS = {
    "As": 0.10,
    "Cd": 0.20,
    "Pb": 0.30,
    "Ni": 10.0,
    "Cr": 1.30,
    "Mn": 500.0,
    "Zn": 99.4,
    "Cu": 40.0,
}

# USEPA Oral RfD (mg/kg-day) for dietary THQ simulation
USEPA_ORAL_RFD = {
    "As": 0.0003,
    "Cd": 0.0005,
    "Pb": 0.0035,
    "Ni": 0.0200,
    "Cr": 0.0030,
    "Mn": 0.1400,
    "Zn": 0.3000,
    "Cu": 0.0400,
}


def build_augmented_water_dataset(
    wat_primary: pd.DataFrame, reaches_df: pd.DataFrame
) -> pd.DataFrame:
    """
    Merge normalized P01-P28 primary water sites with non-overlapping river-level
    water records from Hasi et al. (2025) Table 2, snapping each river record to its
    nearest HydroRIVERS reach in metric UTM Zone 45N.
    """
    hasi_w = pd.read_csv(os.path.join(OUT_DIR, "hasi_table2_water.csv"))
    aug_rows = hasi_w[
        (~hasi_w["Overlaps_P01_P28"])
        & hasi_w["Is_River_or_Surface"]
        & hasi_w["River_Canonical"].isin(RIVER_GAZETTEER_COORDS.keys())
    ].copy()

    # Deduplicate by (Ref_Key, River_Canonical)
    aug_rows = aug_rows.drop_duplicates(subset=["Ref_Key", "River_Canonical"]).reset_index(drop=True)

    # Precompute UTM 45N reach coordinates for fast nearest snapping
    rx_m = reaches_df["utm_x_m"].values
    ry_m = reaches_df["utm_y_m"].values

    new_records = []
    for idx, r in aug_rows.iterrows():
        riv = r["River_Canonical"]
        lat, lon = RIVER_GAZETTEER_COORDS[riv]
        sx_m, sy_m = WGS84_TO_UTM45N.transform(lon, lat)
        dists = np.hypot(rx_m - sx_m, ry_m - sy_m)
        best_i = int(np.argmin(dists))
        best_reach = reaches_df.iloc[best_i]

        rec = {
            "Obs_ID": f"HASI_W_{idx+1:03d}",
            "Station_UID": f"HASI_{r['Ref_Key']}_{riv.replace(' ', '_')}",
            "Study_ID": f"HASI_{r['Ref_Key']}",
            "River": riv,
            "Division": r["Division"],
            "Sampling_Year": np.nan,
            "Season": "Unclassified",
            "Season_Clean": "Unclassified",
            "Stn_Lat": lat,
            "Stn_Lon": lon,
            "Coord_Precision": "GAZETTEER_RIVER_CENTROID",
            "Coord_Group": f"{round(lat, 5)}_{round(lon, 5)}",
            "HYRIV_ID": int(best_reach["HYRIV_ID"]),
            "NEXT_DOWN": int(best_reach["NEXT_DOWN"]),
            "MAIN_RIV": int(best_reach["MAIN_RIV"]),
            "LENGTH_KM": float(best_reach["LENGTH_KM"]),
            "DIST_DN_KM": float(best_reach["DIST_DN_KM"]),
            "DIST_UP_KM": float(best_reach["DIST_UP_KM"]),
            "CATCH_SKM": float(best_reach["CATCH_SKM"]),
            "UPLAND_SKM": float(best_reach["UPLAND_SKM"]),
            "DIS_AV_CMS": float(best_reach["DIS_AV_CMS"]),
            "ORD_STRA": float(best_reach["ORD_STRA"]),
            "season_winter_dry": 0.0,
            "season_premonsoon_summer": 0.0,
            "season_monsoon_wet": 0.0,
            "Data_Origin": "Hasi2025_River_Study",
        }
        for el in ["As", "Cd", "Pb", "Ni", "Cr", "Mn", "Zn", "Cu"]:
            rec[f"{el}_mg_L"] = r[el]
        new_records.append(rec)

    df_aug_only = enrich_spatial_and_hydro_features(pd.DataFrame(new_records), "Stn_Lat", "Stn_Lon")
    df_prim = wat_primary.copy()
    df_prim["Data_Origin"] = "Primary_Site_DB"
    common_cols = sorted(set(df_prim.columns).intersection(df_aug_only.columns))
    combined = pd.concat([df_prim[common_cols], df_aug_only[common_cols]], ignore_index=True)
    combined.to_parquet(os.path.join(OUT_DIR, "water_augmented_modeling_table.parquet"), index=False)
    print(f"Built water_augmented_modeling_table.parquet: {len(combined)} rows "
          f"(+{len(df_aug_only)} non-overlapping Hasi river studies; {combined['Coord_Group'].nunique()} coords, "
          f"{combined['River'].nunique()} rivers, {combined['Study_ID'].nunique()} studies)")
    return combined


def run_track_b_crop_bioaccumulation() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Train & benchmark Soil-to-Crop Bioaccumulation regression and WHO limit exceedance
    classifiers from Hasi et al. (2025) paired Tables 1 & 3 under LOSO & LODO.
    """
    df = pd.read_parquet(os.path.join(OUT_DIR, "track_b_soil_crop_pairs.parquet"))
    # Enrich division coordinates in metric UTM 45N + industrial distance
    div_utm = enrich_spatial_and_hydro_features(
        df.assign(UPLAND_SKM=100.0, DIS_AV_CMS=10.0, CATCH_SKM=10.0, DIST_DN_KM=100.0, DIST_UP_KM=100.0, LENGTH_KM=1.0, ORD_STRA=4),
        "Div_Lat", "Div_Lon"
    )
    df["utm_x_km"] = div_utm["utm_x_km"]
    df["utm_y_km"] = div_utm["utm_y_km"]
    df["dist_dhaka_core_km"] = div_utm["dist_dhaka_core_km"]
    df["min_dist_industrial_km"] = div_utm["min_dist_industrial_km"]
    df["soil_match_exact"] = (df["Soil_Match_Tier"] == "Exact_Study_Soil").astype(float)

    crop_dummies = pd.get_dummies(df["Crop_Group"], prefix="crop", dtype=float)
    df = pd.concat([df, crop_dummies], axis=1)
    crop_cols = list(crop_dummies.columns)

    reg_rows = []
    cls_rows = []
    shap_rows = []
    risk_rows = []

    for el, who_lim in WHO_CROP_LIMITS.items():
        c_col = f"Crop_{el}_mg_kg"
        s_col = f"Soil_{el}_mg_kg"
        sub = df.dropna(subset=[c_col, s_col]).copy().reset_index(drop=True)
        if len(sub) < 35 or sub["Ref_Key"].nunique() < 5:
            print(f"  [Track B SKIP] {el}: N={len(sub)}, studies={sub['Ref_Key'].nunique()}")
            continue

        sub[f"log10_Soil_{el}"] = np.log10(np.clip(sub[s_col].values.astype(float), 1e-3, None))
        sub["Exceed_WHO"] = (sub[c_col].values.astype(float) > who_lim).astype(int)

        feat_cols = [
            f"log10_Soil_{el}",
            "soil_match_exact",
            "utm_x_km",
            "utm_y_km",
            "dist_dhaka_core_km",
            "min_dist_industrial_km",
        ] + crop_cols

        X = sub[feat_cols].values.astype(float)
        y_nat = sub[c_col].values.astype(float)
        y_log = np.log10(np.clip(y_nat, 1e-4, None))
        y_bin = sub["Exceed_WHO"].values.astype(int)

        print(f"  [Track B MODEL] Crop {el}: N={len(sub)}, studies={sub['Ref_Key'].nunique()}, "
              f"divisions={sub['Division'].nunique()}, WHO_exceed={y_bin.mean()*100:.1f}%")

        logo = LeaveOneGroupOut()
        for regime, grp_col in [("LOSO_Study", "Ref_Key"), ("LODO_Division", "Division")]:
            groups = sub[grp_col].values
            splits = list(logo.split(X, y_log, groups=groups))
            models = _make_models(SEED)
            oof = {m: np.zeros(len(sub)) for m in ["FoldMean"] + list(models.keys())}
            smears = {m: [] for m in oof}

            for tr_idx, va_idx in splits:
                mu = float(np.mean(y_log[tr_idx]))
                oof["FoldMean"][va_idx] = mu
                smears["FoldMean"].append(duan_smearing_factor(y_log[tr_idx] - mu))

                models_fold = _make_models(SEED)
                # Nested Optuna tuning inside training fold for CatBoost
                if regime == "LOSO_Study":
                    best_cb = _tune_catboost_inner(X[tr_idx], y_log[tr_idx], groups[tr_idx], n_trials=8, seed=SEED)
                    models_fold["CatBoost"] = CatBoostRegressor(**best_cb)

                for m_name, mdl in models_fold.items():
                    mdl.fit(X[tr_idx], y_log[tr_idx])
                    oof[m_name][va_idx] = mdl.predict(X[va_idx])
                    smears[m_name].append(duan_smearing_factor(y_log[tr_idx] - mdl.predict(X[tr_idx])))

            for m_name, pred_l in oof.items():
                avg_sm = float(np.mean(smears[m_name]))
                m_dict = evaluate_predictions(y_nat, pred_l, eps=1e-4, smear_factor=avg_sm)
                picp_d = split_conformal_interval_coverage(y_log, pred_l, groups, alpha=0.10)
                reg_rows.append({
                    "Track": "Track_B_Soil_to_Crop",
                    "Metal": el,
                    "CV_Regime": regime,
                    "Model": m_name,
                    "N": len(sub),
                    "Studies": int(sub["Ref_Key"].nunique()),
                    "Divisions": int(sub["Division"].nunique()),
                    **{k: round(v, 4) for k, v in m_dict.items()},
                    "Conformal_PICP_90": round(picp_d["Empirical_PICP"], 4),
                })

            # Binary WHO Exceedance Classification (if both classes represented)
            if len(np.unique(y_bin)) == 2:
                for cls_name in ["Logistic_L2", "CatBoost_Cls"]:
                    prob_oof = np.zeros(len(sub))
                    for tr_idx, va_idx in splits:
                        if len(np.unique(y_bin[tr_idx])) < 2:
                            prob_oof[va_idx] = float(np.mean(y_bin[tr_idx]))
                            continue
                        if cls_name == "Logistic_L2":
                            clf = Pipeline([("sc", StandardScaler()), ("lr", LogisticRegression(max_iter=1000, random_state=SEED))])
                        else:
                            clf = CatBoostClassifier(iterations=120, depth=4, learning_rate=0.05, random_seed=SEED, verbose=0)
                        clf.fit(X[tr_idx], y_bin[tr_idx])
                        prob_oof[va_idx] = clf.predict_proba(X[va_idx])[:, 1]
                    auroc = roc_auc_score(y_bin, prob_oof)
                    brier = brier_score_loss(y_bin, prob_oof)
                    f1 = f1_score(y_bin, (prob_oof >= 0.5).astype(int), zero_division=0)
                    cls_rows.append({
                        "Metal": el,
                        "WHO_Limit_mg_kg": who_lim,
                        "CV_Regime": regime,
                        "Classifier": cls_name,
                        "Pos_Rate_Pct": round(float(y_bin.mean() * 100), 1),
                        "AUROC": round(float(auroc), 4),
                        "F1_at_0.5": round(float(f1), 4),
                        "Brier_Score": round(float(brier), 4),
                    })

        # Full CatBoost TreeSHAP + 10,000-MC Dietary THQ by Crop Group
        cb_full = CatBoostRegressor(iterations=150, depth=4, learning_rate=0.05, l2_leaf_reg=5.0, random_seed=SEED, verbose=0)
        cb_full.fit(X, y_log)
        res_sd = float(np.std(y_log - oof["CatBoost"])) if len(oof["CatBoost"]) > 0 else 0.3
        exp = shap.TreeExplainer(cb_full)
        sv = np.mean(np.abs(exp.shap_values(X)), axis=0)
        for fn, v in zip(feat_cols, sv):
            shap_rows.append({"Metal": el, "Feature": fn, "Mean_Abs_SHAP_Log10": round(float(v), 5)})

        # Dietary THQ simulation (10,000 draws per Crop_Group):
        # Cereal/Rice IR = 0.400 kg/day dw equivalent; Vegetables/Root/Fruit/Pulse IR = 0.150 kg/day fresh->dw adj 0.03 kg/day dw
        rng = np.random.default_rng(SEED)
        rfd = USEPA_ORAL_RFD[el]
        for cg, grp_sub in sub.groupby("Crop_Group"):
            ir_kg_day = 0.35 if cg == "Cereal" else 0.05
            bw_kg = 60.0  # Standard South Asian adult body weight (60 kg)
            pred_mu_log = float(np.median(cb_full.predict(grp_sub[feat_cols].values.astype(float))))
            sim_c = 10.0 ** rng.normal(pred_mu_log, res_sd, size=10000)
            sim_thq = (sim_c * ir_kg_day) / (rfd * bw_kg)
            risk_rows.append({
                "Metal": el,
                "Crop_Group": cg,
                "N_Obs": len(grp_sub),
                "Pred_Median_mg_kg": round(float(np.median(sim_c)), 3),
                "THQ_Adult_Median": round(float(np.median(sim_thq)), 4),
                "THQ_Adult_P95": round(float(np.percentile(sim_thq, 95)), 4),
                "Prob_THQ_gt_1": round(float(np.mean(sim_thq > 1.0)), 4),
            })

    df_reg = pd.DataFrame(reg_rows)
    df_cls = pd.DataFrame(cls_rows)
    df_shap = pd.DataFrame(shap_rows)
    df_risk = pd.DataFrame(risk_rows)

    df_reg.to_csv(os.path.join(OUT_DIR, "track_b_regression_benchmark.csv"), index=False)
    df_cls.to_csv(os.path.join(OUT_DIR, "track_b_classification_exceedance.csv"), index=False)
    df_shap.to_csv(os.path.join(OUT_DIR, "track_b_treeshap_importance.csv"), index=False)
    df_risk.to_csv(os.path.join(OUT_DIR, "track_b_dietary_thq_mc10k.csv"), index=False)
    return df_reg, df_cls, df_risk


def main() -> None:
    print("=" * 78)
    print("RUNNING NESTED OPTUNA (--tune) + AUGMENTED WATER + TRACK B SOIL-TO-CROP")
    print("=" * 78)

    sed_df = pd.read_parquet(os.path.join(OUT_DIR, "sediment_modeling_table.parquet"))
    wat_df = pd.read_parquet(os.path.join(OUT_DIR, "water_modeling_table.parquet"))
    reaches_df = pd.read_parquet(os.path.join(OUT_DIR, "national_reaches_features.parquet"))

    # 1. Nested Optuna (--tune) on Primary Sediment & Water
    print("\n--- 1. Nested Optuna (--tune) on Primary Track A Sediment & Water ---")
    b_sed_t, _, _ = evaluate_matrix(
        sed_df, reaches_df, "Sediment",
        {"Pb": "Pb_mg_kg_dw", "Cr": "Cr_mg_kg_dw", "Cd": "Cd_mg_kg_dw", "Cu": "Cu_mg_kg_dw", "Ni": "Ni_mg_kg_dw", "As": "As_mg_kg_dw"},
        eps=1e-3, tune_nested=True
    )
    b_wat_t, _, _ = evaluate_matrix(
        wat_df, reaches_df, "Water",
        {"Pb": "Pb_mg_L", "Cr": "Cr_mg_L", "Cd": "Cd_mg_L", "As": "As_mg_L"},
        eps=1e-4, tune_nested=True
    )
    df_tuned = pd.concat([b_sed_t, b_wat_t], ignore_index=True)
    df_tuned.to_csv(os.path.join(OUT_DIR, "cv_benchmark_nested_optuna.csv"), index=False)

    # 2. Augmented Non-Overlapping Water Pipeline + AOA
    print("\n--- 2. Literature-Augmented Water Benchmark (P01-P28 + Hasi Table 2 Rivers) ---")
    wat_aug = build_augmented_water_dataset(wat_df, reaches_df)
    b_wat_aug, s_wat_aug, reach_wat_aug = evaluate_matrix(
        wat_aug, reaches_df, "Water",
        {"Pb": "Pb_mg_L", "Cr": "Cr_mg_L", "Cd": "Cd_mg_L", "As": "As_mg_L", "Cu": "Cu_mg_L", "Ni": "Ni_mg_L"},
        eps=1e-4, tune_nested=True
    )
    b_wat_aug.to_csv(os.path.join(OUT_DIR, "cv_benchmark_water_augmented.csv"), index=False)
    reach_wat_aug.to_parquet(os.path.join(OUT_DIR, "national_reaches_water_augmented_aoa_mc.parquet"), index=False)

    # 3. Track B Soil-to-Crop Bioaccumulation
    print("\n--- 3. Track B Soil-to-Crop Bioaccumulation & Dietary THQ Pipeline ---")
    df_reg_b, df_cls_b, df_risk_b = run_track_b_crop_bioaccumulation()

    # Diagnostic Figure for Track B
    if not df_reg_b.empty:
        sub_loso = df_reg_b[(df_reg_b["CV_Regime"] == "LOSO_Study") & (df_reg_b["Model"].isin(["ElasticNet", "RandomForest", "XGBoost", "CatBoost"]))]
        if not sub_loso.empty:
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5), dpi=300)
            piv = sub_loso.pivot(index="Metal", columns="Model", values="R2_log").clip(lower=-1.0)
            piv.plot(kind="bar", ax=ax1, edgecolor="black")
            ax1.axhline(0.0, color="black", linestyle="--")
            ax1.set_title("Track B Soil-to-Crop Uptake: LOSO Generalization ($R^2_{\\log10}$)", fontweight="bold")
            ax1.set_ylabel("$R^2_{\\log10}$ (Leave-One-Study-Out)")
            ax1.grid(axis="y", linestyle=":", alpha=0.5)

            if not df_cls_b.empty:
                cls_loso = df_cls_b[df_cls_b["CV_Regime"] == "LOSO_Study"].pivot(index="Metal", columns="Classifier", values="AUROC")
                cls_loso.plot(kind="bar", ax=ax2, color=["#5C6BC0", "#26A69A"], edgecolor="black")
                ax2.axhline(0.5, color="red", linestyle="--", label="Random Chance (0.50)")
                ax2.set_title("Track B WHO Edible Plant Limit Exceedance (LOSO AUROC)", fontweight="bold")
                ax2.set_ylabel("Out-of-Study AUROC")
                ax2.set_ylim(0.3, 1.0)
                ax2.grid(axis="y", linestyle=":", alpha=0.5)
                ax2.legend()
            plt.tight_layout()
            fig.savefig(os.path.join(OUT_DIR, "fig_track_b_bioaccumulation.png"), dpi=300, bbox_inches="tight")
            plt.close(fig)

    print("\nALL NESTED OPTUNA, AUGMENTED WATER, AND TRACK B PIPELINES COMPLETED!")


if __name__ == "__main__":
    main()
