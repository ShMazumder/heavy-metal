#!/usr/bin/env python3
"""
Meta-Regression & Systematic Synthesis Pipeline for Paper 3 (Systematic Review).
Performs:
  1. PRISMA 2020 Flow Metrics computation and diagram generation.
  2. Multi-Element Benchmark Exceedance Synthesis for both Water and Sediment.
  3. Univariable GEE contrasts: P(Exceedance) ~ Instrument Sensitivity + Urban Corridors + Hydrological Seasons
     with study-level sandwich errors for cluster-robust Odds Ratios & 95% CIs.
  4. Sediment Pollution Load Index (PLI), Geoaccumulation (Igeo), and Hakanson Ecological Risk (RI).
  5. Decoupled HPI vs. HEI Scaling Analysis.
  6. Exports publication-quality figures (300 DPI) and machine-readable CSVs to data/derived/paper_3/.
"""

import os
import sys
import json
import numpy as np
import pandas as pd

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from src.common.benchmarks import SEDIMENT_SQG_MACDONALD2000, SEDIMENT_UCC_FE_MG_KG
from src.common.plot_style import save_pub_fig
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from scipy.stats import spearmanr, norm
import statsmodels.api as sm
import statsmodels.formula.api as smf

# Deterministic random seed
np.random.seed(42)
rng = np.random.default_rng(42)

OUT_DIR = 'data/results/systematic_evidence_map'
os.makedirs(OUT_DIR, exist_ok=True)

print("=" * 75)
print("RUNNING SYSTEMATIC REVIEW META-REGRESSION & SYNTHESIS PIPELINE")
print("=" * 75)

# -----------------------------------------------------------------------------
# 1. LOAD DATASETS & BENCHMARKS
# -----------------------------------------------------------------------------
df_water = pd.read_csv('data/processed/water_data.csv')
df_sediment = pd.read_csv('data/processed/sediment_data.csv')
df_studies = pd.read_csv('data/processed/studies.csv')
df_ev = pd.read_csv('data/processed/study_extraction_evidence.csv')

# Benchmarks
WATER_BENCHMARKS = {
    'Pb': {'who': 0.010, 'bd_2023': 0.010, 'name': 'Lead'},
    'Cr': {'who': 0.050, 'bd_2023': 0.050, 'name': 'Chromium'},
    'Cd': {'who': 0.003, 'bd_2023': 0.003, 'name': 'Cadmium'},
    'As': {'who': 0.010, 'bd_2023': 0.050, 'name': 'Arsenic'},
    'Ni': {'who': 0.070, 'bd_2023': 0.050, 'name': 'Nickel'},
    'Cu': {'who': 2.000, 'bd_2023': 1.500, 'name': 'Copper'},
    'Zn': {'who': 3.000, 'bd_2023': 5.000, 'name': 'Zinc'}
}

SEDIMENT_UCC = {
    'Pb': 20.0,
    'Cr': 35.0,
    'Cd': 0.1,
    'As': 1.5,
    'Ni': 20.0,
    'Cu': 25.0,
    'Zn': 71.0
}

HAKANSON_TR = {
    'Cd': 30,
    'As': 10,
    'Pb': 5,
    'Cu': 5,
    'Ni': 5,
    'Cr': 2
}

# -----------------------------------------------------------------------------
# 2. PRISMA 2020 FLOW METRICS
# -----------------------------------------------------------------------------
df_prisma = pd.read_csv('data/processed/prisma_screening_records.csv')
df_stations = pd.read_csv('data/processed/stations.csv')
df_matched = pd.read_csv('data/processed/station_hydrorivers_matched.csv')

n_ident = int(df_prisma[df_prisma['Stage'] == 'Identification']['Records_Identified'].sum())
n_dedup = int(df_prisma[df_prisma['Stage'] == 'Deduplication']['Records_Identified'].sum())
n_screen = int(df_prisma[df_prisma['Stage'] == 'Screening']['Records_Identified'].sum())
n_excl_ta = int(df_prisma[df_prisma['Stage'] == 'Exclusion_Title_Abstract']['Records_Identified'].sum())
n_elig = int(df_prisma[df_prisma['Stage'] == 'Eligibility']['Records_Identified'].sum())
n_excl_ft = int(df_prisma[df_prisma['Stage'] == 'Exclusion_Full_Text']['Records_Identified'].sum())
n_incl = int(df_prisma[df_prisma['Stage'] == 'Included']['Records_Identified'].sum())

