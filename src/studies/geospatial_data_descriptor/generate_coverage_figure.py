"""Generate Figure 1 for Paper 4 (Data Descriptor) from normalized DB outputs."""

import json
import sys
from pathlib import Path

import geopandas as gpd
import matplotlib.lines as mlines
import matplotlib.pyplot as plt
import pandas as pd
import shapely
from shapely.geometry import shape

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.common.plot_style import SEQ_BLUES_3, add_neighbor_labels, add_scalebar_and_north, save_pub_fig


def _plot_stations(ax, pts: gpd.GeoDataFrame, size_gps: float = 36, size_proxy: float = 42) -> None:
    """Plot resolved stations differentiating media (color/shape) and GPS vs proxy (fill)."""
    media_style = {
        "Sediment": ("#D55E00", "o", 4),
        "Water": ("#0072B2", "^", 5),
        "Sediment, Water": ("#CC79A7", "s", 6),
    }
    for stype, (color, marker, z) in media_style.items():
        sub = pts[pts["Sample_Types"] == stype]
        if sub.empty:
            continue
        gps = sub[sub["Is_GPS"]]
        prx = sub[~sub["Is_GPS"]]
        if not prx.empty:
            ax.scatter(
                prx["Lon_WGS84"],
                prx["Lat_WGS84"],
                s=size_proxy,
                marker=marker,
                facecolors="white",
                edgecolors=color,
                linewidths=1.2,
                alpha=0.95,
                zorder=z,
            )
        if not gps.empty:
            ax.scatter(
                gps["Lon_WGS84"],
                gps["Lat_WGS84"],
                s=size_gps,
                marker=marker,
                facecolors=color,
                edgecolors="white",
                linewidths=0.45,
                alpha=0.92,
                zorder=z + 0.2,
            )


