# Submission and Venue Guide: Eligible Active Manuscripts

This guide tracks the **four active, verified manuscript packages** derived from the Bangladesh River Heavy Metal Synthesis Repository (Papers 2, 3, 4, and 5) plus the Zenodo data deposit bundle. Legacy/redundant drafts (`archive/manuscripts/{paper_1_stoten,paper_6_soil_crop_bioaccumulation,conference_1_igarss,conference_2_water}`) have been **retired**.

> [!IMPORTANT]
> **Journal Screening Advisory:** *Science of The Total Environment* (STOTEN) and *Chemosphere* have been permanently removed from all target venue lists following Web of Science indexing actions (Chemosphere delisting; STOTEN On-Hold/delisting). Always verify active WoS/Scopus Q1 indexing and select **Subscription / Green Open Access ($0 APC)** unless APC funding is secured.

---

## 1. Active Manuscript Portfolio (Ranked by Readiness)

| Package | Priority | Primary Target Venue | Alternative Target Venues | Manuscript Files | High-Res Figures | Pre-Flight Gate |
|---|---|---|---|---|---|---|
| **Paper 3** | **#1 Flagship** | **Environmental Research** (Elsevier, Q1) | *Journal of Environmental Management*, *Science Progress* | [main.tex](../systematic_evidence_map/main.tex)<br>[main.pdf](../systematic_evidence_map/main.pdf)<br>[references.bib](../systematic_evidence_map/references.bib)<br>[cover_letter_env_res.md](../systematic_evidence_map/cover_letter_env_res.md) | [fig1_prisma.png](../systematic_evidence_map/fig1_prisma.png)<br>[fig2_quality_heatmap.png](../systematic_evidence_map/fig2_quality_heatmap.png)<br>[fig3_evidence_map.png](../systematic_evidence_map/fig3_evidence_map.png)<br>[fig_meta_regression_forest_plot.png](../systematic_evidence_map/fig_meta_regression_forest_plot.png) | Replace placeholder author/ORCID/institution metadata |
| **Paper 2** | **#2 Strong Primary** | **Environmental Pollution** (Elsevier, Q1) | *Environmental Monitoring and Assessment*, *Water Research* | [main.tex](../surface_water_synthesis/main.tex)<br>[main.pdf](../surface_water_synthesis/main.pdf)<br>[references.bib](../surface_water_synthesis/references.bib)<br>[results_macros.tex](../surface_water_synthesis/results_macros.tex)<br>[cover_letter_env_poll.md](../surface_water_synthesis/cover_letter_env_poll.md) | [graphical_abstract.png](../surface_water_synthesis/graphical_abstract.png)<br>[fig1_exceedance.png](../surface_water_synthesis/fig1_exceedance.png)<br>[fig2_dilution.png](../surface_water_synthesis/fig2_dilution.png)<br>[fig3_spatial_coverage_map.png](../surface_water_synthesis/fig3_spatial_coverage_map.png) | Replace placeholder author/ORCID/institution metadata |
| **Paper 5** | **#3 Consolidated ML** | **Journal of Hazardous Materials** (Elsevier, Q1) | *Journal of Environmental Management*, *Ecological Indicators* | [main.tex](../sediment_spatial_ml/main.tex)<br>[main.pdf](../sediment_spatial_ml/main.pdf)<br>[references.bib](../sediment_spatial_ml/references.bib)<br>[cover_letter_jhm.md](../sediment_spatial_ml/cover_letter_jhm.md) | [fig_cv_transferability.png](../sediment_spatial_ml/fig_cv_transferability.png)<br>[fig_shap_drivers.png](../sediment_spatial_ml/fig_shap_drivers.png)<br>[fig_aoa_coverage.png](../sediment_spatial_ml/fig_aoa_coverage.png) | Replace placeholder author/ORCID/institution metadata |
| **Paper 4** | **#4 Data Asset** | **Data in Brief** (Elsevier, $0 Subscription Option) | *Earth System Science Data* (COPERNICUS), *Scientific Data* ($2,690+ APC unless waivered) | [main.tex](../geospatial_data_descriptor/main.tex)<br>[main.pdf](../geospatial_data_descriptor/main.pdf)<br>[references.bib](../geospatial_data_descriptor/references.bib)<br>[cover_letter_data_in_brief.md](../geospatial_data_descriptor/cover_letter_data_in_brief.md) | [fig1_spatial_coverage.png](../geospatial_data_descriptor/fig1_spatial_coverage.png) | Replace author metadata & mint real Zenodo DOI (`zenodo_heavy_metal_database_v1.0.0.zip`) |

---

## 2. Target Venues & Submission Bundles