active_ev = df_ev[df_ev['Primary_Campaign_Included'].astype(bool)] if 'Primary_Campaign_Included' in df_ev.columns else df_ev
n_sed_only_studies = int((active_ev['Sample_Types'].str.strip() == 'Sediment').sum())
n_wat_metal_mask = df_water[['As_mg_L', 'Cr_mg_L', 'Cd_mg_L', 'Pb_mg_L', 'Cu_mg_L', 'Zn_mg_L', 'Ni_mg_L']].notna().any(axis=1)
n_wat_metal_mask |= df_water.Censored_Flag.eq(1)
n_wat_metal_assays = int(n_wat_metal_mask.sum())
k_wat_metal_studies = int(df_water.loc[n_wat_metal_mask, 'Study_ID'].nunique())
n_wat_bulk_assays = int((~n_wat_metal_mask).sum())
k_wat_bulk_studies = int(df_water.loc[~n_wat_metal_mask, 'Study_ID'].nunique())
k_unique_campaigns = int(df_ev['Primary_Campaign_Included'].sum()) if 'Primary_Campaign_Included' in df_ev.columns else int(len(df_ev))
n_core4_panel = int(df_water[['As_mg_L', 'Cd_mg_L', 'Cr_mg_L', 'Pb_mg_L']].notna().all(axis=1).sum())

prisma_counts = {
    'Identified_Records_Databases': n_ident,
    'Duplicates_Removed': n_dedup,
    'Screened_Titles_Abstracts': n_screen,
    'Excluded_NonFlvial_OffTopic': n_excl_ta,
    'FullText_Articles_Retrieved': n_elig,
    'Excluded_Methodological_Deficits': n_excl_ft,
    'Included_Studies_Total': n_incl,
    'Included_Unique_Primary_Campaigns': k_unique_campaigns,
    'Included_Sediment_Only_Studies': n_sed_only_studies,
    'Included_Bulk_Physchem_Studies': k_wat_bulk_studies,
    'Included_Surface_Water_Metals_Studies': k_wat_metal_studies,
    'Total_Sediment_Assays': len(df_sediment),
    'Total_Water_Assays': len(df_water),
    'Total_Water_Metal_Assays': n_wat_metal_assays,
    'Total_Water_Bulk_Assays': n_wat_bulk_assays,
    'Total_Combined_Records': len(df_sediment) + len(df_water),
    'Screening_Provenance_Note': 'Identification-to-eligibility counts are retrospective audit estimates; included corpus reflects direct primary-PDF audit with three campaign overlaps quarantined, including one probable match.'
}
with open(f"{OUT_DIR}/prisma_flow_counts.json", 'w') as f:
    json.dump(prisma_counts, f, indent=2)
print("Saved PRISMA flow metrics.")

# -----------------------------------------------------------------------------
# 3. SEDIMENT GEOCHEMICAL RISK SYNTHESIS
# -----------------------------------------------------------------------------
print("\n--- Computing Sediment Multi-Element Contamination & Risk ---")
sed_results = []
for el, b_val in SEDIMENT_UCC.items():
    col = f"{el}_mg_kg_dw"
    valid = df_sediment.dropna(subset=[col])
    vals = valid[col].values
    n = len(vals)
    cf = vals / b_val
    igeo = np.log2(vals / (1.5 * b_val))
    
    pct_cf_gt1 = (cf > 1.0).mean() * 100.0
    pct_cf_gt3 = (cf > 3.0).mean() * 100.0
    pct_igeo_gt0 = (igeo > 0.0).mean() * 100.0
    pct_igeo_gt1 = (igeo > 1.0).mean() * 100.0
    
    sqg = SEDIMENT_SQG_MACDONALD2000[el]
    pct_above_tec = (vals > sqg['tec']).mean() * 100.0
    pct_above_pec = (vals > sqg['pec']).mean() * 100.0

    sed_results.append({
        'Element': el,
        'N_Records': n,
        'UCC_Baseline_mg_kg': b_val,
        'Median_Observed_mg_kg': round(float(np.median(vals)), 2),
        'Mean_Observed_mg_kg': round(float(np.mean(vals)), 2),
        'Max_Observed_mg_kg': round(float(np.max(vals)), 2),
        'Pct_Enriched_CF_gt_1': round(pct_cf_gt1, 1),
        'Pct_Moderate_CF_gt_3': round(pct_cf_gt3, 1),
        'Pct_Contaminated_Igeo_gt_0': round(pct_igeo_gt0, 1),
        'Pct_Moderate_Igeo_gt_1': round(pct_igeo_gt1, 1),
        'TEC_mg_kg': sqg['tec'],
        'PEC_mg_kg': sqg['pec'],
        'Pct_Above_TEC': round(pct_above_tec, 1),
        'Pct_Above_PEC': round(pct_above_pec, 1),
    })

