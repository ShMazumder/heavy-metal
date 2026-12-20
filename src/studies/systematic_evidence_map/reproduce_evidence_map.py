#!/usr/bin/env python3
"""
scripts/paper_3/reproduce_paper_3_evidence_map.py

Master Evidence Synthesis and Quality Appraisal Pipeline for Paper 3.
Target: Environmental Research / Journal of Environmental Management.

Flagship Critical Systematic Review and Evidence Map:
"Can Published Evidence Support National-Scale Inference on Metal Contamination
in Bangladesh's Rivers? A Critical Systematic Review of Analytical Comparability,
Spatial Representativeness, and Ecological Risk Assessment"

Computes:
  1. Spatio-temporal evidence mapping across 2010–2025 literature.
  2. 8-Domain CEE / ROSES Critical Appraisal Matrix derived dynamically from
     independently documented extraction evidence (study_extraction_evidence.csv),
     using unique physical station densities and matrix-specific handling protocols.
  3. Analytical comparability & spectrometry stratification (Flame-AAS vs GF-AAS vs ICP-MS).
  4. Coordinate confidence breakdown (Tiers 1–3) and national spatial network coverage.
  5. Multi-matrix national river surveillance deficit across defined monitoring populations.
  6. PRISMA 2020 & ROSES evidence synthesis figures (300 DPI).
"""

import os
import sys
import json
import sqlite3
import struct
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.path import Path
import matplotlib.patches as patches
from shapely.geometry import Point, shape
from shapely.prepared import prep

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from src.common.plot_style import APPRAISAL_3, SEQ_BLUES_3, save_pub_fig

# Deterministic seed
np.random.seed(42)

OUT_DIR = 'data/results/systematic_evidence_map'
FIG_DIR = 'manuscripts/systematic_evidence_map'
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(FIG_DIR, exist_ok=True)

print("=" * 75)
print("STARTING PAPER 3 CRITICAL SYSTEMATIC EVIDENCE SYNTHESIS PIPELINE")
print("=" * 75)

# -----------------------------------------------------------------------------
# 1. LOAD AUDITED DATASETS & INDEPENDENT EXTRACTION EVIDENCE
# -----------------------------------------------------------------------------
df_evidence = pd.read_csv('data/processed/study_extraction_evidence.csv')
df_studies = pd.read_csv('data/processed/studies.csv')
df_water = pd.read_csv('data/processed/water_data.csv')
df_sediment = pd.read_csv('data/processed/sediment_data.csv')
df_stations = pd.read_csv('data/processed/stations.csv')

print(f"Loaded {len(df_evidence)} audited evidence profiles across 28 peer-reviewed studies.")
print(f"Loaded {len(df_water)} water records, {len(df_sediment)} sediment records.")
print(f"Loaded {len(df_stations)} normalized physical stations (Lat non-null: {df_stations['Lat_WGS84'].notna().sum()}, Lon non-null: {df_stations['Lon_WGS84'].notna().sum()}).")

# -----------------------------------------------------------------------------
# 2. 8-DOMAIN CEE / ROSES CRITICAL APPRAISAL MATRIX (DYNAMIC DERIVATION)
# -----------------------------------------------------------------------------
print("\n--- Deriving 8-Domain CEE / ROSES Appraisal Matrix From Documented Evidence ---")

def eval_sampling_design(row):
    """Domain 1: Sampling spatial density accounting for both station count and unique coordinate locations."""
    n_stn = int(row['Unique_Physical_Stations'])
    n_coords = int(row['Unique_Coordinate_Locations']) if 'Unique_Coordinate_Locations' in row else n_stn
    # Distinguish >=10 spatially distributed sites vs >=10 nominal sites collapsing onto a single centroid/box
    if n_stn >= 10 and (n_coords == 0 or n_coords >= 5):
        return 'High (>=10 Spatial Stations)'
    elif n_stn >= 5:
        return 'Moderate (5-9 Stations or Single-Box >=10)'
    else:
        return 'Low (<5 Stations)'

def eval_temporal_design(freq_type):
    """Domain 2: Temporal sampling design across hydrological seasons."""
    if 'Multi-season' in freq_type:
        return 'High (Multi-Season)'
    elif 'Two-season' in freq_type:
        return 'Moderate (Two-Season)'
    else:
        return 'Low (Single Campaign)'

def eval_spatial_provenance(coords_doc):
    """Domain 3: Geographic coordinate precision tier verified against primary PDFs."""
    if 'Handheld GPS' in coords_doc:
        return 'High (GPS Point DD)'
    elif any(k in coords_doc for k in ['Reach', 'Estuary bounding', 'Centroid', 'District centroid', 'Digitized']):
        return 'Moderate (Reach Box / Centroid)'
    else:
        return 'Low (Descriptive Gazetteer Only)'

