"""Shared publication styling, colorblind-safe palettes, map helpers, and atomic figure export."""

from __future__ import annotations

import math
import shutil
from pathlib import Path
from typing import Iterable

# Colorblind-safe palettes (Okabe-Ito / ColorBrewer)
OKABE_ITO = {
    "blue": "#0072B2",
    "sky": "#56B4E9",
    "orange": "#E69F00",
    "vermilion": "#D55E00",
    "bluish_green": "#009E73",
    "purple": "#CC79A7",
    "yellow": "#F0E442",
    "black": "#1E293B",
    "gray": "#94A3B8",
}

CV_PALETTE_4 = ["#0072B2", "#56B4E9", "#E69F00", "#CC79A7"]
BENCHMARK_PALETTE_4 = ["#D55E00", "#0072B2", "#56B4E9", "#CC79A7"]
SEQ_BLUES_3 = ["#08519C", "#4292C6", "#9ECAE1"]
APPRAISAL_3 = ["#E66101", "#E5E7EB", "#2166AC"]  # Low/Unstated, Moderate/Partial, High/Robust

# Human-readable predictor labels (18 spatial/hydrographic + 3 seasonal binary flags)
FEATURE_LABELS = {
    "dist_dhaka_core_km": "Distance to Dhaka core (km)",
    "dist_narayanganj_km": "Distance to Narayanganj hub (km)",
    "dist_hazaribagh_savar_km": "Distance to Hazaribagh–Savar (km)",
    "dist_sitakunda_ship_km": "Distance to Sitakunda shipbreaking (km)",
    "dist_khulna_rupsa_km": "Distance to Khulna–Rupsa hub (km)",
    "dist_chattogram_km": "Distance to Chattogram hub (km)",
    "dist_bogura_korotoa_km": "Distance to Bogura–Korotoa hub (km)",
    "min_dist_industrial_km": "Nearest industrial hub (km)",
    "runoff_intensity": "Runoff intensity (m³/s per km²)",
    "log_catch_skm": "log₁₀ reach catchment area (km²)",
    "log_upland_skm": "log₁₀ upstream drainage area (km²)",
    "log_dis_av_cms": "log₁₀ mean discharge (m³/s)",
    "dist_dn_km": "Distance downstream to outlet (km)",
    "dist_up_km": "Distance upstream to source (km)",
    "length_km": "Reach segment length (km)",
    "ord_stra": "Strahler stream order",
    "utm_x_km": "UTM 45N Easting (km)",
    "utm_y_km": "UTM 45N Northing (km)",
    "season_monsoon_wet": "Season: monsoon wet (Jun–Oct)",
    "season_premonsoon_summer": "Season: pre-monsoon (Mar–May)",
    "season_winter_dry": "Season: winter dry (Nov–Feb)",
}


def save_pub_fig(
    fig,
    primary_png: str | Path,
    mirror_pngs: Iterable[str | Path] = (),
    dpi: int = 300,
    bbox_inches: str | None = "tight",
    also_pdf: bool = True,
) -> None:
    """Save a figure once as PNG (plus optional vector PDF) and mirror byte-identically."""
    primary = Path(primary_png)
    primary.parent.mkdir(parents=True, exist_ok=True)
    save_kw = {"dpi": dpi}
    if bbox_inches is not None:
        save_kw["bbox_inches"] = bbox_inches
    fig.savefig(primary, **save_kw)
    if also_pdf:
        pdf_path = primary.with_suffix(".pdf")
        pdf_kw = {"bbox_inches": bbox_inches} if bbox_inches is not None else {}
        fig.savefig(pdf_path, **pdf_kw)
    for mp in mirror_pngs:
        dest = Path(mp)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(primary, dest)
        if also_pdf:
            shutil.copy2(primary.with_suffix(".pdf"), dest.with_suffix(".pdf"))


def add_scalebar_and_north(
    ax,
    lon0: float,
    lat0: float,
    bar_km: float = 100.0,
    north_xy: tuple[float, float] | None = None,
    fontsize: float = 8.0,
) -> None:
    """Add a geodesic-scaled km bar and simple north arrow to a WGS84 map axis."""
    km_per_deg_lon = 111.32 * math.cos(math.radians(lat0))
    dlon = bar_km / km_per_deg_lon
    # Scale bar line with end ticks
    tick_h = 0.08
    ax.plot([lon0, lon0 + dlon], [lat0, lat0], color="#1e293b", linewidth=2.0, zorder=10)
    ax.plot([lon0, lon0], [lat0 - tick_h, lat0 + tick_h], color="#1e293b", linewidth=1.2, zorder=10)
    ax.plot([lon0 + dlon, lon0 + dlon], [lat0 - tick_h, lat0 + tick_h], color="#1e293b", linewidth=1.2, zorder=10)
    ax.text(
        lon0 + dlon / 2.0,
        lat0 + tick_h + 0.05,
        f"{int(bar_km)} km",
        ha="center",
        va="bottom",
        fontsize=fontsize,
        fontweight="bold",
        color="#1e293b",
        zorder=10,
    )
    # North arrow
    if north_xy is None:
        nx, ny = lon0 + dlon * 0.5, lat0 + 0.55
    else:
        nx, ny = north_xy
    ax.annotate(
        "N",
        xy=(nx, ny + 0.42),
        xytext=(nx, ny),
        ha="center",
        va="center",
        fontsize=fontsize + 1.0,
        fontweight="bold",
        color="#1e293b",
        arrowprops=dict(arrowstyle="-|>", color="#1e293b", lw=1.4, mutation_scale=11),
        zorder=10,
    )


def add_neighbor_labels(ax, fontsize: float = 7.5) -> None:
    """Place subtle geographic context labels outside Bangladesh."""
    kw = dict(fontsize=fontsize, color="#64748b", style="italic", ha="center", va="center", zorder=1)
    ax.text(88.18, 25.55, "INDIA", **kw)
    ax.text(91.35, 25.60, "INDIA", **kw)
    ax.text(91.95, 24.05, "INDIA", **kw)
    ax.text(92.64, 21.85, "MYANMAR", rotation=-75, fontsize=fontsize - 0.8, color="#64748b", style="italic", ha="center", va="center", zorder=1)
    ax.text(89.62, 21.38, "Bay of Bengal", fontsize=fontsize + 0.1, color="#475569", style="italic", ha="center", va="center", zorder=1)