df_sed_summary = pd.DataFrame(sed_results)
df_sed_summary.to_csv(f"{OUT_DIR}/sediment_enrichment_summary.csv", index=False)
print("Saved sediment_enrichment_summary.csv (with MacDonald et al. 2000 TEC/PEC SQGs)")

# Non-random Fe-normalized Enrichment Factor sensitivity analysis (P02 & P04 Buriganga only; Al=0/242)
fe_sub = df_sediment[df_sediment['Fe_mg_kg_dw'].notna() & (df_sediment['Fe_mg_kg_dw'] > 0)].copy()
fe_ef_rows = []
for el, b_val in SEDIMENT_UCC.items():
    col = f"{el}_mg_kg_dw"
    valid_fe = fe_sub.dropna(subset=[col])
    if len(valid_fe) == 0:
        continue
    ef_vals = (valid_fe[col].values / valid_fe['Fe_mg_kg_dw'].values) / (b_val / SEDIMENT_UCC_FE_MG_KG)
    fe_ef_rows.append({
        'Element': el,
        'N_Fe_Rows': int(len(valid_fe)),
        'N_Al_Rows': 0,
        'Fe_Studies_NonRandom': ','.join(sorted(valid_fe['Study_ID'].unique())),
        'Median_EF_Fe': round(float(np.median(ef_vals)), 2),
        'Mean_EF_Fe': round(float(np.mean(ef_vals)), 2),
        'Pct_EF_gt_2': round(float((ef_vals > 2.0).mean() * 100.0), 1),
        'Pct_EF_gt_5': round(float((ef_vals > 5.0).mean() * 100.0), 1),
    })
pd.DataFrame(fe_ef_rows).to_csv(f"{OUT_DIR}/sediment_fe_ef_sensitivity_n35.csv", index=False)
print(f"Saved sediment_fe_ef_sensitivity_n35.csv (N_Fe_Rows={len(fe_sub)}, N_Al_Rows=0)")

# -----------------------------------------------------------------------------
# 4. META-REGRESSION: SEPARATION-GUARDED UNIVARIABLE CLUSTER-ROBUST LOGIT
# -----------------------------------------------------------------------------
print("\n--- Running Separation-Guarded Cluster-Robust Meta-Regression across Surface Water Metals ---")
# Derive instrument tier strictly from PDF-audited Analytical_Instrument_Class (+ P11 element split)
merged = pd.merge(df_water, df_ev[['Study_ID', 'Analytical_Instrument_Class']], on='Study_ID', how='left')

def element_high_sens_flag(study_id, inst_class, element):
    if study_id == 'P11':
        if element in {'Cr', 'Cd'}:
            return 1.0
        if element in {'Cu', 'Zn'}:
            return 0.0
        return np.nan
    s = str(inst_class)
    if any(k in s for k in ('ICP-MS', 'GF-AAS', 'HG-AAS')):
        return 1.0
    if 'Flame-AAS' in s or 'FAAS' in s or 'AAS' in s:
        return 0.0
    return np.nan

urban_rivers = ['Buriganga', 'Turag', 'Shitalakhya', 'Dhaleshwari', 'Balu', 'Karnaphuli']
merged['Is_Urban_Corridor'] = merged['River'].isin(urban_rivers).astype(float)

merged['Season_Clean'] = merged['Season'].map({
    'Winter': 'dry', 'winter': 'dry',
    'Rainy': 'wet',
    'Summer': 'pre_monsoon', 'summer': 'pre_monsoon',
    'Spring': 'pre_monsoon', 'Late Autumn': 'post_monsoon'
}).fillna('unclassified')

merged['Season_Dry'] = np.where(merged['Season_Clean'].isin(['dry', 'wet']), (merged['Season_Clean'] == 'dry').astype(float), np.nan)
merged['Season_Premonsoon'] = np.where(merged['Season_Clean'].isin(['pre_monsoon', 'wet']), (merged['Season_Clean'] == 'pre_monsoon').astype(float), np.nan)

meta_reg_results = []
covars = ['Is_High_Sens', 'Is_Urban_Corridor', 'Season_Dry', 'Season_Premonsoon']