### 2.1 Paper 3 — *Environmental Research* (Lead Systematic Review & Meta-Regression)
- **Publishing Model:** Hybrid Open Access — select **Subscription Publishing ($0 APC)**.
- **Core Verified Scope:** PRISMA 2020 + 8-domain CEE appraisal across 28 primary PDF studies (557 records, 222 normalized `Station_UID`s, 89 HydroRIVERS-matched sites across 62 unique locations, mean UTM 45N snap `460.5 m`), 3-tier water phase stratification, High-Sens ($N=97$ Pb) vs. Flame-AAS audit, and Hartung-Knapp-Sidik-Jonkman meta-regression (`fig_sediment_meta_regression_forest.png`).
- **Submission Bundle:** `manuscripts/submissions/systematic_evidence_map_submission.zip`

### 2.2 Paper 2 — *Environmental Pollution* (Surface Water Compliance & Dilution Synthesis)
- **Publishing Model:** Hybrid Open Access — select **Subscription Publishing ($0 APC)**.
- **Core Verified Scope:** 16 surface water studies (268 water records: 162 trace element rows across 12 investigations + 106 bulk water-quality rows), WHO vs. Bangladesh ECR 1997/2023 regulatory discordance, 3-tier `Water_Phase_Class` analysis, HPI mathematical decoupling, seasonal dilution meta-analysis, and HydroRIVERS Dijkstra proximity/network deficit audit.
- **Submission Bundle:** `manuscripts/submissions/surface_water_synthesis_submission.zip`

### 2.3 Paper 5 — *Journal of Hazardous Materials* / *Journal of Environmental Management* (Consolidated Spatial ML)
- **Publishing Model:** Hybrid Open Access — select **Subscription Publishing ($0 APC)**.
- **Core Verified Scope:** Consolidates former Paper 1 + Paper 5 into a leak-free Bed-Sediment ML benchmark (6 target metals, 7 spatial/hydrological model families + tuned `CatBoost_Optuna`, LORO + LOSO validation across 492 benchmark combinations) contrasted directly against Primary Water non-transferability (`Water_MC_Risk_Suppressed = 1`, corrupted Hasi augmentation dropped), Meyer-Pebesma AOA (`31.15%` sediment vs. `0.23%` water), and within-AOA 10,000-iteration correlated Monte Carlo ecological risk (`RI` mean `463.25` vs. `535.25` unmasked).
- **Submission Bundle:** `manuscripts/submissions/sediment_spatial_ml_submission.zip`

### 2.4 Paper 4 — *Data in Brief* (Geospatial Relational Database Descriptor)
- **Publishing Model:** Choose **Subscription Publishing ($0 APC)** or apply for institutional waiver if pursuing *Scientific Data*.
- **Core Verified Scope:** Full SQLite (`heavy_metal.db`, 8 tables, 2 views), CSV, Parquet, and GeoPackage descriptor for 557 assays, 222 stations (89 georeferenced / 62 unique coords / 133 descriptive), transparent single-curator provenance + automated `unittest` integrity verification, and matched High-Sens ($N=97$) vs. Flame-AAS validation.
- **Submission Bundle:** `manuscripts/submissions/geospatial_data_descriptor_submission.zip` & `manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip`.

---

## 3. Retired / Consolidated Archives (Do Not Submit)

| Legacy Directory | Disposition | Reason |
|---|---|---|
| `archive/manuscripts/paper_1_stoten/` | `[RETIRED]` | Consolidated into `manuscripts/sediment_spatial_ml`; targeted STOTEN (On-Hold/delisted). |
| `archive/manuscripts/paper_6_soil_crop_bioaccumulation/` | `[RETIRED]` | Secondary single-paper Hasi 2025 re-analysis with source unit-conversion corruption. |
| `archive/manuscripts/conference_1_igarss/` | `[RETIRED]` | Redundant conference derivative of `paper_1_stoten` / `manuscripts/sediment_spatial_ml`. |
| `archive/manuscripts/conference_2_water/` | `[RETIRED]` | Redundant conference derivative of `manuscripts/surface_water_synthesis`. |

---

## 4. Mandatory Pre-Flight Submission Checklist
1. **Replace Author & Institution Placeholders:** Replace `Author One`, `Author Two`, `Author Three`, `University Name`, `Technical University`, `author.one@university.edu`, and empty ORCID fields in `.zenodo.json` and active `main.tex` + `cover_letter_*.md` files.
2. **Mint Real Zenodo DOI:** Upload `manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip` to Zenodo Sandbox/Production and insert the minted DOI into `manuscripts/geospatial_data_descriptor/main.tex` and `cover_letter_data_in_brief.md` before Paper 4 submission.
3. **Verify Co-Authorship & Independent Second Reviewer (Recommended for Paper 3):** Add an independent second reviewer concordance check to `study_extraction_evidence.csv` (`Verification_Status`) prior to *Environmental Research* / *Environmental Pollution* submission if co-author manpower is available; otherwise disclose single-curator + automated audit transparently (already accurately stated in Manuscripts 2, 3, and 4).
