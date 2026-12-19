# Submission and Venue Guide: Eligible Active Manuscripts (3-Paper Consolidated Portfolio)

> [!CAUTION]
> **RELEASE HOLD:** Do **not** submit any package or deposit to Zenodo until Phase 1 human verification completes ([PHASE_1_AUTHOR_TASKS.md](../../docs/PHASE_1_AUTHOR_TASKS.md) and [REVIEW_STATUS.md](../../docs/audits/REVIEW_STATUS.md)).

This guide tracks the **three active, non-overlapping manuscript packages** derived from the Bangladesh River Heavy Metal Synthesis Repository plus the Zenodo dataset archive. Following audit consolidation to eliminate inter-paper overlap ("salami slicing"), `surface_water_synthesis` has been merged into the Flagship manuscript (`systematic_evidence_map`) and moved into `archive/manuscripts/` alongside legacy drafts.

> [!IMPORTANT]
> **Journal & APC Advisory:** *Science of The Total Environment* (STOTEN) and *Chemosphere* remain permanently barred. *Environmental Research* and *Journal of Hazardous Materials* allow **Subscription / Green Open Access ($0 APC)**. *Data in Brief* is **100% Gold Open Access** (mandatory Elsevier Word template; **100% Research4Life Group A waiver** applies only while all co-author affiliations remain exclusively in Bangladesh).

---

## 1. Active Manuscript Portfolio (Sequential Submission Order)

| Package | Submission Order | Primary Target Venue | Sequential Fallback | Manuscript Files | High-Res Figures | Pre-Flight Gate |
|---|---|---|---|---|---|---|
| **Flagship (Fixed-Corpus Evidence Map & Water Synthesis)** | **#1** | **Environmental Research** (Elsevier, Q1, `$0` Subscription) | *Environmental Pollution* -> *J. Env. Manage.* | [main.tex](../systematic_evidence_map/main.tex)<br>[main.pdf](../systematic_evidence_map/main.pdf)<br>[supplement.tex](../systematic_evidence_map/supplement.tex)<br>[results_macros.tex](../systematic_evidence_map/results_macros.tex)<br>[references.bib](../systematic_evidence_map/references.bib)<br>[cover_letter_env_res.md](../systematic_evidence_map/cover_letter_env_res.md) | [fig2_quality_heatmap.png](../systematic_evidence_map/fig2_quality_heatmap.png)<br>[fig3_evidence_map.png](../systematic_evidence_map/fig3_evidence_map.png)<br>[fig_meta_regression_forest_plot.png](../systematic_evidence_map/fig_meta_regression_forest_plot.png) | Issues `#2` (blind 2nd extraction), `#3` (ECR 2023 Gazette), `#4` (rights & 4 real authors) |
| **Paper 4 (Data Descriptor)** | **#2** *(after Zenodo DOI)* | **Data in Brief** (Elsevier, Gold OA — Group A Waiver) | Cite live Zenodo DOI directly if waiver rejected | [main.tex](../geospatial_data_descriptor/main.tex)<br>[main.pdf](../geospatial_data_descriptor/main.pdf)<br>[main.docx](../geospatial_data_descriptor/main.docx) *(working export)*<br>[references.bib](../geospatial_data_descriptor/references.bib)<br>[cover_letter_data_in_brief.md](../geospatial_data_descriptor/cover_letter_data_in_brief.md) | [fig1_spatial_coverage.png](../geospatial_data_descriptor/fig1_spatial_coverage.png) | Paste into Elsevier mandatory *Data in Brief* Word template (`Specifications Table`, `Value of the Data`, etc.), Issues `#2`, `#4`, & live Zenodo DOI |
| **Paper 5 (Spatial ML Transferability)** | **#3** | **Journal of Hazardous Materials** (Elsevier, Q1, `$0` Subscription) | *J. Env. Manage.* -> *Ecological Indicators* | [main.tex](../sediment_spatial_ml/main.tex)<br>[main.pdf](../sediment_spatial_ml/main.pdf)<br>[results_macros.tex](../sediment_spatial_ml/results_macros.tex)<br>[references.bib](../sediment_spatial_ml/references.bib)<br>[cover_letter_jhm.md](../sediment_spatial_ml/cover_letter_jhm.md) | [fig_cv_transferability.png](../sediment_spatial_ml/fig_cv_transferability.png)<br>[fig_shap_drivers.png](../sediment_spatial_ml/fig_shap_drivers.png)<br>[fig_aoa_coverage.png](../sediment_spatial_ml/fig_aoa_coverage.png) | Issues `#2`, `#4`, 4 real authors, CRediT, AI disclosure, clean-room clone rerun |

---

## 2. Retired Archives (`archive/manuscripts/`, Never Submitted Elsewhere)
- `archive/manuscripts/surface_water_synthesis/` — `[RETIRED]` Merged into Flagship (`systematic_evidence_map`).
- `archive/manuscripts/paper_1_stoten/` — `[RETIRED]` Merged into `sediment_spatial_ml`; STOTEN barred.
- `archive/manuscripts/paper_6_soil_crop_bioaccumulation/` — `[RETIRED]` Corrupted single-paper secondary compilation.
- `archive/manuscripts/conference_1_igarss/` & `conference_2_water/` — `[RETIRED]` Unsubmitted redundant conference derivatives.