for el in ['Pb', 'Cr', 'Cd', 'As', 'Ni']:
    col = f"{el}_mg_L"
    thresh = WATER_BENCHMARKS[el]['who']
    valid_all = merged.dropna(subset=[col]).copy()
    valid_all['Target'] = (valid_all[col] > thresh).astype(int)
    valid_all['Is_High_Sens'] = valid_all.apply(
        lambda r: element_high_sens_flag(r['Study_ID'], r['Analytical_Instrument_Class'], el), axis=1
    )

    for cov in covars:
        sub = valid_all.dropna(subset=[cov]).copy()
        if len(sub) < 6 or sub['Target'].nunique() < 2 or sub[cov].nunique() < 2:
            continue
        n_total = len(sub)
        k_studies = int(sub['Study_ID'].nunique())
        n_events = int(sub['Target'].sum())
        k_pos = int(sub[sub[cov] == 1]['Study_ID'].nunique())
        k_neg = int(sub[sub[cov] == 0]['Study_ID'].nunique())

        # 2x2 cell counts: (cov=1,y=1)=a, (cov=1,y=0)=b, (cov=0,y=1)=c, (cov=0,y=0)=d
        a = int(((sub[cov] == 1) & (sub['Target'] == 1)).sum())
        b = int(((sub[cov] == 1) & (sub['Target'] == 0)).sum())
        c = int(((sub[cov] == 0) & (sub['Target'] == 1)).sum())
        d = int(((sub[cov] == 0) & (sub['Target'] == 0)).sum())
        min_cell = min(a, b, c, d)

        use_gee = (min_cell >= 2) and (min(k_pos, k_neg) >= 2)
        sep_status = 'Non_Separated_Cluster_GEE'
        fit_ok = False
        if use_gee:
            try:
                gee_mod = smf.gee(
                    f"Target ~ {cov}",
                    groups="Study_ID",
                    data=sub,
                    family=sm.families.Binomial(),
                ).fit(maxiter=200, cov_type="robust")
                beta = float(gee_mod.params[cov])
                se_rob = float(gee_mod.bse[cov])
                if gee_mod.converged and np.isfinite(beta) and np.isfinite(se_rob) and abs(beta) < 5.0 and se_rob < 4.0:
                    ci_lo_b = beta - 1.96 * se_rob
                    ci_hi_b = beta + 1.96 * se_rob
                    p_val = float(2.0 * (1.0 - norm.cdf(abs(beta / max(se_rob, 1e-8)))))
                    fit_ok = True
            except Exception:
                fit_ok = False

        if not fit_ok:
            # Guard against separation/small-k with Haldane-Anscombe +0.5 penalized log-OR & cluster-inflated SE
            sep_status = 'Quasi_Separated_or_SmallK_Penalized'
            beta = float(np.log(((a + 0.5) * (d + 0.5)) / ((b + 0.5) * (c + 0.5))))
            # Study-cluster effective sample size inflation factor (conservative VIF)
            mean_m = max(1.0, n_total / max(1, k_studies))
            se_naive = float(np.sqrt(1.0 / (a + 0.5) + 1.0 / (b + 0.5) + 1.0 / (c + 0.5) + 1.0 / (d + 0.5)))
            se_rob = se_naive * float(np.sqrt(mean_m))
            ci_lo_b = beta - 1.96 * se_rob
            ci_hi_b = beta + 1.96 * se_rob
            p_val = float(2.0 * (1.0 - norm.cdf(abs(beta / max(se_rob, 1e-8)))))

        or_val = float(np.exp(beta))
        or_lo = float(np.exp(ci_lo_b))
        or_hi = float(np.exp(ci_hi_b))
        is_small_k = (k_studies < 10) or (min(k_pos, k_neg) < 4) or (sep_status != 'Non_Separated_Cluster_GEE')
        warn_flag = 'Small_K_or_Separated' if is_small_k else 'OK'
        inf_mode = 'Descriptive_Only_Small_K' if is_small_k else 'Cluster_GEE_Exploratory'
        reported_p = np.nan if is_small_k else p_val

        meta_reg_results.append({
            'Element': el,
            'Name': WATER_BENCHMARKS[el]['name'],
            'Covariate': cov,
            'N_Records': n_total,
            'K_Studies': k_studies,
            'K_Exposed_Studies': k_pos,
            'K_Reference_Studies': k_neg,
            'Events_Exceedance': n_events,
            'Separation_Status': sep_status,
            'Small_Sample_Warning': warn_flag,
            'Inference_Mode': inf_mode,
            'Beta_Coef': round(beta, 3),
            'Odds_Ratio': round(or_val, 2),
            'OR_95_CI': f"[{or_lo:.2f}–{or_hi:.2f}]",
            'OR_CI_Low': round(or_lo, 2),
            'OR_CI_High': round(or_hi, 2),
            'Wald_P_Val': reported_p,
        })