def eval_sample_handling(row):
    """Domain 4: Matrix-specific filtration timing, digestion, and sieving protocols (3-tier water phase aware)."""
    types = str(row['Sample_Types'])
    doc = str(row['Sample_Handling_Documented'])
    wp = str(row.get('Water_Phase_Class', ''))
    has_water_pre045 = (wp == 'Pre_Acid_045um_Dissolved')
    has_water_post_or_coarse = wp in ('Post_Digest_Total', 'Unfiltered_or_Coarse')
    has_sed_dry = any(tok in doc.lower() for tok in ['dry-weight', '<106', '<2 mm', '10-mesh', 'sieved'])

    if 'Water' in types and 'Sediment' in types:
        if has_water_pre045 and has_sed_dry:
            return 'High (Dual Matrix Validated)'
        elif has_sed_dry and has_water_post_or_coarse:
            return 'Moderate (Post-Digest / Coarse Water + Dry Sediment)'
        else:
            return 'Low (Unspecified Handling)'
    elif 'Water' in types:
        if has_water_pre045:
            return 'High (Pre-Acid 0.45 um Dissolved)'
        elif has_water_post_or_coarse:
            return 'Moderate (Post-Digest Total or Coarse)'
        else:
            return 'Low (Bulk WQ / Unspecified Metals)'
    elif 'Sediment' in types:
        return 'High (Dry Weight Standardized)' if has_sed_dry else 'Low (Unstated)'
    return 'Moderate (Unspecified)'

def eval_analytical_method(row):
    """Domain 5: Analytical instrument sensitivity and spectral selectivity."""
    inst_class = str(row['Analytical_Instrument_Class'])
    wp = str(row.get('Water_Phase_Class', ''))
    if wp == 'Bulk_WQ_Only':
        if 'ICP-MS' in inst_class:
            return 'Moderate (Bulk WQ Extracted; ICP-MS Fig. 2)'
        return 'Low (Bulk Probe / Titrimetric Only)'
    if 'ICP-MS' in inst_class or 'GF-AAS' in inst_class:
        return 'High (ICP-MS / GF-AAS)'
    elif 'Flame-AAS' in inst_class or 'AAS' in inst_class:
        return 'Moderate (Flame-AAS)'
    else:
        return 'Low (Unspecified / Field Probe)'

def eval_analytical_qa_qc(crm_status):
    """Domain 6: Quality assurance via Certified Reference Materials (CRMs)."""
    if crm_status.startswith('Yes'):
        return 'High (CRM Verified)'
    elif crm_status.startswith('Partial'):
        return 'Moderate (Blanks / Calibration / SRDI Only)'
    else:
        return 'Low (Undocumented QA/QC)'

def eval_detection_reporting(lod_status):
    """Domain 7: Analytical sensitivity, Method Detection Limits, and non-detect handling."""
    if lod_status.startswith('Explicit') or lod_status.startswith('Half-LOD'):
        return 'High (Explicit LOD / Handling Rule)'
    elif lod_status.startswith('Referenced') or lod_status.startswith('BDL'):
        return 'Moderate (BDL Flagged / Supplement Cited)'
    else:
        return 'Low (Unstated / Censored Omitted)'

def eval_statistical_reporting(granularity):
    """Domain 8: Data transparency and station-level assay granularity."""
    if granularity.startswith('Station-by-station'):
        return 'High (Station-Level Assays)'
    else:
        return 'Moderate (Study Aggregated Means)'

appraisal_rows = []
for idx, row in df_evidence.iterrows():
    s_id = row['Study_ID']
    auth = row['Author_Year']
    
    d1 = eval_sampling_design(row)
    d2 = eval_temporal_design(row['Sampling_Frequency_Type'])
    d3 = eval_spatial_provenance(row['Coordinates_Provided'])
    d4 = eval_sample_handling(row)
    d5 = eval_analytical_method(row)
    d6 = eval_analytical_qa_qc(row['CRM_Verification_Status'])
    d7 = eval_detection_reporting(row['LOD_Reporting_Status'])
    d8 = eval_statistical_reporting(row['Assay_Granularity'])

    appraisal_rows.append({
        'Study_ID': s_id,
        'Author_Year': auth,
        'Sampling_Design': d1,
        'Temporal_Design': d2,
        'Geographical_Provenance': d3,
        'Sample_Handling': d4,
        'Analytical_Method': d5,
        'Analytical_QA_QC': d6,
        'Detection_Reporting': d7,
        'Statistical_Reporting': d8
    })

df_appraisal = pd.DataFrame(appraisal_rows)
df_appraisal.to_csv(f"{OUT_DIR}/study_quality_appraisal_8_domains.csv", index=False)
print("Saved study_quality_appraisal_8_domains.csv (All 28 Studies derived from evidence matrix)")

# -----------------------------------------------------------------------------
# 3. COORDINATE CONFIDENCE & SPATIAL COVERAGE BREAKDOWN (RQ3)
# -----------------------------------------------------------------------------
print("\n--- Computing Coordinate Precision Tiers & Spatial Denominators ---")

