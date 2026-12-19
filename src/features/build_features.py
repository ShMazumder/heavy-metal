#!/usr/bin/env python3
"""
scripts/prediction_model/build_features.py

Builds Station_UID-normalized modeling tables for Bed Sediment and Surface
Water trace metals alongside the Bangladesh-masked HydroRIVERS reach grid
(vertex means strictly inside data/raw/bangladesh_boundary.geojson).

All spatial projections and distances are computed in metric UTM Zone 45N (EPSG:32645).
"""

from __future__ import annotations

import json
import os
import sqlite3
import struct
import numpy as np
import pandas as pd
import shapely
from shapely.geometry import shape
from pyproj import Transformer

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DB_PATH = os.path.join(ROOT_DIR, "data", "processed", "heavy_metal.db")
GPKG_PATH = os.path.join(ROOT_DIR, "data", "raw", "hydrorivers_bangladesh.gpkg")
BOUNDARY_PATH = os.path.join(ROOT_DIR, "data", "raw", "bangladesh_boundary.geojson")
OUT_DIR = os.path.join(ROOT_DIR, "data", "results", "sediment_spatial_ml")

WGS84_TO_UTM45N = Transformer.from_crs("EPSG:4326", "EPSG:32645", always_xy=True)

# Documented Bangladesh urban-industrial heavy metal hotspots (Lat, Lon in WGS84)
INDUSTRIAL_HUBS = {
    "dist_dhaka_core_km": (23.7104, 90.4074),        # Old Dhaka / Buriganga corridor
    "dist_hazaribagh_savar_km": (23.7770, 90.2680),  # Tannery / DEPZ industrial belt
    "dist_narayanganj_km": (23.6238, 90.5000),       # Shitalakhya textile/industrial belt
    "dist_chattogram_km": (22.3384, 91.8317),        # Lower Karnaphuli port & industrial zone
    "dist_sitakunda_ship_km": (22.4800, 91.7200),    # Shipbreaking coastal corridor
    "dist_khulna_rupsa_km": (22.8150, 90.5680),      # Khulna / Rupsa industrial corridor
    "dist_bogura_korotoa_km": (24.8481, 89.3730),    # Korotoa urban-industrial corridor
}

SEASON_MAP = {
    "Winter": "Winter_Dry",
    "winter": "Winter_Dry",
    "Summer": "Pre_Monsoon_Summer",
    "summer": "Pre_Monsoon_Summer",
    "Spring": "Pre_Monsoon_Summer",
    "Rainy": "Monsoon_Wet",
    "Late Autumn": "Post_Monsoon",
}

HIGH_SENS_CLASSES = ("ICP-MS", "GF-AAS", "HG-AAS")

TIER1_TOPO_FEATURES = [
    "utm_x_km",
    "utm_y_km",
    "log_upland_skm",
    "log_dis_av_cms",
    "log_catch_skm",
    "dist_dn_km",
    "dist_up_km",
    "length_km",
    "ord_stra",
    "runoff_intensity",
]

TIER2_ANTHRO_FEATURES = list(INDUSTRIAL_HUBS.keys()) + ["min_dist_industrial_km"]

SEASON_FEATURES = [
    "season_winter_dry",
    "season_premonsoon_summer",
    "season_monsoon_wet",
]

INFERENCE_FEATURES = TIER1_TOPO_FEATURES + TIER2_ANTHRO_FEATURES
SEASONAL_INFERENCE_FEATURES = INFERENCE_FEATURES + SEASON_FEATURES


def _parse_gpkg_centroid_lonlat(blob: bytes) -> tuple[float, float]:
    """Compute midpoint (lon, lat) from GeoPackage WKB LineString binary geometry."""
    flags = blob[3]
    env_code = (flags >> 1) & 0x07
    env_sizes = {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}
    offset = 8 + env_sizes.get(env_code, 0)
    endian = "<" if blob[offset] == 1 else ">"
    _, n_points = struct.unpack(f"{endian}II", blob[offset + 1 : offset + 9])
    pt_offset = offset + 9
    xs = []
    ys = []
    for _ in range(n_points):
        x, y = struct.unpack(f"{endian}dd", blob[pt_offset : pt_offset + 16])
        xs.append(x)
        ys.append(y)
        pt_offset += 16
    return float(np.mean(xs)), float(np.mean(ys))