def main() -> None:
    reaches_raw = gpd.read_file(ROOT / "data/raw/hydrorivers_bangladesh.gpkg", layer="hydrorivers_bangladesh")
    bd_geom = shape(json.loads((ROOT / "data/raw/bangladesh_boundary.geojson").read_text(encoding="utf-8"))["geometry"])
    bd_gdf = gpd.GeoDataFrame(geometry=[bd_geom], crs="EPSG:4326")
    # Mask bounding-box clip strictly to Bangladesh polygon via representative_point()
    pts_rep = reaches_raw.geometry.representative_point()
    reaches = reaches_raw.loc[shapely.contains_xy(bd_geom, pts_rep.x.to_numpy(), pts_rep.y.to_numpy())].copy().reset_index(drop=True)
    stations = pd.read_csv(ROOT / "data/processed/stations.csv")
    studies = pd.read_csv(ROOT / "data/processed/studies.csv")
    matched = pd.read_csv(ROOT / "data/processed/station_hydrorivers_matched.csv")

    geo_st = stations.dropna(subset=["Lat_WGS84", "Lon_WGS84"]).copy()
    geo_st = geo_st.merge(studies[["Study_ID", "Sample_Types"]], on="Study_ID", how="left")
    geo_st["Is_GPS"] = geo_st["Coord_Precision"] == "EXACT_POINT_DD"
    pts = gpd.GeoDataFrame(
        geo_st,
        geometry=gpd.points_from_xy(geo_st["Lon_WGS84"], geo_st["Lat_WGS84"]),
        crs="EPSG:4326",
    )

    n_gps = int(geo_st["Is_GPS"].sum())
    n_proxy = int((~geo_st["Is_GPS"]).sum())
    n_coords = int(geo_st[["Lat_WGS84", "Lon_WGS84"]].drop_duplicates().shape[0])

    reaches_utm = reaches.to_crs("EPSG:32645")
    pts_utm = pts.to_crs("EPSG:32645")
    reaches_utm["len_km"] = reaches_utm.geometry.length / 1000.0
    total_len = float(reaches_utm["len_km"].sum())

    buf10 = pts_utm.geometry.buffer(10000).union_all()
    buf25 = pts_utm.geometry.buffer(25000).union_all()
    buf50 = pts_utm.geometry.buffer(50000).union_all()

    pct10 = 100.0 * reaches_utm[reaches_utm.geometry.intersects(buf10)]["len_km"].sum() / total_len
    pct25 = 100.0 * reaches_utm[reaches_utm.geometry.intersects(buf25)]["len_km"].sum() / total_len
    pct50 = 100.0 * reaches_utm[reaches_utm.geometry.intersects(buf50)]["len_km"].sum() / total_len

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 6.5), gridspec_kw={"width_ratios": [1.35, 1.0]})

    bd_gdf.boundary.plot(ax=ax1, color="#334155", linewidth=0.85, zorder=3)
    reaches.plot(ax=ax1, color="#cbd5e1", linewidth=0.35, zorder=1)
    major = reaches[(reaches["ORD_STRA"] >= 4) & (reaches["DIS_AV_CMS"] >= 50)]
    major.plot(ax=ax1, color="#475569", linewidth=0.95, zorder=2)

    _plot_stations(ax1, pts)

    ax1.set_xlim(87.85, 92.85)
    ax1.set_ylim(20.55, 26.75)
    add_neighbor_labels(ax1, fontsize=7.0)
    add_scalebar_and_north(ax1, lon0=90.95, lat0=20.95, bar_km=100, north_xy=(92.42, 25.95), fontsize=8.0)

    # Compact zoom insets for dense urban clusters
    inset_specs = [
        ("Dhaka", [0.64, 0.57, 0.34, 0.23], (90.26, 90.66), (23.52, 23.94)),
        ("Chattogram", [0.03, 0.30, 0.27, 0.21], (91.74, 92.12), (22.18, 22.58)),
    ]
    for title_in, rect, xlim_in, ylim_in in inset_specs:
        ax_in = ax1.inset_axes(rect)
        bd_gdf.boundary.plot(ax=ax_in, color="#334155", linewidth=0.6, zorder=2)
        reaches.plot(ax=ax_in, color="#cbd5e1", linewidth=0.35, zorder=1)
        major.plot(ax=ax_in, color="#475569", linewidth=0.9, zorder=2)
        _plot_stations(ax_in, pts, size_gps=24, size_proxy=30)
        ax_in.set_xlim(*xlim_in)
        ax_in.set_ylim(*ylim_in)
        ax_in.set_xticks([])
        ax_in.set_yticks([])
        ax_in.set_xlabel("")
        ax_in.set_ylabel("")
        ax_in.set_title(title_in, fontsize=7.2, fontweight="bold", pad=2)
        for sp in ax_in.spines.values():
            sp.set_edgecolor("#475569")
            sp.set_linewidth(0.8)

    n_sed = int((geo_st["Sample_Types"] == "Sediment").sum())
    n_wat = int((geo_st["Sample_Types"] == "Water").sum())
    n_dual = int((geo_st["Sample_Types"] == "Sediment, Water").sum())
    handles = [
        mlines.Line2D([], [], color="#475569", lw=1.2, label="Major rivers (Strahler ≥ 4, Q ≥ 50 m³/s)"),
        mlines.Line2D([], [], color="#D55E00", marker="o", ls="None", markersize=6, label=f"Sediment only (n={n_sed} stns)"),
        mlines.Line2D([], [], color="#0072B2", marker="^", ls="None", markersize=6, label=f"Water only (n={n_wat} stns)"),
        mlines.Line2D([], [], color="#CC79A7", marker="s", ls="None", markersize=6, label=f"Dual medium (n={n_dual} stns)"),
        mlines.Line2D([], [], color="#334155", marker="o", ls="None", markersize=5.5, markerfacecolor="#334155", label=f"Filled = reported GPS (n={n_gps})"),
        mlines.Line2D([], [], color="#334155", marker="o", ls="None", markersize=5.5, markerfacecolor="white", markeredgewidth=1.1, label=f"Hollow = proxy coord (n={n_proxy})"),
    ]

    ax1.set_title(
        f"A. Georeferenced Stations ({len(pts)}/{len(stations)} stns across {n_coords} coords)\n"
        f"UTM 45N Snap Offset: mean {matched['snap_dist_utm45n_m'].mean():.1f} m, median {matched['snap_dist_utm45n_m'].median():.1f} m",
        fontsize=10.3,
        fontweight="bold",
    )
    ax1.set_xlabel("Longitude (WGS84)")
    ax1.set_ylabel("Latitude (WGS84)")
    ax1.legend(handles=handles, loc="lower left", frameon=True, framealpha=0.94, fontsize=7.2)
    ax1.grid(True, linestyle=":", alpha=0.4)

    radii = ["10 km", "25 km", "50 km"]
    vals = [pct10, pct25, pct50]
    bars = ax2.bar(radii, vals, color=list(reversed(SEQ_BLUES_3)), edgecolor="#1e293b", linewidth=0.8, width=0.55)
    for bar, val in zip(bars, vals):
        ax2.text(bar.get_x() + bar.get_width() / 2.0, val + 1.2, f"{val:.1f}%", ha="center", va="bottom", fontweight="bold", fontsize=10)
    ax2.set_ylim(0, max(vals) + 12)
    ax2.set_ylabel("Bangladesh HydroRIVERS Length Covered (%)")
    ax2.set_title(
        f"B. Hydrographic Network Proximity Coverage\n(N = {len(reaches):,} reaches inside Bangladesh, {total_len:,.0f} km total)",
        fontsize=10.3,
        fontweight="bold",
    )
    ax2.grid(axis="y", linestyle=":", alpha=0.4)
    ax2.text(
        0.5,
        -0.14,
        "Clip: representative_point()  |  Metric: UTM 45N polygon buffer intersection (incl. 28 proxy stns)",
        transform=ax2.transAxes,
        ha="center",
        va="top",
        fontsize=7.6,
        color="#475569",
    )

    plt.tight_layout()
    out_path = ROOT / "manuscripts/geospatial_data_descriptor/fig1_spatial_coverage.png"
    save_pub_fig(fig, out_path, dpi=300, bbox_inches="tight", also_pdf=True)
    plt.close(fig)
    print(f"Saved {out_path} (+ PDF): 10km={pct10:.1f}%, 25km={pct25:.1f}%, 50km={pct50:.1f}%, GPS={n_gps}, proxy={n_proxy}")


if __name__ == "__main__":
    main()