tot_stations = len(df_stations)
resolved_stations = (df_stations['Lat_WGS84'].notna() & df_stations['Lon_WGS84'].notna()).sum()
unresolved_stations = df_stations['Lat_WGS84'].isna().sum()

tier1_count = len(df_stations[df_stations['Coord_Precision'] == 'EXACT_POINT_DD'])
tier2_count = len(df_stations[df_stations['Coord_Precision'].isin(['DISTRICT_CENTROID_APPROX', 'REACH_BOUNDING_BOX'])])
tier3_count = len(df_stations[df_stations['Coord_Precision'] == 'MISSING_IN_CURATION'])

coord_tiers = pd.DataFrame([
    {'Tier': 'Tier 1: Explicit Reported GPS Coordinates', 'Snapped_Group': f'Included in {resolved_stations} Georeferenced', 'Count': tier1_count, 'Percentage': round(tier1_count/tot_stations*100, 1), 'Description': 'Verified handheld GPS decimal/DMS coordinates from published source tables'},
    {'Tier': 'Tier 2: Reach Bounding Box / District Centroid', 'Snapped_Group': f'Included in {resolved_stations} Georeferenced', 'Count': tier2_count, 'Percentage': round(tier2_count/tot_stations*100, 1), 'Description': 'Coarse reach bounding-box midpoints or district centroids snapped as spatial proxies'},
    {'Tier': 'Tier 3: Unresolved Descriptive Gazetteer Entry', 'Snapped_Group': 'Excluded from Network Snapping', 'Count': tier3_count, 'Percentage': round(tier3_count/tot_stations*100, 1), 'Description': 'Published station names without coordinates or maps (retained for narrative/database inventory)'},
    {'Tier': 'Total Registered Physical Station Inventory', 'Snapped_Group': f'{resolved_stations} Snapped + {unresolved_stations} Descriptive', 'Count': tot_stations, 'Percentage': 100.0, 'Description': 'All unique physical sampling stations cataloged across 28 peer-reviewed investigations'}
])
coord_tiers.to_csv(f"{OUT_DIR}/coordinate_precision_breakdown.csv", index=False)
print("Saved coordinate_precision_breakdown.csv")
print(coord_tiers[['Tier', 'Count', 'Percentage']])

df_snap = pd.read_csv('data/processed/station_hydrorivers_matched.csv')
df_snap_t = pd.merge(df_snap, df_stations[['Station_UID', 'Coord_Precision']], on='Station_UID', how='left')
snap_rows = []
for grp_name, mask in [
    ('Tier_1_Exact_GPS', df_snap_t['Coord_Precision'] == 'EXACT_POINT_DD'),
    ('Tier_2_Proxy_Box_Centroid', df_snap_t['Coord_Precision'].isin(['REACH_BOUNDING_BOX', 'DISTRICT_CENTROID_APPROX'])),
    ('All_Georeferenced_Combined', df_snap_t['Station_UID'].notna()),
]:
    sub_s = df_snap_t.loc[mask, 'snap_dist_utm45n_m'].dropna()
    snap_rows.append({
        'Precision_Group': grp_name,
        'N_Stations': int(len(sub_s)),
        'Mean_Offset_m': round(float(sub_s.mean()), 1),
        'Median_Offset_m': round(float(sub_s.median()), 1),
        'Max_Offset_m': round(float(sub_s.max()), 1),
        'Pct_Within_500m': round(float((sub_s <= 500.0).mean() * 100.0), 1),
        'Pct_Within_1000m': round(float((sub_s <= 1000.0).mean() * 100.0), 1),
    })
pd.DataFrame(snap_rows).to_csv(f"{OUT_DIR}/snapping_tier_summary.csv", index=False)
print("Saved snapping_tier_summary.csv (Tier 1 vs Tier 2 UTM 45N snapping offsets)")

# -----------------------------------------------------------------------------
# 4. SPECTROMETRY INSTRUMENT STRATIFICATION (RQ2)
# -----------------------------------------------------------------------------
print("\n--- Computing Spectrometry Stratification & Detection Limits ---")

def classify_element_spec(study_id, inst_class, element):
    if study_id == 'P11':
        if element in {'Cr', 'Cd'}:
            return 'HighSens'
        if element in {'Cu', 'Zn'}:
            return 'FlameAAS'
        return 'Unspecified'
    s = str(inst_class)
    if any(k in s for k in ('ICP-MS', 'GF-AAS', 'HG-AAS')):
        return 'HighSens'
    if 'Flame-AAS' in s or 'FAAS' in s or 'AAS' in s:
        return 'FlameAAS'
    return 'Other'

w_spec_merged = pd.merge(
    df_water,
    df_evidence[['Study_ID', 'Analytical_Instrument_Class']],
    on='Study_ID',
    how='left',
)

