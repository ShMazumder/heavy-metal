"""Automated repository data, schema, geospatial, and manuscript integrity tests."""

import pathlib
import re
import sqlite3
import unittest
import pandas as pd


ROOT = pathlib.Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"
MANUSCRIPTS = ROOT / "manuscripts"


class TestProcessedDatabaseIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.studies = pd.read_csv(PROCESSED / "studies.csv")
        cls.stations = pd.read_csv(PROCESSED / "stations.csv")
        cls.matched = pd.read_csv(PROCESSED / "station_hydrorivers_matched.csv")
        cls.water = pd.read_csv(PROCESSED / "water_data.csv")
        cls.sediment = pd.read_csv(PROCESSED / "sediment_data.csv")
        cls.master = pd.read_csv(PROCESSED / "master_harmonized.csv")
        cls.evidence = pd.read_csv(PROCESSED / "study_extraction_evidence.csv")
        cls.prisma = pd.read_csv(PROCESSED / "prisma_screening_records.csv")

    def test_source_corrections(self):
        delta = pd.read_csv(PROCESSED / "station_value_corrections.csv")
        self.assertEqual(delta.groupby("Study_ID").size().to_dict(),
                         {"P08":24, "P09":1, "P13":6, "P19":45, "P22":4})
        self.assertFalse(delta.duplicated(["Obs_ID", "Metal"]).any())
        for records, unit in [(self.water,"_mg_L"),(self.sediment,"_mg_kg_dw")]:
            obs = records.set_index("Obs_ID")
            for row in delta[delta.Obs_ID.isin(obs.index)].itertuples():
                self.assertAlmostEqual(obs.at[row.Obs_ID,row.Metal+unit],float(row.Source_value))
            self.assertTrue(records.loc[records.Study_ID=="P27","Lat_WGS84"].isna().all())
        self.assertEqual(len(self.sediment.query("Study_ID=='P17'")),15)
        self.assertFalse(self.sediment.Study_ID.isin(["P14","P21","P25"]).any())
        self.assertEqual(self.water.Pb_mg_L.count(),133)
        self.assertEqual((self.water.Pb_mg_L>.010).sum(),117)
        self.assertEqual(self.water.Zn_mg_L.count(),77)

    def test_expected_table_cardinalities(self):
        self.assertEqual(len(self.studies), 28)
        self.assertEqual(len(self.stations), 203)
        self.assertEqual(len(self.matched), 92)
        self.assertEqual(len(self.water), 253)
        self.assertEqual(len(self.sediment), 242)
        self.assertEqual(len(self.master), 495)
        self.assertEqual(len(self.evidence), 28)
        self.assertEqual(len(self.prisma), 16)
        quarantined = pd.read_csv(PROCESSED / "campaign_duplicates_excluded.csv")
        self.assertEqual(len(quarantined), 20)
        self.assertEqual(set(quarantined["Paper_No"].unique()), {"P14", "P21", "P25"})

    def test_parquet_exports_exist(self):
        expected = [
            "studies.parquet",
            "stations.parquet",
            "station_hydrorivers_matched.parquet",
            "water_data.parquet",
            "sediment_data.parquet",
            "master_harmonized.parquet",
            "study_extraction_evidence.parquet",
            "prisma_screening_records.parquet",
            "campaign_duplicates_excluded.parquet",
        ]
        for fname in expected:
            self.assertTrue((PROCESSED / fname).is_file(), f"Missing {fname}")

    def test_station_uid_primary_and_foreign_keys(self):
        self.assertTrue(self.stations["Station_UID"].is_unique)
        self.assertTrue(self.matched["Station_UID"].is_unique)
        station_uids = set(self.stations["Station_UID"])
        self.assertTrue(set(self.matched["Station_UID"]).issubset(station_uids))
        self.assertTrue(set(self.water["Station_UID"]).issubset(station_uids))
        self.assertTrue(set(self.sediment["Station_UID"]).issubset(station_uids))
        self.assertTrue(set(self.master["Station_UID"]).issubset(station_uids))

    def test_georeferenced_station_bounds_and_snapping(self):
        georef = self.stations.dropna(subset=["Lat_WGS84", "Lon_WGS84"])
        self.assertEqual(len(georef), 92)
        self.assertEqual(
            len(georef[["Lat_WGS84", "Lon_WGS84"]].drop_duplicates()), 73
        )
        self.assertTrue(((georef["Lat_WGS84"] >= 20.0) & (georef["Lat_WGS84"] <= 27.0)).all())
        self.assertTrue(((georef["Lon_WGS84"] >= 87.5) & (georef["Lon_WGS84"] <= 93.0)).all())
        self.assertTrue((self.matched["snap_dist_utm45n_m"] >= 0).all())
        self.assertLessEqual(self.matched["snap_dist_utm45n_m"].max(), 2000.0)

        # Verify repaired primary-PDF provenance for P18 (Barishal), P26 (Padma), P22 (ICP-MS), and 3-tier water phase
        p18 = self.stations[self.stations["Study_ID"] == "P18"].dropna(subset=["Lat_WGS84"])
        self.assertFalse(p18.empty)
        self.assertTrue(((p18["Lat_WGS84"] > 22.6) & (p18["Lat_WGS84"] < 22.8)).all())
        self.assertTrue(((p18["Lon_WGS84"] > 90.3) & (p18["Lon_WGS84"] < 90.5)).all())

        p26 = self.stations[self.stations["Study_ID"] == "P26"].dropna(subset=["Lat_WGS84"])
        self.assertEqual(len(p26), 4)
        self.assertTrue(((p26["Lat_WGS84"] > 24.34) & (p26["Lat_WGS84"] < 24.38)).all())

        p22_method = self.studies.loc[self.studies["Study_ID"] == "P22", "Detection_Method"].iloc[0]
        self.assertIn("ICP-MS", str(p22_method))

        self.assertIn("Water_Phase_Class", self.water.columns)
        valid_phases = {
            "Pre_Acid_045um_Dissolved",
            "Post_Digest_Total",
            "Unfiltered_or_Coarse",
            "Bulk_WQ_Only",
        }
        observed_phases = set(self.water["Water_Phase_Class"].dropna().unique())
        self.assertTrue(observed_phases.issubset(valid_phases))
        self.assertEqual(observed_phases, valid_phases)

        self.assertTrue(
            (
                self.evidence["Verification_Status"]
                == "Single-curator audit reconciled against primary PDFs (P01-P28); dual-reviewer CEE sign-off pending"
            ).all()
        )

    def test_primary_pdf_errata_and_dedup_invariants(self):
        # P10 Cd cannot equal P10 Cr and must lie in the corrected ~0.77-1.17 mg/kg range
        p10 = self.sediment[self.sediment["Study_ID"] == "P10"]
        self.assertEqual(len(p10), 15)
        self.assertTrue((p10["Cd_mg_kg_dw"] <= 1.5).all())
        self.assertFalse((p10["Cd_mg_kg_dw"] == p10["Cr_mg_kg_dw"]).all())

        # P17 Cu and Zn are DTPA-extractable only, isolated from total acid digests
        p17 = self.sediment[self.sediment["Study_ID"] == "P17"]
        self.assertEqual(len(p17), 15)
        supp = pd.read_csv(ROOT / "data/raw/P17_supplement.csv").set_index("Station_No")
        for el in "Cu Zn Fe Mn Pb Cd Ni".split():
            key = el + ("_DTPA" if el in ("Cu","Zn","Fe","Mn") else "") + "_mg_kg_dw"
            self.assertTrue((p17[key] == p17["Station_No"].map(supp[el])).all())
        self.assertEqual(p17.Lat_WGS84.nunique(), 15)
        self.assertTrue((self.stations.query("Study_ID == 'P17'").Coord_Status == "RESOLVED").all())
        self.assertTrue(p17["Cu_DTPA_mg_kg_dw"].notna().all())
        self.assertTrue(p17["Zn_DTPA_mg_kg_dw"].notna().all())
        self.assertTrue(p17["Cu_mg_kg_dw"].isna().all())
        self.assertTrue(p17["Zn_mg_kg_dw"].isna().all())

        # P06 August (Rainy) and December (Winter) Pb must be positive; Summer <LOD censored
        p06 = self.water[self.water["Study_ID"] == "P06"]
        self.assertEqual(len(p06), 6)
        p06_aug_dec = p06[p06["Season"].isin(["Rainy", "Winter"])]
        self.assertEqual(len(p06_aug_dec), 4)
        self.assertTrue((p06_aug_dec["Pb_mg_L"] > 0).all())
        p06_apr = p06[p06["Season"] == "Summer"]
        self.assertTrue((p06_apr["Pb_Censored"] == 1).all())

        self.assertTrue(p06_apr.Zn_mg_L.isna().all())
        self.assertTrue((p06_apr.Zn_LOD_mg_L == .008).all())
        self.assertTrue(self.water.query("Study_ID == 'P02' and Station_No in ['S14','S15']").Pb_mg_L.isna().all())
        self.assertFalse(self.stations.query("Study_ID == 'P27'").Lat_WGS84.notna().any())
        self.assertFalse(self.sediment.Study_ID.eq("P14").any())
        self.assertEqual(self.sediment.query("Study_ID=='P19' and Station_No=='S1' and Season=='Summer'").Cu_mg_kg_dw.item(),21.54)
        self.assertEqual(self.water.query("Study_ID=='P22' and Station_No=='S7' and Season=='Rainy'").Cd_mg_L.item(),.00123)

        # Explicit censoring flags must be active in both matrices
        self.assertGreater(int(self.water["Censored_Flag"].sum()), 0)
        self.assertGreater(int(self.sediment["Censored_Flag"].sum()), 0)

        # Quarantined duplicate campaigns must be excluded from active matrices
        self.assertEqual(set(self.water["Study_ID"].unique()) & {"P14", "P21", "P25"}, set())
        self.assertEqual(set(self.sediment["Study_ID"].unique()) & {"P14", "P21", "P25"}, set())
        q_flag = self.studies.set_index("Study_ID")["Primary_Campaign_Included"]
        self.assertFalse(bool(q_flag.loc["P21"]))
        self.assertFalse(bool(q_flag.loc["P25"]))

        # Zero composite-key clones inside active matrices or master table
        mat_keys = ["Station_UID", "Season", "Sampling_Year"]
        self.assertEqual(int(self.water.duplicated(subset=mat_keys).sum()), 0)
        self.assertEqual(int(self.sediment.duplicated(subset=mat_keys).sum()), 0)
        master_keys = ["Station_UID", "Sample_Type", "Season", "Sampling_Year"]
        self.assertEqual(int(self.master.duplicated(subset=master_keys).sum()), 0)

    def test_sqlite_database_tables_and_views(self):
        con = sqlite3.connect(PROCESSED / "heavy_metal.db")
        try:
            objs = dict(
                con.execute(
                    "SELECT name, type FROM sqlite_master WHERE type IN ('table','view')"
                ).fetchall()
            )
            expected_counts = {
                "studies": 28,
                "stations": 203,
                "station_hydrorivers": 92,
                "water_records": 253,
                "sediment_records": 242,
                "master_harmonized": 495,
                "study_extraction_evidence": 28,
                "prisma_screening_records": 16,
                "campaign_duplicates_excluded": 20,
                "v_water_topological": 253,
                "v_sediment_topological": 242,
            }
            for name, expected in expected_counts.items():
                self.assertIn(name, objs)
                cnt = con.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
                self.assertEqual(cnt, expected, f"Row count mismatch on {name}")
        finally:
            con.close()

    def test_audit_remediation_pipeline_invariants(self):
        sw_dir = ROOT / "data" / "results" / "surface_water_synthesis"
        sem_dir = ROOT / "data" / "results" / "systematic_evidence_map"

        # 1. Coverage sensitivity monotonicity (5 <= 10 <= 25 <= 50 km) and unrounded cross-pipeline parity
        cov_sens = pd.read_csv(sw_dir / "coverage_sensitivity_5_10_25_50km.csv").set_index("Buffer_km")
        self.assertEqual(list(cov_sens.index), [5, 10, 25, 50])
        pcts = cov_sens["Covered_Length_Pct"].tolist()
        self.assertTrue(all(pcts[i] <= pcts[i + 1] for i in range(len(pcts) - 1)))

        net_cov = pd.read_csv(sem_dir / "network_coverage_by_matrix.csv").set_index("Population")
        wat_25_sem = float(net_cov.loc["Surface Water Trace Metals", "Cov_25km_Pct"])
        wat_25_sw = float(cov_sens.loc[25, "Covered_Length_Pct"])
        self.assertAlmostEqual(wat_25_sw, wat_25_sem, places=1)

        # 2. Tier 1 (64) + Tier 2 (28) snapping offset disaggregation
        snap_t = pd.read_csv(sem_dir / "snapping_tier_summary.csv").set_index("Precision_Group")
        self.assertEqual(int(snap_t.loc["Tier_1_Exact_GPS", "N_Stations"]), 64)
        self.assertEqual(int(snap_t.loc["Tier_2_Proxy_Box_Centroid", "N_Stations"]), 28)
        self.assertEqual(int(snap_t.loc["All_Georeferenced_Combined", "N_Stations"]), 92)

        # 3. ECR 2023 Inland Surface Water Schedule 2 Ka-1 presence
        exceed = pd.read_csv(sw_dir / "who_ecr_exceedance_summary.csv").set_index("Element")
        self.assertIn("BD2023_ISW_ClassA_Exceed_Pct", exceed.columns)
        self.assertTrue(pd.notna(exceed.loc["Pb", "BD2023_ISW_ClassA_Exceed_Pct"]))
        self.assertTrue(pd.notna(exceed.loc["Cr", "BD2023_ISW_ClassA_Exceed_Pct"]))

        # 4. Meta-regression small-K / K_Exposed < 4 descriptive-only gating (no p-values emitted)
        mreg = pd.read_csv(sem_dir / "meta_regression_results.csv")
        small_k = mreg[(mreg["K_Studies"] < 10) | (mreg["K_Exposed_Studies"] < 4) | (mreg["K_Reference_Studies"] < 4)]
        self.assertFalse(small_k.empty)
        self.assertTrue((small_k["Inference_Mode"] == "Descriptive_Only_Small_K").all())
        self.assertTrue(small_k["Wald_P_Val"].isna().all())

        # 5. Sediment SQGs (MacDonald TEC/PEC) and Fe-EF sensitivity (n=35, Al=0/242)
        sed_enr = pd.read_csv(sem_dir / "sediment_enrichment_summary.csv")
        self.assertTrue({"TEC_mg_kg", "PEC_mg_kg", "Pct_Above_TEC", "Pct_Above_PEC"}.issubset(set(sed_enr.columns)))
        fe_ef = pd.read_csv(sem_dir / "sediment_fe_ef_sensitivity_n35.csv")
        self.assertEqual(int(fe_ef["N_Fe_Rows"].max()), 35)
        self.assertTrue((fe_ef["N_Fe_Rows"] >= 15).all())
        self.assertTrue((fe_ef["N_Al_Rows"] == 0).all())
        self.assertTrue(set(fe_ef["Fe_Studies_NonRandom"].unique()).issubset({"P02", "P02,P04"}))


