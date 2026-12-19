"""Generate Figure 1 for Paper 4 (Data Descriptor) from normalized DB outputs."""

import json
from pathlib import Path
import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
import shapely
from shapely.geometry import shape


def main() -> None:
    root = Path(__file__).resolve().parents[3]
    reaches_raw = gpd.read_file(root / "data/raw/hydrorivers_bangladesh.gpkg", layer="hydrorivers_bangladesh")
    bd_geom = shape(json.loads((root / "data/raw/bangladesh_boundary.geojson").read_text(encoding="utf-8"))["geometry"])
    bd_gdf = gpd.GeoDataFrame(geometry=[bd_geom], crs="EPSG:4326")
    # Mask bounding-box clip strictly to Bangladesh polygon (matches Flagship & Paper 5)
    pts_rep = reaches_raw.geometry.representative_point()
    reaches = reaches_raw.loc[shapely.contains_xy(bd_geom, pts_rep.x.to_numpy(), pts_rep.y.to_numpy())].copy().reset_index(drop=True)
    stations = pd.read_csv(root / "data/processed/stations.csv")
    studies = pd.read_csv(root / "data/processed/studies.csv")
    matched = pd.read_csv(root / "data/processed/station_hydrorivers_matched.csv")

    geo_st = stations.dropna(subset=["Lat_WGS84", "Lon_WGS84"]).copy()
    geo_st = geo_st.merge(studies[["Study_ID", "Sample_Types"]], on="Study_ID", how="left")
    pts = gpd.GeoDataFrame(
        geo_st,
        geometry=gpd.points_from_xy(geo_st["Lon_WGS84"], geo_st["Lat_WGS84"]),
        crs="EPSG:4326",
    )

    reaches_utm = reaches.to_crs("EPSG:32645")
    pts_utm = pts.to_crs("EPSG:32645")
    reaches_utm["len_km"] = reaches_utm.geometry.length / 1000.0
    total_len = reaches_utm["len_km"].sum()

    buf10 = pts_utm.geometry.buffer(10000).union_all()
    buf25 = pts_utm.geometry.buffer(25000).union_all()
    buf50 = pts_utm.geometry.buffer(50000).union_all()

    pct10 = 100.0 * reaches_utm[reaches_utm.geometry.intersects(buf10)]["len_km"].sum() / total_len
    pct25 = 100.0 * reaches_utm[reaches_utm.geometry.intersects(buf25)]["len_km"].sum() / total_len
    pct50 = 100.0 * reaches_utm[reaches_utm.geometry.intersects(buf50)]["len_km"].sum() / total_len

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6.2), gridspec_kw={"width_ratios": [1.35, 1.0]})

    bd_gdf.boundary.plot(ax=ax1, color="#334155", linewidth=0.85, zorder=3)
    reaches.plot(ax=ax1, color="#cbd5e1", linewidth=0.35, zorder=1)
    major = reaches[(reaches["ORD_STRA"] >= 4) & (reaches["DIS_AV_CMS"] >= 50)]
    major.plot(ax=ax1, color="#64748b", linewidth=0.95, zorder=2, label="Major rivers (Strahler >= 4)")

    palette = {
        "Sediment": ("#b45309", "o", "Sediment only"),
        "Water": ("#0284c7", "^", "Water only"),
        "Sediment, Water": ("#7c3aed", "s", "Dual medium"),
    }
    for stype, (color, marker, label) in palette.items():
        sub = pts[pts["Sample_Types"] == stype]
        if not sub.empty:
            sub.plot(
                ax=ax1,
                color=color,
                marker=marker,
                markersize=36,
                edgecolor="white",
                linewidth=0.5,
                alpha=0.9,
                zorder=4,
                label=f"{label} (n={len(sub)} stns)",
            )

    ax1.set_title(
        f"A. Georeferenced Stations ({len(pts)}/{len(stations)} stns across {pts[['Lat_WGS84','Lon_WGS84']].drop_duplicates().shape[0]} coords)\n"
        f"UTM 45N Snap Offset: mean {matched['snap_dist_utm45n_m'].mean():.1f} m, median {matched['snap_dist_utm45n_m'].median():.1f} m",
        fontsize=10.5,
        fontweight="bold",
    )
    ax1.set_xlabel("Longitude (WGS84)")
    ax1.set_ylabel("Latitude (WGS84)")
    ax1.legend(loc="lower left", frameon=True, fontsize=8.5)
    ax1.grid(True, linestyle=":", alpha=0.4)

    radii = ["10 km", "25 km", "50 km"]
    vals = [pct10, pct25, pct50]
    bars = ax2.bar(radii, vals, color=["#0ea5e9", "#2563eb", "#1e3a8a"], width=0.55)
    for bar, val in zip(bars, vals):
        ax2.text(bar.get_x() + bar.get_width() / 2.0, val + 1.2, f"{val:.1f}%", ha="center", va="bottom", fontweight="bold", fontsize=10)
    ax2.set_ylim(0, max(vals) + 12)
    ax2.set_ylabel("Bangladesh HydroRIVERS Length Covered (%)")
    ax2.set_title(
        f"B. Hydrographic Network Proximity Coverage\n(N = {len(reaches):,} reaches inside Bangladesh, {total_len:,.0f} km total)",
        fontsize=10.5,
        fontweight="bold",
    )
    ax2.grid(axis="y", linestyle=":", alpha=0.4)

    plt.tight_layout()
    out_path = root / "manuscripts/geospatial_data_descriptor/fig1_spatial_coverage.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print(f"Saved {out_path}: 10km={pct10:.1f}%, 25km={pct25:.1f}%, 50km={pct50:.1f}%")


if __name__ == "__main__":
    main()