spec_summary = []
for el in ['Pb', 'Cr', 'Cd', 'As', 'Ni']:
    col = f"{el}_mg_L"
    if col in w_spec_merged.columns:
        tiers = w_spec_merged.apply(
            lambda r: classify_element_spec(r['Study_ID'], r['Analytical_Instrument_Class'], el),
            axis=1,
        )
        h_vals = w_spec_merged.loc[tiers == 'HighSens', col].dropna()
        f_vals = w_spec_merged.loc[tiers == 'FlameAAS', col].dropna()
        spec_summary.append({
            'Element': el,
            'High_Sens_N': len(h_vals),
            'High_Sens_Median': round(float(h_vals.median()), 4) if len(h_vals) > 0 else np.nan,
            'Flame_AAS_N': len(f_vals),
            'Flame_AAS_Median': round(float(f_vals.median()), 4) if len(f_vals) > 0 else np.nan
        })

df_spec = pd.DataFrame(spec_summary)
df_spec.to_csv(f"{OUT_DIR}/spectrometry_instrument_comparison.csv", index=False)
print("Saved spectrometry_instrument_comparison.csv")
print(df_spec)

# -----------------------------------------------------------------------------
# 5. GENERATE PUBLICATION FIGURES FOR PAPER 3 (300 DPI)
# -----------------------------------------------------------------------------
print("\n--- Generating Publication Quality Figures (300 DPI) ---")

# Figure 1: PRISMA 2020 Flow Diagram (Corrected Search Window: 2010–2025)
fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')

box_blue = dict(boxstyle="round,pad=0.5", fc="#E3F2FD", ec="#1565C0", lw=1.5)
box_orange = dict(boxstyle="round,pad=0.5", fc="#FFF3E0", ec="#E65100", lw=1.5)
box_green = dict(boxstyle="round,pad=0.5", fc="#E8F5E9", ec="#2E7D32", lw=1.5)

# Dynamic PRISMA counts from machine-readable log & database tables
df_prisma = pd.read_csv('data/processed/prisma_screening_records.csv')
n_ident = int(df_prisma[df_prisma['Stage'] == 'Identification']['Records_Identified'].sum())
n_dedup = int(df_prisma[df_prisma['Stage'] == 'Deduplication']['Records_Identified'].sum())
n_screen = int(df_prisma[df_prisma['Stage'] == 'Screening']['Records_Identified'].sum())
n_excl_ta = int(df_prisma[df_prisma['Stage'] == 'Exclusion_Title_Abstract']['Records_Identified'].sum())
n_elig = int(df_prisma[df_prisma['Stage'] == 'Eligibility']['Records_Identified'].sum())
n_excl_ft = int(df_prisma[df_prisma['Stage'] == 'Exclusion_Full_Text']['Records_Identified'].sum())
n_incl = int(df_prisma[df_prisma['Stage'] == 'Included']['Records_Identified'].sum())
n_sed_riv = df_sediment['River'].nunique()
n_sed_stn = df_sediment['Station_UID'].nunique()
n_wat_riv = df_water['River'].nunique()
n_wat_stn = df_water['Station_UID'].nunique()

ax.text(5, 9.3, "PRISMA 2020 & ROSES Systematic Evidence Flow (2010–2025)", fontsize=14, fontweight='bold', ha='center', va='center')

# Identification
ax.text(3, 8.0, f"Records identified from\ndatabases (2010–2025)\n(n = {n_ident:,})", bbox=box_blue, ha='center', va='center', fontsize=10)
ax.text(7, 8.0, f"Duplicates removed\nprior to screening\n(n = {n_dedup:,})", bbox=box_orange, ha='center', va='center', fontsize=10)

# Screening
ax.text(3, 5.8, f"Records screened\n(titles and abstracts)\n(n = {n_screen:,})", bbox=box_blue, ha='center', va='center', fontsize=10)
ax.text(7, 5.8, f"Records excluded\n(off-topic / non-fluvial)\n(n = {n_excl_ta:,})", bbox=box_orange, ha='center', va='center', fontsize=10)

# Eligibility
ax.text(3, 3.6, f"Full-text articles\nassessed for eligibility\n(n = {n_elig:,})", bbox=box_blue, ha='center', va='center', fontsize=10)
ax.text(7, 3.6, f"Full-text articles excluded\n(no station data / effluent / pre-2010)\n(n = {n_excl_ft:,})", bbox=box_orange, ha='center', va='center', fontsize=10)

# Included
ax.text(5, 1.4, f"Eligible Studies Included in Systematic Review (k = {n_incl})\n• Bed Sediment Records: N = {len(df_sediment)} ({n_sed_riv} river systems, {n_sed_stn} physical stations)\n• Surface Water Records: N = {len(df_water)} ({n_wat_riv} river systems, {n_wat_stn} physical stations)\n• Total Harmonized Assays: N = {len(df_sediment) + len(df_water)} across {len(df_stations)} unique physical sampling locations", bbox=box_green, ha='center', va='center', fontsize=10, fontweight='bold')

