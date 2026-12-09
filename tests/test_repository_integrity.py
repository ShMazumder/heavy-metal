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

    def test_expected_table_cardinalities(self):
        self.assertEqual(len(self.studies), 28)
        self.assertEqual(len(self.stations), 222)
        self.assertEqual(len(self.matched), 85)
        self.assertEqual(len(self.water), 268)
        self.assertEqual(len(self.sediment), 289)
        self.assertEqual(len(self.master), 557)
        self.assertEqual(len(self.evidence), 28)
        self.assertEqual(len(self.prisma), 16)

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
        self.assertEqual(len(georef), 85)
        self.assertEqual(
            len(georef[["Lat_WGS84", "Lon_WGS84"]].drop_duplicates()), 58
        )
        self.assertTrue(((georef["Lat_WGS84"] >= 20.0) & (georef["Lat_WGS84"] <= 27.0)).all())
        self.assertTrue(((georef["Lon_WGS84"] >= 87.5) & (georef["Lon_WGS84"] <= 93.0)).all())
        self.assertTrue((self.matched["snap_dist_utm45n_m"] >= 0).all())
        self.assertLessEqual(self.matched["snap_dist_utm45n_m"].max(), 2000.0)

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
                "stations": 222,
                "station_hydrorivers": 85,
                "water_records": 268,
                "sediment_records": 289,
                "master_harmonized": 557,
                "study_extraction_evidence": 28,
                "prisma_screening_records": 16,
                "v_water_topological": 268,
                "v_sediment_topological": 289,
            }
            for name, expected in expected_counts.items():
                self.assertIn(name, objs)
                cnt = con.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
                self.assertEqual(cnt, expected, f"Row count mismatch on {name}")
        finally:
            con.close()


class TestManuscriptConsistency(unittest.TestCase):
    MANUSCRIPT_DIRS = [
        "paper_1_stoten",
        "paper_2_environmental_pollution",
        "paper_3_systematic_review",
        "paper_4_data_descriptor",
        "paper_5_spatial_ml_risk",
        "paper_6_soil_crop_bioaccumulation",
        "conference_1_igarss",
        "conference_2_water",
    ]

    def test_all_manuscript_figures_and_citations_resolve(self):
        cite_re = re.compile(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}")
        fig_re = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}")
        bib_key_re = re.compile(r"@\w+\{([^,\s]+),")

        for folder in self.MANUSCRIPT_DIRS:
            mdir = MANUSCRIPTS / folder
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

    def test_no_stale_projection_or_station_denominators(self):
        p1_tex = (MANUSCRIPTS / "paper_1_stoten" / "main.tex").read_text(encoding="utf-8")
        self.assertNotIn("EPSG:3857", p1_tex)
        self.assertIn("EPSG:32645", p1_tex)

        c1_tex = (MANUSCRIPTS / "conference_1_igarss" / "main.tex").read_text(encoding="utf-8")
        self.assertNotIn("EPSG:3857", c1_tex)
        self.assertIn("EPSG:32645", c1_tex)

        p3_tex = (MANUSCRIPTS / "paper_3_systematic_review" / "main.tex").read_text(
            encoding="utf-8"
        )
        self.assertNotIn("N=426", p3_tex)
        self.assertNotIn("48.4\\%", p3_tex)
        self.assertNotIn("fig3_spatial.png", p3_tex)
        self.assertIn("fig3_evidence_map.png", p3_tex)


if __name__ == "__main__":
    unittest.main(verbosity=2)
