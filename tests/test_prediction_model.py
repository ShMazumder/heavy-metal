"""Unit tests for the leak-free Track A heavy metal prediction pipeline."""

import unittest
import numpy as np
import pandas as pd

from scripts.prediction_model.build_features import (
    INDUSTRIAL_HUBS,
    enrich_spatial_and_hydro_features,
)
from scripts.prediction_model.metrics import (
    compute_aoa_dissimilarity,
    duan_smearing_factor,
    evaluate_predictions,
    lins_ccc,
    simulate_correlated_water_risk_mc,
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

    def test_correlated_water_mc_risk_bounds(self):
        n_reaches = 25
        preds = {
            "Pb": np.full(n_reaches, -1.5),  # ~0.0316 mg/L
            "Cd": np.full(n_reaches, -2.5),
            "Cr": np.full(n_reaches, -1.3),
            "As": np.full(n_reaches, -1.8),
        }
        cov = np.eye(4) * 0.1
        out = simulate_correlated_water_risk_mc(
            preds, cov, ["Pb", "Cd", "Cr", "As"], n_iter=1000, seed=42
        )
        self.assertTrue(np.all(out["HI_Adult_P95"] >= out["HI_Adult_Median"]))
        self.assertTrue(np.all((out["Prob_HI_gt_1"] >= 0.0) & (out["Prob_HI_gt_1"] <= 1.0)))
        self.assertTrue(np.all((out["Prob_CR_gt_1e4"] >= 0.0) & (out["Prob_CR_gt_1e4"] <= 1.0)))

    def test_extracted_hasi_and_track_b_artifacts(self):
        import pathlib
        out_dir = pathlib.Path(__file__).resolve().parent.parent / "data" / "derived" / "prediction_model"
        t1 = pd.read_csv(out_dir / "hasi_table1_soil.csv")
        t2 = pd.read_csv(out_dir / "hasi_table2_water.csv")
        t3 = pd.read_csv(out_dir / "hasi_table3_crops.csv")
        tb = pd.read_parquet(out_dir / "track_b_soil_crop_pairs.parquet")
        wa = pd.read_parquet(out_dir / "water_augmented_modeling_table.parquet")

        self.assertEqual(len(t1), 45)
        self.assertEqual(len(t2), 43)
        self.assertEqual(len(t3), 94)
        self.assertEqual(len(tb), 94)
        self.assertFalse(t3["Division"].isna().any())
        self.assertEqual(len(wa), 196)
        self.assertTrue(set(["Primary_Site_DB", "Hasi2025_River_Study"]).issubset(set(wa["Data_Origin"])))


if __name__ == "__main__":
    unittest.main(verbosity=2)