# Connective arrows
arrow = dict(arrowstyle="->", lw=1.5, color="#37474F")
ax.annotate("", xy=(3, 7.2), xytext=(3, 6.6), arrowprops=arrow)
ax.annotate("", xy=(5.2, 8.0), xytext=(4.7, 8.0), arrowprops=arrow)
ax.annotate("", xy=(3, 5.0), xytext=(3, 4.4), arrowprops=arrow)
ax.annotate("", xy=(5.3, 5.8), xytext=(4.8, 5.8), arrowprops=arrow)
ax.annotate("", xy=(3, 2.8), xytext=(4.0, 2.2), arrowprops=arrow)
ax.annotate("", xy=(5.3, 3.6), xytext=(4.8, 3.6), arrowprops=arrow)

# Note: Reconstructed PRISMA flow estimates are archived historically (not emitted into active manuscript).
print("Skipping active PRISMA flow diagram export (fixed-corpus edition; original screening logs unavailable).")

# Figure 2: 8-Domain Quality Appraisal Matrix Heatmap (with top summary bar & colorblind-safe palette)
domains = ['Sampling_Design', 'Temporal_Design', 'Geographical_Provenance', 'Sample_Handling',
           'Analytical_Method', 'Analytical_QA_QC', 'Detection_Reporting', 'Statistical_Reporting']
domain_labels = ['Sampling\nDesign', 'Temporal\nDesign', 'Spatial\nProvenance', 'Sample\nHandling',
                 'Analytical\nInstrument', 'Analytical\nQA/QC', 'LOD /\nNon-Detects', 'Granular\nReporting']

score_matrix = np.zeros((len(df_appraisal), len(domains)), dtype=int)
for r_i, r_data in df_appraisal.iterrows():
    for c_i, d in enumerate(domains):
        val = str(r_data[d])
        if 'High' in val:
            score_matrix[r_i, c_i] = 2
        elif 'Moderate' in val:
            score_matrix[r_i, c_i] = 1
        else:
            score_matrix[r_i, c_i] = 0

fig, (ax_sum, ax) = plt.subplots(
    2, 1, figsize=(12.4, 11.4), dpi=300, sharex=True,
    gridspec_kw={'height_ratios': [1.25, 8.8], 'hspace': 0.04}
)

n_tot = float(len(df_appraisal))
pct_high = 100.0 * (score_matrix == 2).sum(axis=0) / n_tot
pct_mod = 100.0 * (score_matrix == 1).sum(axis=0) / n_tot
pct_low = 100.0 * (score_matrix == 0).sum(axis=0) / n_tot
xs = np.arange(len(domains))
ax_sum.bar(xs, pct_high, color=APPRAISAL_3[2], edgecolor='white', linewidth=0.8, width=0.72, label='High / Robust (+)')
ax_sum.bar(xs, pct_mod, bottom=pct_high, color=APPRAISAL_3[1], edgecolor='white', linewidth=0.8, width=0.72, label='Moderate / Partial (~)')
ax_sum.bar(xs, pct_low, bottom=pct_high + pct_mod, color=APPRAISAL_3[0], edgecolor='white', linewidth=0.8, width=0.72, label='Low / Unstated (−)')
for j in range(len(domains)):
    if pct_high[j] >= 16:
        ax_sum.text(j, pct_high[j] / 2.0, f"{pct_high[j]:.0f}%", ha='center', va='center', fontsize=8, fontweight='bold', color='white')
    if pct_low[j] >= 16:
        ax_sum.text(j, pct_high[j] + pct_mod[j] + pct_low[j] / 2.0, f"{pct_low[j]:.0f}%", ha='center', va='center', fontsize=8, fontweight='bold', color='white')
ax_sum.set_ylim(0, 100)
ax_sum.set_ylabel('% of 28\narticles', fontsize=9, fontweight='bold')
ax_sum.spines[['top', 'right']].set_visible(False)
ax_sum.tick_params(axis='x', which='both', bottom=False, labelbottom=False)
ax_sum.legend(loc='upper center', bbox_to_anchor=(0.5, 1.38), ncol=3, frameon=True, fontsize=9.2)
ax_sum.set_title("8-Domain CEE Critical Appraisal Matrix Across All 28 Source Articles", fontsize=13, fontweight='bold', pad=32)

cmap = plt.cm.colors.ListedColormap(APPRAISAL_3)
ax.imshow(score_matrix, cmap=cmap, aspect='auto', vmin=0, vmax=2, interpolation='nearest')
glyph_map = {0: ('−', 'white'), 1: ('~', '#334155'), 2: ('+', 'white')}
for r_i in range(score_matrix.shape[0]):
    for c_i in range(score_matrix.shape[1]):
        g, gcol = glyph_map[int(score_matrix[r_i, c_i])]
        ax.text(c_i, r_i, g, ha='center', va='center', fontsize=9.5, fontweight='bold', color=gcol)

ax.set_xticks(np.arange(-0.5, len(domains), 1), minor=True)
ax.set_yticks(np.arange(-0.5, len(df_appraisal), 1), minor=True)
ax.grid(which='minor', color='white', linestyle='-', linewidth=1.2)
ax.tick_params(which='minor', bottom=False, left=False)

