"""Unit tests for the leak-free Track A heavy metal prediction pipeline."""

import unittest
import numpy as np
import pandas as pd

from src.features.build_features import (
    INDUSTRIAL_HUBS,
    enrich_spatial_and_hydro_features,
)
from src.features.metrics import (
    compute_aoa_dissimilarity,
    duan_smearing_factor,
    evaluate_predictions,
    filter_disjoint_forward_time_indices,
    lins_ccc,
    make_spatial_block_labels,
    should_run_multimetal_ri_mc,
    split_conformal_interval_coverage,
)


class TestPredictionModelHelpers(unittest.TestCase):
    def test_utm45n_feature_enrichment(self):
        df = pd.DataFrame({
            "Lat_WGS84": [23.7104, 22.3384],
            "Lon_WGS84": [90.4074, 91.8317],
            "UPLAND_SKM": [1000.0, 5000.0],
            "DIS_AV_CMS": [50.0, 250.0],
            "CATCH_SKM": [12.0, 45.0],
            "DIST_DN_KM": [180.0, 15.0],
            "DIST_UP_KM": [300.0, 500.0],
            "LENGTH_KM": [2.5, 4.1],
            "ORD_STRA": [5, 7],
        })
        out = enrich_spatial_and_hydro_features(df, "Lat_WGS84", "Lon_WGS84")
        # Dhaka core hub distance at Dhaka coords should be < 0.01 km
        self.assertLess(out.loc[0, "dist_dhaka_core_km"], 0.01)
        self.assertLess(out.loc[1, "dist_chattogram_km"], 0.01)
        for hub in INDUSTRIAL_HUBS:
            self.assertTrue((out["min_dist_industrial_km"] <= out[hub] + 1e-9).all())

    def test_duan_smearing_and_metrics(self):
        rng = np.random.default_rng(7)
        y_log = rng.normal(1.2, 0.3, size=80)
        y_native = 10.0 ** y_log
        res = rng.normal(0.0, 0.05, size=80)
        smear = duan_smearing_factor(res)
        self.assertGreaterEqual(smear, 1.0)
        metrics = evaluate_predictions(y_native, y_log - res, eps=1e-4, smear_factor=smear)
        self.assertGreater(metrics["R2_log"], 0.85)
        self.assertGreater(lins_ccc(y_log, y_log - res), 0.90)

    def test_conformal_picp_and_aoa_monotonicity(self):
        rng = np.random.default_rng(11)
        y_true = rng.normal(0.0, 1.0, size=100)
        y_pred = y_true + rng.normal(0.0, 0.25, size=100)
        groups = np.repeat(np.arange(20), 5)
        picp = split_conformal_interval_coverage(y_true, y_pred, groups, alpha=0.10)
        self.assertGreaterEqual(picp["Empirical_PICP"], 0.80)
        self.assertLessEqual(picp["Empirical_PICP"], 1.0)

        X_tr = rng.normal(0.0, 1.0, size=(60, 4))
        X_in = rng.normal(0.0, 0.5, size=(10, 4))
        X_far = rng.normal(10.0, 0.5, size=(10, 4))
        di_in, thresh = compute_aoa_dissimilarity(X_tr, X_in)
        di_far, _ = compute_aoa_dissimilarity(X_tr, X_far)
        self.assertLess(np.mean(di_in), thresh)
        self.assertGreater(np.mean(di_far), thresh)

    def test_aoa_fold_exclusion_and_linear_weighting(self):
        # Verify canonical Meyer & Pebesma (2021): fold exclusion prevents clone zero-DI collapse
        X_tr = np.array([
            [0.0, 0.0],
            [0.0, 0.0],  # duplicate coordinate inside fold 0
            [2.0, 0.0],
            [2.0, 0.0],  # duplicate coordinate inside fold 1
            [4.0, 2.0],
            [4.0, 2.0],  # duplicate coordinate inside fold 2
        ])
        folds = np.array([0, 0, 1, 1, 2, 2])
        w = np.array([1.0, 0.0])  # only feature 0 active -> normalized weight [2.0, 0.0]

        _, thr_with_folds = compute_aoa_dissimilarity(X_tr, np.array([[0.0, 99.0]]), feature_weights=w, cv_folds=folds)
        di_shifted_f1, _ = compute_aoa_dissimilarity(X_tr, np.array([[0.0, 50.0]]), feature_weights=w, cv_folds=folds)
        di_shifted_f0, _ = compute_aoa_dissimilarity(X_tr, np.array([[2.0, 0.0]]), feature_weights=w, cv_folds=folds)
        # Zero importance on feature 1 means shifting feature 1 does not alter DI
        self.assertAlmostEqual(float(di_shifted_f1[0]), 0.0, places=9)
        # With fold exclusion, training threshold must be strictly > 0 despite identical duplicates per fold
        self.assertGreater(thr_with_folds, 0.0)
        self.assertAlmostEqual(float(di_shifted_f0[0]), 0.0, places=9)

        # Verify linear (sqrt(sum(w_j^2 * ...))? No: compute_aoa_dissimilarity scales Xt * w)
        X_pair = np.array([[0.0, 0.0], [1.0, 1.0], [0.0, 1.0], [1.0, 0.0]])
        di_quad, _ = compute_aoa_dissimilarity(X_pair, np.array([[3.0, 0.0]]), feature_weights=np.array([0.8, 0.2]))
        # Normalized weights w = [1.6, 0.4]; emphasizing active axis increases weighted DI
        di_unif, _ = compute_aoa_dissimilarity(X_pair, np.array([[3.0, 0.0]]), feature_weights=np.array([0.5, 0.5]))
        self.assertGreater(float(di_quad[0]), float(di_unif[0]))

    def test_spatial_blocks_disjoint_forward_time_and_strict_ri_gate(self):
        # 1. DBSCAN spatial blocks guarantee minimum cross-block separation > block_radius_km
        coords = np.array([
            [0.0, 0.0],
            [4.0, 3.0],   # 5 km from origin -> same 10 km block
            [30.0, 0.0],  # 25+ km away -> separate block at 10 & 25 km, merges at 50 km
        ])
        b10 = make_spatial_block_labels(coords, block_radius_km=10.0)
        b25 = make_spatial_block_labels(coords, block_radius_km=25.0)
        b50 = make_spatial_block_labels(coords, block_radius_km=50.0)
        self.assertEqual(b10[0], b10[1])
        self.assertNotEqual(b10[0], b10[2])
        self.assertEqual(len(set(b25)), 2)
        self.assertEqual(len(set(b50)), 1)

        # 2. Disjoint forward-time filter drops shared Station_UID, Coord_Group, and Study_ID
        df_ft = pd.DataFrame({
            "Sampling_Year": [2014] * 20 + [2019] * 15,
            "Station_UID": [f"S_{i}" for i in range(20)] + ["S_0", "S_1", "S_2"] + [f"T_{i}" for i in range(12)],
            "Coord_Group": [f"C_{i}" for i in range(20)] + ["C_0", "C_99", "C_98"] + [f"TC_{i}" for i in range(12)],
            "Study_ID": ["P01"] * 10 + ["P02"] * 10 + ["P02", "P03", "P01"] + ["P04"] * 6 + ["P05"] * 6,
        })
        tr_idx, te_idx, diag = filter_disjoint_forward_time_indices(
            df_ft, cutoff_year=2015, min_train=20, min_test=12, min_test_coords=5, min_test_studies=2
        )
        self.assertEqual(len(tr_idx), 20)
        self.assertEqual(diag["n_test_dropped_overlap"], 3)
        self.assertEqual(len(te_idx), 12)
        self.assertTrue(diag["eligible"])
        self.assertEqual(set(df_ft.iloc[tr_idx]["Station_UID"]) & set(df_ft.iloc[te_idx]["Station_UID"]), set())
        self.assertEqual(set(df_ft.iloc[tr_idx]["Coord_Group"]) & set(df_ft.iloc[te_idx]["Coord_Group"]), set())
        self.assertEqual(set(df_ft.iloc[tr_idx]["Study_ID"]) & set(df_ft.iloc[te_idx]["Study_ID"]), set())

        # 3. Multi-metal RI gate must suppress unless ALL component metals achieve LORO R2_log > 0
        allow_partial, diag_partial = should_run_multimetal_ri_mc(
            {"Ni": 0.39, "As": -0.1, "Cd": -0.2, "Cr": -0.4, "Cu": -0.3, "Pb": -0.2},
            ["As", "Cd", "Cr", "Cu", "Ni", "Pb"],
        )
        self.assertFalse(allow_partial)
        self.assertEqual(diag_partial["n_positive"], 1)

        allow_all, diag_all = should_run_multimetal_ri_mc(
            {"Ni": 0.39, "As": 0.15, "Cd": 0.12, "Cr": 0.05, "Cu": 0.10, "Pb": 0.08},
            ["As", "Cd", "Cr", "Cu", "Ni", "Pb"],
        )
        self.assertTrue(allow_all)
        self.assertEqual(diag_all["n_positive"], 6)

    def test_consolidated_paper5_outputs_and_no_corrupted_hasi_artifacts(self):
        import pathlib

        out_dir = pathlib.Path(__file__).resolve().parent.parent / "data" / "results" / "sediment_spatial_ml"

        # Corrupted Hasi / Track-B / Water-Augmented artifacts must remain removed
        obsolete = [
            "hasi_table1_soil.csv",
            "hasi_table2_water.csv",
            "hasi_table3_crops.csv",
            "water_augmented_modeling_table.parquet",
            "cv_benchmark_water_augmented.csv",
            "national_reaches_water_augmented_aoa_mc.parquet",
            "track_b_soil_crop_pairs.parquet",
        ]
        for fname in obsolete:
            self.assertFalse((out_dir / fname).exists(), f"Obsolete artifact {fname} still present")

        cv = pd.read_csv(out_dir / "cv_benchmark_all_models.csv")
        self.assertEqual(set(cv["Matrix"].unique()), {"Sediment", "Water"})
        self.assertIn("CatBoost_Optuna", set(cv["Model"].unique()))
        self.assertNotIn("ForwardTime_2016Plus", set(cv["CV_Regime"].unique()))
        self.assertTrue({"CoordGrouped_5Fold", "SpatialBlock_10km", "SpatialBlock_25km", "SpatialBlock_50km", "LORO", "LOSO"}.issubset(set(cv["CV_Regime"].unique())))

        aoa = pd.read_csv(out_dir / "aoa_coverage_summary.csv")
        self.assertEqual(set(aoa["Matrix"]), {"Sediment", "Water"})
        sed_row = aoa[aoa["Matrix"] == "Sediment"].iloc[0]
        wat_row = aoa[aoa["Matrix"] == "Water"].iloc[0]
        for name, row in [("sediment", sed_row), ("water", wat_row)]:
            reaches = pd.read_parquet(out_dir / f"national_reaches_{name}_aoa_mc.parquet")
            self.assertEqual(len(reaches), 23828)
            self.assertEqual(int(row.Within_AOA_Reaches), int(reaches.In_AOA_All.sum()))
            self.assertAlmostEqual(float(row.Within_AOA_Pct), 100*reaches.In_AOA_All.mean(), places=2)

        self.assertIn("Smearing_Method", cv.columns)
        ok_methods = set(cv.loc[cv["Model"] == "OrdinaryKriging_UTM45N", "Smearing_Method"])
        self.assertEqual(ok_methods, {"Unit_OK"})
        non_ok_methods = set(cv.loc[cv["Model"] != "OrdinaryKriging_UTM45N", "Smearing_Method"])
        self.assertTrue(all(m.startswith("CrossFitted_CoordGroup_") for m in non_ok_methods))

        mc_sum = pd.read_csv(out_dir / "sediment_mc_aoa_summary.csv")
        self.assertEqual(set(mc_sum["Subset"]), {"Suppressed_Incomplete_LORO_Transferability"})
        row_mc = mc_sum.iloc[0]
        self.assertEqual(int(row_mc["N_Reaches"]), int(sed_row.Within_AOA_Reaches))
        self.assertEqual(int(row_mc["MC_Iterations"]), 0)
        self.assertLess(int(row_mc["Positive_LORO_Metals"]), int(row_mc["Required_LORO_Metals"]))

        sed_mc = pd.read_parquet(out_dir / "national_reaches_sediment_aoa_mc.parquet")
        self.assertTrue((sed_mc["Sediment_MC_Risk_Suppressed"] == 1).all())
        self.assertNotIn("Hakanson_RI_MC_Median", sed_mc.columns)

        water_mc = pd.read_parquet(out_dir / "national_reaches_water_aoa_mc.parquet")
        self.assertTrue((water_mc["Water_MC_Risk_Suppressed"] == 1).all())
        self.assertNotIn("HI_Adult_Median", water_mc.columns)

    def test_cross_fitted_duan_smearing_isolates_groups_and_exceeds_insample(self):
        from src.features.metrics import cross_fitted_duan_smearing, duan_smearing_factor
        from sklearn.tree import DecisionTreeRegressor

        rng = np.random.default_rng(7)
        groups = np.repeat(np.arange(10), 4)
        X = rng.normal(size=(40, 5))
        y = rng.normal(scale=0.6, size=40)

        # In-sample residuals of an unpruned tree are zero -> optimistic unit smearing
        dt_full = DecisionTreeRegressor(random_state=7).fit(X, y)
        insample_smear = duan_smearing_factor(y - dt_full.predict(X))
        self.assertAlmostEqual(insample_smear, 1.0, places=6)

        seen_overlaps = []
        def _fit_pred(tr_idx, va_idx):
            seen_overlaps.append(len(set(groups[tr_idx]) & set(groups[va_idx])))
            m = DecisionTreeRegressor(random_state=7).fit(X[tr_idx], y[tr_idx])
            return m.predict(X[va_idx])

        cf_smear, method, res = cross_fitted_duan_smearing(y, groups, _fit_pred)
        self.assertTrue(method.startswith("CrossFitted_CoordGroup_"))
        self.assertEqual(sum(seen_overlaps), 0)
        self.assertEqual(len(res), len(y))
        self.assertGreater(cf_smear, insample_smear)


if __name__ == "__main__":
    unittest.main(verbosity=2)