class TestManuscriptConsistency(unittest.TestCase):
    ACTIVE_MANUSCRIPTS = [
        "systematic_evidence_map",
        "geospatial_data_descriptor",
        "sediment_spatial_ml",
    ]
    RETIRED_MANUSCRIPTS = [
        "surface_water_synthesis",
        "paper_1_stoten",
        "paper_6_soil_crop_bioaccumulation",
        "conference_1_igarss",
        "conference_2_water",
    ]

    def test_active_manuscript_figures_and_citations_resolve(self):
        cite_re = re.compile(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}")
        fig_re = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}")
        bib_key_re = re.compile(r"@\w+\{([^,\s]+),")

        for folder in self.ACTIVE_MANUSCRIPTS:
            mdir = MANUSCRIPTS / folder
            self.assertTrue((mdir / "main.pdf").is_file(), f"Missing compiled PDF in {folder}")
            tex_text = (mdir / "main.tex").read_text(encoding="utf-8")
            bib_text = (mdir / "references.bib").read_text(encoding="utf-8")
            bib_keys = set(bib_key_re.findall(bib_text))

            cited_keys = set()
            for group in cite_re.findall(tex_text):
                for key in group.split(","):
                    k = key.strip()
                    if k:
                        cited_keys.add(k)
            missing_cites = cited_keys - bib_keys
            self.assertEqual(
                missing_cites, set(), f"Missing BibTeX keys in {folder}: {missing_cites}"
            )

            for fig_file in fig_re.findall(tex_text):
                self.assertTrue(
                    (mdir / fig_file).is_file(),
                    f"Missing figure {fig_file} referenced in {folder}/main.tex",
                )

    def test_retired_manuscripts_marked_explicitly(self):
        for folder in self.RETIRED_MANUSCRIPTS:
            mdir = ROOT / "archive" / "manuscripts" / folder
            self.assertTrue((mdir / "RETIRED.md").is_file(), f"Missing RETIRED.md in {folder}")
            tex_text = (mdir / "main.tex").read_text(encoding="utf-8")
            self.assertIn("[RETIRED]", tex_text)

    def test_no_stale_claims_fabricated_dois_or_corrupted_bib_years(self):
        for folder in self.ACTIVE_MANUSCRIPTS:
            mdir = MANUSCRIPTS / folder
            tex_text = (mdir / "main.tex").read_text(encoding="utf-8")
            bib_text = (mdir / "references.bib").read_text(encoding="utf-8")

            self.assertNotIn("10.5281/zenodo.24414976", tex_text)
            self.assertNotIn("double-blind re-extraction", tex_text)
            self.assertNotIn("Zero numerical discrepancies", tex_text)
            self.assertNotIn("Science of The Total Environment", tex_text)
            self.assertNotIn("Chemosphere", tex_text)
            self.assertNotIn("hasi2025", tex_text.lower())
            self.assertNotIn("hasi2025", bib_text.lower())
            self.assertNotIn("Water_Augmented", tex_text)
            if folder != "geospatial_data_descriptor":
                self.assertNotIn("EPSG:3857", tex_text)
            if folder in {"systematic_evidence_map", "geospatial_data_descriptor", "sediment_spatial_ml"}:
                self.assertIn("EPSG:32645", tex_text)

            # Verify Crossref-repaired BibTeX metadata when entries exist in bib_text
            if "Mortuza2024" in bib_text:
                self.assertNotIn("pages     = {e8}", bib_text)
                self.assertIn("66--75", bib_text)
            if "Ali2021" in bib_text:
                self.assertNotIn("Ali2020", bib_text)

        p3_tex = (MANUSCRIPTS / "systematic_evidence_map" / "main.tex").read_text(encoding="utf-8")
        self.assertNotIn("N=426", p3_tex)
        self.assertNotIn("OR = 33.95", p3_tex)
        self.assertNotIn("48.4\\%", p3_tex)
        self.assertNotIn("fig3_spatial.png", p3_tex)
        self.assertIn("fig3_evidence_map.png", p3_tex)
        self.assertIn("fig_meta_regression_forest_plot.png", p3_tex)
        self.assertIn(r"\input{results_macros.tex}", p3_tex)
        self.assertTrue((MANUSCRIPTS / "systematic_evidence_map" / "supplement.pdf").is_file())

        p5_tex = (MANUSCRIPTS / "sediment_spatial_ml" / "main.tex").read_text(encoding="utf-8")
        self.assertIn(r"\input{results_macros.tex}", p5_tex)
        self.assertIn("SpatialBlock", p5_tex)

        p4_tex = (MANUSCRIPTS / "geospatial_data_descriptor" / "main.tex").read_text(encoding="utf-8")
        self.assertIn("water_records w", p4_tex)
        self.assertIn("station_hydrorivers m", p4_tex)
        self.assertIn("N=80", p4_tex)
        # Enforce Data in Brief banned-prose-word policy outside code/SQL/citation/LaTeX-macro tokens
        p4_prose = re.sub(r"\\texttt\{[^}]*\}", " ", p4_tex)
        p4_prose = re.sub(r"\\url\{[^}]*\}", " ", p4_prose)
        p4_prose = re.sub(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{[^}]*\}", " ", p4_prose)
        p4_prose = re.sub(r"\b[A-Za-z]+(?:\\_[A-Za-z0-9]+)+\b", " ", p4_prose)
        p4_prose = re.sub(r"JOIN\s+studies\b", " ", p4_prose)
        self.assertIsNone(
            re.search(r"\b(stud(?:y|ies)|results?|conclusions?|research)\b", p4_prose, flags=re.IGNORECASE),
            "Banned Data in Brief prose word detected in geospatial_data_descriptor/main.tex",
        )

    def test_latex_macros_match_results_json(self):
        import json

        macro_re = re.compile(r"^\\newcommand\{\\([A-Za-z]+)\}\{(.*)\\xspace\}$")
        for folder in ("systematic_evidence_map", "sediment_spatial_ml"):
            res_path = ROOT / "data" / "results" / folder / "results.json"
            tex_path = MANUSCRIPTS / folder / "results_macros.tex"
            self.assertTrue(res_path.is_file(), f"Missing {res_path}")
            self.assertTrue(tex_path.is_file(), f"Missing {tex_path}")
            expected = json.loads(res_path.read_text(encoding="utf-8"))
            parsed = {}
            for line in tex_path.read_text(encoding="utf-8").splitlines():
                m = macro_re.match(line.strip())
                if m:
                    parsed[m.group(1)] = m.group(2)
            self.assertEqual(set(parsed.keys()), set(expected.keys()))
            for k, v in expected.items():
                expected_tex = str(v).replace("%", r"\%").replace("–", "--")
                self.assertEqual(parsed[k], expected_tex, f"Macro mismatch for {folder}.{k}")

    def test_active_docs_and_env_consistency(self):
        import json

        stale_patterns = [
            r"\b503(?!\.\d)\b",
            r"\b211(?!\.\d)\b",
            r"88 georeferenced",
            r"26 unique",
            r"0\.3865",
            r"26\.55%",
            r"P08\\_S1 through S5",
            r"`cv\\_folds`",
            r"\bROSES\b",
        ]
        active_files = [
            ROOT / "README.md",
            ROOT / "docs" / "PHASE_1_AUTHOR_TASKS.md",
            MANUSCRIPTS / "shared" / "submission_and_venue_guide.md",
            MANUSCRIPTS / "systematic_evidence_map" / "main.tex",
            MANUSCRIPTS / "geospatial_data_descriptor" / "main.tex",
            MANUSCRIPTS / "sediment_spatial_ml" / "main.tex",
        ]
        for path in active_files:
            txt = path.read_text(encoding="utf-8")
            for pat in stale_patterns:
                self.assertIsNone(re.search(pat, txt), f"Stale pattern {pat!r} found in {path}")

        prisma = json.loads((ROOT / "data" / "results" / "systematic_evidence_map" / "prisma_flow_counts.json").read_text(encoding="utf-8"))
        self.assertEqual(prisma["Included_Unique_Primary_Campaigns"], 25)
        self.assertEqual(prisma["Included_Sediment_Only_Studies"], 9)

        sem_res = json.loads((ROOT / "data" / "results" / "systematic_evidence_map" / "results.json").read_text(encoding="utf-8"))
        self.assertEqual(sem_res["StudyWindowYears"], "2010--2025")

        self.assertFalse((PROCESSED / "sediment_features_hydro.csv").exists())
        self.assertFalse((PROCESSED / "water_features_hydro.csv").exists())

        env_txt = (ROOT / "environment.yml").read_text(encoding="utf-8")
        req_txt = (ROOT / "requirements.txt").read_text(encoding="utf-8")
        self.assertIn("python=3.12", env_txt)
        self.assertIn("scikit-learn>=1.4.0", env_txt)
        self.assertIn("scikit-learn>=1.4.0", req_txt)


if __name__ == "__main__":
    unittest.main(verbosity=2)