quarantined_ids = {'P14', 'P21', 'P25'}
ylabels = [
    f"{r['Study_ID']}{'*' if r['Study_ID'] in quarantined_ids else ''} ({r['Author_Year']})"
    for _, r in df_appraisal.iterrows()
]
ax.set_xticks(range(len(domains)))
ax.set_xticklabels(domain_labels, fontsize=9.2, fontweight='bold')
ax.set_yticks(range(len(df_appraisal)))
ax.set_yticklabels(ylabels, fontsize=8.0)

fig.text(
    0.5, 0.012,
    "* Quarantined duplicate/overlap campaigns (P14, P21, P25) appraised for corpus completeness; excluded from active numerical synthesis.",
    ha='center', va='bottom', fontsize=8.3, style='italic', color='#475569'
)

fig.subplots_adjust(left=0.22, right=0.97, top=0.89, bottom=0.075)
save_pub_fig(
    fig,
    f"{FIG_DIR}/fig2_quality_heatmap.png",
    mirror_pngs=[f"{OUT_DIR}/fig2_quality_appraisal_heatmap.png"],
    dpi=300,
    bbox_inches='tight',
    also_pdf=True,
)
plt.close(fig)
print("Saved fig2_quality_heatmap.png (+ PDF & data/results mirror)")

# -----------------------------------------------------------------------------
# Figure 3: Dedicated Systematic Review Evidence Atlas & Surveillance Synthesis
# (Replaces duplicate GIS map with review-specific 2-panel synthesis)
# -----------------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7), dpi=300)

# Panel A: River-by-River Literature Evidence Breakdown
# Tabulate studies and physical stations per river system
river_stats = []
master = pd.read_csv('data/processed/master_harmonized.csv')

for riv in sorted(master['River'].unique()):
    sub_m = master[master['River'] == riv]
    n_studies = sub_m['Paper_No'].nunique()
    has_water = (sub_m['Sample_Type'] == 'Water').any()
    has_sed = (sub_m['Sample_Type'] == 'Sediment').any()
    
    # Station stats from df_stations
    stn_sub = df_stations[df_stations['River'] == riv]
    n_stn = len(stn_sub)
    n_georef = stn_sub['Lat_WGS84'].notna().sum()
    n_desc = stn_sub['Lat_WGS84'].isna().sum()
    
    matrix_type = 'Both' if (has_water and has_sed) else ('Water' if has_water else 'Sediment')
    
    river_stats.append({
        'River': riv,
        'Studies_Count': n_studies,
        'Matrix_Type': matrix_type,
        'Physical_Stations': n_stn,
        'Georeferenced_Stations': n_georef,
        'Descriptive_Stations': n_desc
    })

df_riv = pd.DataFrame(river_stats).sort_values(by='Studies_Count', ascending=True)

y_pos = np.arange(len(df_riv))
colors = {'Both': '#0072B2', 'Water': '#56B4E9', 'Sediment': '#E69F00'}
bar_colors = [colors[m] for m in df_riv['Matrix_Type']]

bars = ax1.barh(y_pos, df_riv['Studies_Count'], color=bar_colors, edgecolor='#1e293b', linewidth=0.8, height=0.65)
ax1.set_yticks(y_pos)
ax1.set_yticklabels(df_riv['River'], fontsize=11, fontweight='bold')
ax1.set_xlabel('Retained reports per river (k; multi-river reports counted once per river)', fontsize=10.2, fontweight='bold')
ax1.set_title('(A) Retained Reports and Station Records by River\n(Multi-river reports counted in each sampled river)', fontsize=12, fontweight='bold')
ax1.set_xlim(0, max(df_riv['Studies_Count']) + 5.0)
ax1.grid(axis='x', linestyle='--', alpha=0.5)

# Annotate bars with physical station counts
for i, bar in enumerate(bars):
    k_rep = int(bar.get_width())
    stn_tot = df_riv.iloc[i]['Physical_Stations']
    geo = df_riv.iloc[i]['Georeferenced_Stations']
    desc = df_riv.iloc[i]['Descriptive_Stations']
    rep_lbl = "report" if k_rep == 1 else "reports"
    site_lbl = "site" if stn_tot == 1 else "sites"
    ax1.text(bar.get_width() + 0.15, bar.get_y() + bar.get_height()/2.0,
             f"{k_rep} {rep_lbl} ({stn_tot} {site_lbl}: {geo} geo, {desc} desc)",
             va='center', fontsize=8.3, fontweight='bold', color='#263238')

# Custom legend for Panel A
legend_elements = [
    patches.Patch(facecolor='#0072B2', edgecolor='#1e293b', label='Dual Matrix (Sediment + Water)'),
    patches.Patch(facecolor='#56B4E9', edgecolor='#1e293b', label='Surface Water Only'),
    patches.Patch(facecolor='#E69F00', edgecolor='#1e293b', label='Bed Sediment Only')
]
ax1.legend(handles=legend_elements, loc='lower right', fontsize=9, frameon=True)