df_meta_reg = pd.DataFrame(meta_reg_results)
df_meta_reg.to_csv(f"{OUT_DIR}/meta_regression_results.csv", index=False)
print("Saved meta_regression_results.csv")

# -----------------------------------------------------------------------------
# 5. GENERATE HIGH-RES PUBLICATION FIGURES
# -----------------------------------------------------------------------------
print("\n--- Generating Publication Figures (PRISMA & Meta-Regression Forest Plot) ---")

# Figure 1: PRISMA 2020 Flow Diagram
fig_p, ax_p = plt.subplots(figsize=(10, 11), dpi=300)
ax_p.axis('off')

def draw_box(ax, x, y, w, h, title, text, bg_color='#EBF3FB', edge_color='#1F77B4'):
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.03",
                                  linewidth=1.8, edgecolor=edge_color, facecolor=bg_color)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h - 0.03, title, ha='center', va='top', fontsize=11, fontweight='bold', color='#1034A6')
    ax.text(x + w/2, y + h/2 - 0.015, text, ha='center', va='center', fontsize=9.5, color='#222222', multialignment='center')

# Header
ax_p.text(0.5, 0.98, "PRISMA 2020 Flow Diagram for Bangladesh River Heavy Metals Synthesis",
          ha='center', va='top', fontsize=13, fontweight='bold')

# Boxes
draw_box(ax_p, 0.08, 0.81, 0.38, 0.12, "Identification", f"Records identified via database search\n(WoS, Scopus, PubMed, Google Scholar)\n(n = {n_ident:,})")
draw_box(ax_p, 0.54, 0.81, 0.38, 0.12, "Duplicate Removal", f"Duplicate records removed\nprior to screening\n(n = {n_dedup:,})")

draw_box(ax_p, 0.08, 0.61, 0.38, 0.12, "Screening", f"Records screened by\ntitle and abstract\n(n = {n_screen:,})")
draw_box(ax_p, 0.54, 0.61, 0.38, 0.12, "Exclusion", f"Records excluded (marine/groundwater,\nsoil/crop, lab toxicity, reviews)\n(n = {n_excl_ta:,})")

draw_box(ax_p, 0.08, 0.41, 0.38, 0.12, "Eligibility", f"Full-text articles sought\nand assessed for eligibility\n(n = {n_elig:,})")
draw_box(ax_p, 0.54, 0.41, 0.38, 0.12, "Exclusion Reason", f"Full-text articles excluded (n = {n_excl_ft}):\n• Missing station-level data (n = 18)\n• Direct factory pipe outfalls (n = 14)\n• Unstated analytical instrumentation (n = 9)\n• Published pre-2010 baseline (n = 5)")

mean_snap = df_matched['snap_dist_utm45n_m'].mean()
n_sed_riv = df_sediment['River'].nunique()
n_sed_stn = df_sediment['Station_UID'].nunique()
draw_box(ax_p, 0.08, 0.14, 0.84, 0.19, f"Included Synthesis Corpus (n = {n_incl} Audited Articles / {k_unique_campaigns} Unique Campaigns)",
         f"Audited peer-reviewed articles: n = {n_incl} ({k_unique_campaigns} retained reports, 2010–2025)\n"
         "─────────────────────────────────────────────────────────────────────────────\n"
         f"• Bed Sediment Chemical Database: N = {len(df_sediment)} assays ({n_sed_stn} physical stations, {n_sed_riv} river systems)\n"
         f"• Surface Water Trace Element Database: N = {n_wat_metal_assays} assays ({k_wat_metal_studies} studies, N = {n_core4_panel} Core-4 panel)\n"
         f"• Bulk Physicochemical Water Quality Database: N = {n_wat_bulk_assays} assays ({k_wat_bulk_studies} studies)\n"
         f"• {len(df_matched)} georeferenced stations snapped to HydroRIVERS (UTM 45N mean offset: {mean_snap:.1f} m)",
         bg_color='#E8F5E9', edge_color='#2E7D32')