def enrich_spatial_and_hydro_features(df: pd.DataFrame, lat_col: str, lon_col: str) -> pd.DataFrame:
    """Compute metric UTM Zone 45N coordinates, hydrological ratios, and industrial hub distances."""
    out = df.copy()
    x_m, y_m = WGS84_TO_UTM45N.transform(out[lon_col].values, out[lat_col].values)
    out["utm_x_m"] = x_m
    out["utm_y_m"] = y_m
    out["utm_x_km"] = x_m / 1000.0
    out["utm_y_km"] = y_m / 1000.0

    out["log_upland_skm"] = np.log10(np.clip(out["UPLAND_SKM"].astype(float), 0.1, None))
    out["log_dis_av_cms"] = np.log10(np.clip(out["DIS_AV_CMS"].astype(float), 1e-3, None))
    out["log_catch_skm"] = np.log10(np.clip(out["CATCH_SKM"].astype(float), 0.1, None))
    out["dist_dn_km"] = out["DIST_DN_KM"].astype(float)
    out["dist_up_km"] = out["DIST_UP_KM"].astype(float)
    out["length_km"] = out["LENGTH_KM"].astype(float)
    out["ord_stra"] = out["ORD_STRA"].astype(float)
    out["runoff_intensity"] = out["DIS_AV_CMS"].astype(float) / (out["UPLAND_SKM"].astype(float) + 1.0)

    hub_dists = []
    for col_name, (h_lat, h_lon) in INDUSTRIAL_HUBS.items():
        hx, hy = WGS84_TO_UTM45N.transform(h_lon, h_lat)
        d_km = np.hypot(x_m - hx, y_m - hy) / 1000.0
        out[col_name] = d_km
        hub_dists.append(d_km)
    out["min_dist_industrial_km"] = np.min(np.vstack(hub_dists), axis=0)
    return out


def add_season_and_audit_columns(df: pd.DataFrame, studies_df: pd.DataFrame) -> pd.DataFrame:
    """Add clean season one-hot indicators and non-predictor audit flags."""
    out = df.merge(
        studies_df[["Study_ID", "Detection_Method", "Author_Year", "Analytical_Instrument_Class"]],
        on="Study_ID",
        how="left",
    )
    out["Season_Clean"] = out["Season"].map(SEASON_MAP).fillna("Unclassified")
    out["season_winter_dry"] = (out["Season_Clean"] == "Winter_Dry").astype(float)
    out["season_premonsoon_summer"] = (out["Season_Clean"] == "Pre_Monsoon_Summer").astype(float)
    out["season_monsoon_wet"] = (out["Season_Clean"] == "Monsoon_Wet").astype(float)
    out["Is_High_Sensitivity"] = (
        out["Analytical_Instrument_Class"].fillna("").apply(lambda s: int(any(k in str(s) for k in HIGH_SENS_CLASSES)))
    )
    out["Is_Tier1_GPS"] = (out["Coord_Precision"] == "EXACT_POINT_DD").astype(int)
    out["Coord_Group"] = (
        out["Stn_Lat"].round(5).astype(str) + "_" + out["Stn_Lon"].round(5).astype(str)
    )
    return out