# Panel B: Comparative Hydrographic Network Surveillance Deficit Across Monitoring Populations (Dynamic Calculation)
with open('data/raw/bangladesh_boundary.geojson') as f:
    bd_geo = json.load(f)
bd_prep_ev = prep(shape(bd_geo['geometry']))

conn_hr = sqlite3.connect('data/raw/hydrorivers_bangladesh.gpkg')
hr_rows = conn_hr.execute('SELECT HYRIV_ID, ORD_STRA, DIS_AV_CMS, LENGTH_KM, geom FROM hydrorivers_bangladesh').fetchall()
conn_hr.close()

maj_lats, maj_lons, maj_lens = [], [], []
for hid, ord_s, dis_av, length_km, blob in hr_rows:
    fl = blob[3]
    es = {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}.get((fl >> 1) & 0x07, 0)
    wkb = blob[8 + es:]
    en = '<' if wkb[0] == 1 else '>'
    npts = struct.unpack(en + 'I', wkb[5:9])[0]
    pts = struct.unpack(en + f'{npts * 2}d', wkb[9:9 + npts * 16])
    mlon = float(np.mean(pts[0::2]))
    mlat = float(np.mean(pts[1::2]))
    if bd_prep_ev.contains(Point(mlon, mlat)) and ord_s >= 4 and dis_av >= 50.0:
        maj_lats.append(mlat)
        maj_lons.append(mlon)
        maj_lens.append(float(length_km))

maj_lats = np.array(maj_lats)
maj_lons = np.array(maj_lons)
maj_lens = np.array(maj_lens)
tot_major_reaches = len(maj_lens)
tot_major_len = float(maj_lens.sum())

def hav_vec(lat1, lon1, lat2_arr, lon2_arr):
    R = 6371.0
    dlat = np.radians(lat2_arr - lat1)
    dlon = np.radians(lon2_arr - lon1)
    a = np.sin(dlat / 2.0)**2 + np.cos(np.radians(lat1)) * np.cos(np.radians(lat2_arr)) * np.sin(dlon / 2.0)**2
    return R * 2.0 * np.arcsin(np.sqrt(a))

def compute_cov_stats(coords_arr):
    dmin = np.min([hav_vec(la, lo, maj_lats, maj_lons) for la, lo in coords_arr], axis=0)
    return [
        round(float(maj_lens[dmin <= 5.0].sum() / tot_major_len * 100.0), 1),
        round(float(maj_lens[dmin <= 10.0].sum() / tot_major_len * 100.0), 1),
        round(float(maj_lens[dmin <= 25.0].sum() / tot_major_len * 100.0), 1),
        round(float(maj_lens[dmin <= 50.0].sum() / tot_major_len * 100.0), 1),
    ]

w_metal_cols = [c for c in ['As_mg_L', 'Cd_mg_L', 'Cr_mg_L', 'Cu_mg_L', 'Ni_mg_L', 'Pb_mg_L', 'Zn_mg_L'] if c in df_water.columns]
coords_water_m = df_water[df_water[w_metal_cols].notna().any(axis=1)].dropna(subset=['Lat_WGS84', 'Lon_WGS84'])[['Lat_WGS84', 'Lon_WGS84']].round(5).drop_duplicates().values
coords_sed_m = df_sediment.dropna(subset=['Lat_WGS84', 'Lon_WGS84'])[['Lat_WGS84', 'Lon_WGS84']].round(5).drop_duplicates().values
coords_all_m = df_stations.dropna(subset=['Lat_WGS84', 'Lon_WGS84'])[['Lat_WGS84', 'Lon_WGS84']].round(5).drop_duplicates().values

c_wat = compute_cov_stats(coords_water_m)
c_sed = compute_cov_stats(coords_sed_m)
c_all = compute_cov_stats(coords_all_m)

populations = [
    f'Surface Water\nMetals (N={len(coords_water_m)})',
    f'Bed Sediment\nMetals (N={len(coords_sed_m)})',
    f'All Compiled\nLiterature (N={len(coords_all_m)})'
]

cov_10km = [c_wat[1], c_sed[1], c_all[1]]
cov_25km = [c_wat[2], c_sed[2], c_all[2]]
cov_50km = [c_wat[3], c_sed[3], c_all[3]]

pd.DataFrame([
    {'Population': 'Surface Water Trace Metals', 'Unique_Coords': len(coords_water_m), 'Cov_5km_Pct': c_wat[0], 'Cov_10km_Pct': c_wat[1], 'Cov_25km_Pct': c_wat[2], 'Cov_50km_Pct': c_wat[3]},
    {'Population': 'Bed Sediment Trace Metals', 'Unique_Coords': len(coords_sed_m), 'Cov_5km_Pct': c_sed[0], 'Cov_10km_Pct': c_sed[1], 'Cov_25km_Pct': c_sed[2], 'Cov_50km_Pct': c_sed[3]},
    {'Population': 'All Compiled Literature', 'Unique_Coords': len(coords_all_m), 'Cov_5km_Pct': c_all[0], 'Cov_10km_Pct': c_all[1], 'Cov_25km_Pct': c_all[2], 'Cov_50km_Pct': c_all[3]},
]).to_csv(f"{OUT_DIR}/network_coverage_by_matrix.csv", index=False)