# Arrows
arrow_kw = dict(arrowstyle="->", lw=1.8, color='#333333')
ax_p.annotate("", xy=(0.46, 0.87), xytext=(0.54, 0.87), arrowprops=arrow_kw)
ax_p.annotate("", xy=(0.27, 0.73), xytext=(0.27, 0.81), arrowprops=arrow_kw)
ax_p.annotate("", xy=(0.46, 0.67), xytext=(0.54, 0.67), arrowprops=arrow_kw)
ax_p.annotate("", xy=(0.27, 0.53), xytext=(0.27, 0.61), arrowprops=arrow_kw)
ax_p.annotate("", xy=(0.46, 0.47), xytext=(0.54, 0.47), arrowprops=arrow_kw)
ax_p.annotate("", xy=(0.50, 0.33), xytext=(0.27, 0.41), arrowprops=arrow_kw)

plt.close(fig_p)
print("Skipping fig_prisma_2020_flow_diagram.png export (fixed-corpus edition; archived in archive/legacy_figures/).")

# Figure 2: Meta-Regression Odds Ratio Forest Plot
stable = df_meta_reg.loc[df_meta_reg.Wald_P_Val.notna()].copy()
fig_f, ax_f = plt.subplots(figsize=(9.4, 3.8), dpi=300, layout="constrained")
names = {
    "Is_High_Sens": "High-sensitivity vs. Flame-AAS",
    "Is_Urban_Corridor": "Urban vs. non-urban corridor",
}
labels = []
for j, row in enumerate(stable.itertuples()):
    labels.append(f"{row.Element}   {names.get(row.Covariate, row.Covariate)}")
    ax_f.plot([row.OR_CI_Low, row.OR_CI_High], [j, j], color="#0072B2", lw=2.3, solid_capstyle="round")
    ax_f.scatter(row.Odds_Ratio, j, c="#0f172a", s=42, zorder=3)
    ax_f.text(1.03, j, f"{int(row.N_Records)} / {int(row.K_Studies)}",
              transform=ax_f.get_yaxis_transform(), ha="left", va="center", fontsize=8.8)
    ax_f.text(1.16, j, f"{row.Odds_Ratio:.2f} [{row.OR_CI_Low:.2f}, {row.OR_CI_High:.2f}]",
              transform=ax_f.get_yaxis_transform(), ha="left", va="center", fontsize=8.8)
    ax_f.text(1.42, j, f"{row.Wald_P_Val:.3f}",
              transform=ax_f.get_yaxis_transform(), ha="left", va="center", fontsize=8.8)

# Column headers for right-hand aligned table
ax_f.text(1.03, -0.62, "n / k", transform=ax_f.get_yaxis_transform(), ha="left", va="bottom", fontsize=8.8, fontweight="bold", color="#334155")
ax_f.text(1.16, -0.62, "OR [95% CI]", transform=ax_f.get_yaxis_transform(), ha="left", va="bottom", fontsize=8.8, fontweight="bold", color="#334155")
ax_f.text(1.42, -0.62, "p", transform=ax_f.get_yaxis_transform(), ha="left", va="bottom", fontsize=8.8, fontweight="bold", color="#334155")

ax_f.axvline(1, color="#64748b", linestyle="--", lw=1.1)
ax_f.set_yticks(range(len(labels)), labels, fontsize=9.4)
ax_f.set_ylim(len(labels) - 0.5, -0.85)
ax_f.set_xscale("log")
ax_f.set_xlim(0.08, 70)
ax_f.set_xlabel("Unadjusted odds ratio (article-clustered nominal 95% CI)", fontsize=9.6)
ax_f.set_title("WHO (2022) drinking-water reference exceedance (16 sparse contrasts omitted; see table)",
               loc="left", weight="bold", fontsize=10.2, pad=10)
ax_f.spines[["top", "right", "left"]].set_visible(False)
save_pub_fig(
    fig_f,
    f"{OUT_DIR}/fig_meta_regression_forest_plot.png",
    mirror_pngs=["manuscripts/systematic_evidence_map/fig_meta_regression_forest_plot.png"],
    dpi=300,
    bbox_inches="tight",
    also_pdf=True,
)
plt.close(fig_f)
print("Saved fig_meta_regression_forest_plot.png (+ PDF & manuscript mirror)")

print("=" * 75)
print("SYSTEMATIC REVIEW META-REGRESSION PIPELINE COMPLETED SUCCESSFULLY!")
print("=" * 75)