def build_all_tables() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load DB + HydroRIVERS GeoPackage and write normalized sediment, water, and reach tables."""
    os.makedirs(OUT_DIR, exist_ok=True)

    con_gpkg = sqlite3.connect(GPKG_PATH)
    reaches = pd.read_sql_query(
        "SELECT HYRIV_ID, NEXT_DOWN, MAIN_RIV, LENGTH_KM, DIST_DN_KM, DIST_UP_KM, "
        "CATCH_SKM, UPLAND_SKM, DIS_AV_CMS, ORD_STRA, geom FROM hydrorivers_bangladesh",
        con_gpkg,
    )
    con_gpkg.close()

    centroids = [_parse_gpkg_centroid_lonlat(b) for b in reaches["geom"]]
    reaches["Reach_Lon"] = [c[0] for c in centroids]
    reaches["Reach_Lat"] = [c[1] for c in centroids]
    reaches = reaches.drop(columns=["geom"])

    # Keep full snapped reach attributes BEFORE masking the inference/AOA grid
    # so border-river stations whose snapped reach midpoint falls just outside the polygon are NOT dropped.
    hydro_attrs = reaches[
        ["HYRIV_ID", "NEXT_DOWN", "MAIN_RIV", "LENGTH_KM", "DIST_DN_KM", "DIST_UP_KM", "CATCH_SKM"]
    ].copy()

    # Mask bounding-box clip strictly to Bangladesh polygon for the inference/AOA grid (matches Flagship domain)
    with open(BOUNDARY_PATH, encoding="utf-8") as fh:
        bd_geom = shape(json.load(fh)["geometry"])
    in_bd = shapely.contains_xy(
        bd_geom, reaches["Reach_Lon"].to_numpy(), reaches["Reach_Lat"].to_numpy()
    )
    n_bbox = len(reaches)
    reaches = reaches.loc[in_bd].reset_index(drop=True)
    print(f"Masked HydroRIVERS bbox ({n_bbox:,} reaches) to Bangladesh boundary: {len(reaches):,} reaches")
    reaches = enrich_spatial_and_hydro_features(reaches, "Reach_Lat", "Reach_Lon")

    con_db = sqlite3.connect(DB_PATH)
    studies_df = pd.read_sql_query(
        "SELECT s.Study_ID, s.Detection_Method, s.Author_Year, e.Analytical_Instrument_Class "
        "FROM studies s LEFT JOIN study_extraction_evidence e ON s.Study_ID = e.Study_ID",
        con_db,
    )
    sed_raw = pd.read_sql_query("SELECT * FROM v_sediment_topological", con_db)
    wat_raw = pd.read_sql_query("SELECT * FROM v_water_topological", con_db)
    con_db.close()

    def _prepare_matrix(df_mat: pd.DataFrame) -> pd.DataFrame:
        # Remove duplicate Coord_Precision:1 column from SQL view join
        df_clean = df_mat.loc[:, ~df_mat.columns.str.endswith(":1")].copy()
        geo = df_clean[
            df_clean["HYRIV_ID"].notna() & df_clean["Stn_Lat"].notna() & df_clean["Stn_Lon"].notna()
        ].copy()
        geo["HYRIV_ID"] = geo["HYRIV_ID"].astype(int)
        geo = geo.merge(hydro_attrs, on="HYRIV_ID", how="left")
        geo = enrich_spatial_and_hydro_features(geo, "Stn_Lat", "Stn_Lon")
        geo = add_season_and_audit_columns(geo, studies_df)
        return geo

    sed_df = _prepare_matrix(sed_raw)
    wat_df = _prepare_matrix(wat_raw)

    sed_df.to_parquet(os.path.join(OUT_DIR, "sediment_modeling_table.parquet"), index=False)
    wat_df.to_parquet(os.path.join(OUT_DIR, "water_modeling_table.parquet"), index=False)
    reaches.to_parquet(os.path.join(OUT_DIR, "national_reaches_features.parquet"), index=False)

    # Also write canonical station-season summaries
    print(f"Built sediment_modeling_table.parquet: {sed_df.shape} "
          f"({sed_df['Station_UID'].nunique()} Station_UIDs, {sed_df['Coord_Group'].nunique()} unique coords)")
    print(f"Built water_modeling_table.parquet:    {wat_df.shape} "
          f"({wat_df['Station_UID'].nunique()} Station_UIDs, {wat_df['Coord_Group'].nunique()} unique coords)")
    print(f"Built national_reaches_features.parquet: {reaches.shape}")
    return sed_df, wat_df, reaches


if __name__ == "__main__":
    build_all_tables()