x = np.arange(len(populations))
width = 0.25

rects1 = ax2.bar(x - width, cov_10km, width, label='≤10 km (vertex-mean straight-line)', color=SEQ_BLUES_3[2], edgecolor='#1e293b', linewidth=0.8)
rects2 = ax2.bar(x, cov_25km, width, label='≤25 km (vertex-mean straight-line)', color=SEQ_BLUES_3[1], edgecolor='#1e293b', linewidth=0.8)
rects3 = ax2.bar(x + width, cov_50km, width, label='≤50 km (vertex-mean straight-line)', color=SEQ_BLUES_3[0], edgecolor='#1e293b', linewidth=0.8)

# Overlay GPS-only 25 km sensitivity diamonds from coverage_sensitivity.csv
gps_sens_path = f"{OUT_DIR}/coverage_sensitivity.csv"
if os.path.exists(gps_sens_path):
    df_cs = pd.read_csv(gps_sens_path)
    gps_vals = []
    for mat_key in ['water', 'sediment', 'stations']:
        row_g = df_cs[(df_cs['Matrix'] == mat_key) & (df_cs['Locations'] == 'GPS')]
        gps_vals.append(float(row_g['Vertex_mean_pct'].iloc[0]) if not row_g.empty else np.nan)
    ax2.scatter(x, gps_vals, marker='D', s=64, facecolor='white', edgecolor='#1e293b', linewidth=1.6, zorder=6,
                label='GPS-only at ≤25 km (excl. proxy coords)')
    for xi, gv in zip(x, gps_vals):
        if np.isfinite(gv):
            ax2.annotate(f"GPS:\n{gv:.1f}%", xy=(xi, gv), xytext=(0, -17), textcoords='offset points',
                         ha='center', va='top', fontsize=7.0, fontweight='bold', color='#0f172a',
                         bbox=dict(boxstyle='round,pad=0.12', fc='white', ec='none', alpha=0.80))

ax2.set_ylabel('Percentage of National Major River Network Covered (%)', fontsize=11, fontweight='bold')
ax2.set_title(f'(B) Comparative Major-Network Proximity Coverage\n(HydroSHEDS Major Rivers: {tot_major_reaches:,} Reaches, {tot_major_len:,.1f} km; Strahler ≥ 4, Q ≥ 50 m³/s)', fontsize=10.8, fontweight='bold')
ax2.set_xticks(x)
ax2.set_xticklabels(populations, fontsize=9.5, fontweight='bold')
ax2.set_ylim(0, 76)
ax2.axhline(50, color='gray', linestyle='--', linewidth=0.8, alpha=0.5)
ax2.grid(axis='y', linestyle='--', alpha=0.5)

def autolabel(rects):
    for rect in rects:
        h = rect.get_height()
        ax2.annotate(f"{h:.1f}%",
                    xy=(rect.get_x() + rect.get_width() / 2, h),
                    xytext=(0, 3), textcoords="offset points",
                    ha='center', va='bottom', fontsize=8.3, fontweight='bold')

autolabel(rects1)
autolabel(rects2)
autolabel(rects3)

unmon_wat_25 = round(100.0 - c_wat[2], 1)
unmon_all_25 = round(100.0 - c_all[2], 1)
ax2.text(1.92, 62.5, f"Unreported at ≤25 km:\nWater: {unmon_wat_25:.1f}%\nAll literature: {unmon_all_25:.1f}%",
         ha='center', va='bottom', fontsize=8.9, fontweight='bold', color='#0f172a',
         bbox=dict(boxstyle="round,pad=0.38", fc="#f1f5f9", ec="#475569", lw=1.1))

ax2.legend(loc='upper left', fontsize=8.3, frameon=True)

fig.text(
    0.74, -0.02,
    "Note: 21 water-metal + 48 sediment-metal coords share 13 overlapping pairs (56 union), "
    "plus 17 physchem-only coords (P16: 10, P26: 4, P07: 3) = 73 total unique pairs.",
    ha='center', va='top', fontsize=7.6, color='#475569', style='italic'
)

plt.tight_layout()
save_pub_fig(
    fig,
    f"{FIG_DIR}/fig3_evidence_map.png",
    mirror_pngs=[f"{OUT_DIR}/fig3_evidence_map.png"],
    dpi=300,
    bbox_inches='tight',
    also_pdf=True,
)
plt.close(fig)
print("Saved fig3_evidence_map.png (+ PDF & data/results mirror)")

print("\n" + "=" * 75)
print("PAPER 3 CRITICAL EVIDENCE SYNTHESIS PIPELINE COMPLETED SUCCESSFULLY!")
print("=" * 75)
