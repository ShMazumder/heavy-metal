# Brutal Forensic Audit, Comparative Literature Study, Candidate Eligibility Ranking & Publication Roadmap

**Repository:** `ShMazumder/heavy-metal` (Commit audited: `4ded1eb`)  
**Audit Date:** 2026-12-14  
**Scope:** Full-repository verification of source PDFs (`P01`–`P28`), processed SQLite/CSV/Parquet datasets, modeling & synthesis scripts, all 8 compiled manuscripts (`paper_1`–`paper_6`, `conference_1`–`conference_2`), BibTeX databases, external literature syntheses (`literatures/`), and live web/Google Scholar/Scopus/Clarivate indexing checks.

---

## Executive Verdict: Not Submission-Ready

Despite extensive refactoring up to commit `4ded1eb` and `12/12` passing unit checks (`python -m unittest discover -s tests -v`), **zero manuscripts or frozen ZIP bundles in `manuscripts/submissions/` are ready for journal submission**. Existing unit tests in `tests/test_repository_integrity.py` and `tests/test_prediction_model.py` validate table cardinalities, BibTeX key matching, and helper math, but do not check primary-PDF fidelity, cross-validation validity, unit consistency, citation accuracy, or journal indexing status.

---

## 1. Repository-Wide Forensic Defects (Verified Against Source Files & PDFs)

### 1.1 Target-Journal Indexing Catastrophe
- **Web of Science / Clarivate Status Check:**
  - ***Science of The Total Environment* (STOTEN):** Placed "On Hold" by Clarivate in October 2024 and **officially delisted from the Web of Science Core Collection in November 2025** (no active Clarivate Journal Impact Factor).
  - ***Chemosphere*:** Officially **delisted from Web of Science Core Collection in December 2024**.
  - ***Environmental Pollution***, ***Environmental Research***, ***Journal of Hazardous Materials***, and ***Journal of Environmental Management*:** Remain **active** in Web of Science SCIE.
- **Repository Impact:**
  - `manuscripts/paper_1_stoten/main.tex` and `manuscripts/paper_6_soil_crop_bioaccumulation/main.tex` both still target `\journal{Science of The Total Environment}`.
  - `manuscripts/shared/submission_and_venue_guide.md` still markets STOTEN as IF 9.8 / Q1 and recommends *Chemosphere* as a fallback for Paper 5.

### 1.2 Primary-PDF vs. Database Contradictions (`P04`, `P08`, `P14`, `P18`, `P20`, `P22`, `P23`, `P27`, `P28`)
Direct text extraction from `data/raw/source_pdfs/P01.pdf`–`P28.pdf` exposes critical misclassifications across `data/processed/studies.csv`, `data/processed/study_extraction_evidence.csv`, `data/processed/stations.csv`, and downstream scripts:

1. **P22 vs. P23 Swap & ICP-MS Misclassification:**
   - `data/raw/source_pdfs/P22.pdf` (*Islam, 2021*, Korotoa River, 20 heavy-metal water records) explicitly used **0.45 µm cellulose nitrate filtration** and **ICP-MS (Agilent 7700)**.
   - However, `data/processed/studies.csv` leaves `P22`'s `Detection_Method` blank (`NaN`), causing **all 20 ICP-MS records to be thrown into the Flame-AAS bucket** in both `scripts/paper_2/reproduce_paper_2_results.py` and `scripts/paper_3/reproduce_paper_3_evidence_map.py`.
   - Worse, `data/processed/study_extraction_evidence.csv` and `manuscripts/paper_3_systematic_review/main.tex` (Table 1) **swap `P22` and `P23`**: `P22` is labeled `"Water (Bulk)"` / `"Multiparameter probe / titrimetric"`, while `P23` (*Islam et al., 2022*, which is actually the 10-record bulk physicochemical study per `data/derived/paper_2/supplement_s0_study_reconciliation.csv`) is labeled `"Water"` / `"Flame-AAS / Spectrophotometry"`.

2. **False "Confirmed 0.45 µm Dissolved" Sensitivity Subset (`k=10` Claim Is Wrong):**
   - `scripts/paper_2/reproduce_paper_2_results.py` (line 175) defines `df_confirmed_dissolved = df_water[~df_water['Study_ID'].isin(['P06', 'P11'])]` and claims `k=10` studies explicitly filtered water through `0.45 µm` membranes.
   - Direct PDF inspection of all 12 water heavy-metal studies shows:
     - **True pre-acidification 0.45 µm membrane filtration (5 studies):** `P02` (*Bhuiyan et al., 2015*), `P09` (*Ali et al., 2016*), `P18` (*Ali et al., 2021*), `P21` (*Proshad et al., 2020*), `P22` (*Islam, 2021*).
     - **Post-digestion 0.45 µm filtration of whole acid-digested water = Total Recoverable, NOT Dissolved (2 studies):** `P20.pdf` (*Proshad et al., 2021*) and `P28.pdf` (*Islam et al., 2015*) digest the water sample in acid first and syringe-filter the *digested solution* afterward.
     - **Coarse filter paper or unfiltered microwave digestion (5 studies):** `P04.pdf` (*Hossain et al., 2021*, Whatman No. 1 ~11 µm + microwave HNO3), `P06.pdf` (*Baki et al., 2019*, Whatman 41 ~20–25 µm), `P08.pdf` (*Hasan et al., 2024*, microwave H2O2 + HNO3, no 0.45 µm filtration — contradicting `study_extraction_evidence.csv`), `P11.pdf` (*Khatun et al., 2021*, Whatman 40), and `P27.pdf` (*Mortuza, 2024*, Whatman No. 42 ~2.5 µm).

3. **Coordinate Provenance Corruption (`30/85` Georeferenced Stations Collapsed on 3 Points):**
   - `data/processed/stations.csv` contains 85 georeferenced stations across only 58 unique coordinates:
     - `P14_Paira_S1`–`S8` (8 stations): all assigned identical coordinate `(22.347233, 90.380781)` and labeled `EXACT_POINT_DD` (`Tier 1`). `P14.pdf` only reports a study-area bounding box (`22°20'50.04"`–`22°27'04.23"` N, `90°22'50.81"`–`90°26'47.44"` E).
     - `P18_Kirtankhola_S1`–`S10` (10 stations, 30 water records): all assigned identical coordinate `(22.122261, 90.653683)` and labeled `EXACT_POINT_DD` (`<=1 km High precision GPS` in `supplement_s2_site_provenance.csv`). `P18.pdf` only gives a 1 km-interval range with a DMS typo (`22°72'20.14"` N, `90°38'73.26"` E to `22°64'86.40"` N, `90°34'52.46"` E), and the parsed coordinate `(22.122, 90.654)` lands far south of Kirtankhola/Barishal near Bhola/Meghna estuary.
     - `P23_Korotoa_S1`, `P25_Korotoa_S1`, and `P28_Korotoa_S1`–`S10` (12 stations): all share `(24.849182, 89.372957)` (`DISTRICT_CENTROID_APPROX`). Yet `study_extraction_evidence.csv` still rates `P28` as `"Handheld GPS (decimal/DMS) in source tables"`.
   - `P27.pdf` similarly prints decimal degrees formatted with degree/minute symbols (`24°648621' N`, `88°039439' E`).

### 1.3 Templated Metadata, Hallucinated Citations & Pre-Flight Blockers
- **Hallucinated BibTeX in `manuscripts/paper_3_systematic_review/references.bib`:**
  - `Pandit2025` lists `author = {Pandit, S. and others}`, fabricated title, wrong journal (*Environmental Monitoring and Assessment*, vol. 197, p. 145), and no DOI — even though the authentic citation exists in `literatures/10.1007_s11356-024-34225-6-citation.ris` (*Environmental Science and Pollution Research*, 32(16):10240–10257, 2025, DOI `10.1007/s11356-024-34225-6`).
  - `Islam2017sed`, `Islam2021kor`, `Islam2022kor`, `Islam2015paira`, `Haque2018`, and `Acharjee2022` contain fabricated titles, author initials, or page numbers derived from DOI substrings alongside `and others`.
- **Unverified / Templated Extraction Matrix:** `study_extraction_evidence.csv` labels all 28 rows `"Independently audited against primary PDF tables & methods"` / `"Consensus reached via primary full-text re-inspection"` despite single-author `SM` curation and templated `Evidence_Source_Location` entries (`p. 2-4, Table 1`) that fail factual inspection (`P08`, `P22`, `P28`, `P14`, `P18`).
- **Placeholder Authors & Draft Zenodo DOI:** All 8 manuscripts contain `Author One` / `Author Two` / `Author Three`, `University Name`, and `author.one@university.edu`. Zenodo DOI `10.5281/zenodo.24414976` is **not live/indexed on Zenodo** (still Draft).

---

## 2. Comparative Study Against Verified Published Works (Web / Google Scholar / Scopus)

| Published / Existing Study | Venue & Year | Scope & Methodology | Comparative Gap / Overlap Assessment |
|---|---|---|---|
| **Islam et al. (2018)** (`10.3390/ijerph15122825`) | *IJERPH* (2018) | Critical narrative review of soil, water, and food metals in Bangladesh | Qualitative/descriptive; lacks PRISMA/CEE appraisal, ECR 2023 audit, or HydroRIVERS routing |
| **Bilal et al. (2023)** (`10.1007/s11356-023-28879-x`) | *ESPR* 30(40):91710–91728 | 20-year PRISMA systematic review & meta-analysis of Bangladesh surface water quality & risk | Compiles pooled water exceedances and risks; lacks $1/S_i^2$ HPI mathematical proof, ECR 2023 comparison, or HydroRIVERS null model |
| **Kumar et al. (2024)** (`10.1007/s11356-024-33836-3`) | *ESPR* 31(28):40958–40975 | Multi-landscape Bangladesh metal(loid) synthesis & ecological/health implications | Overlaps general synthesis framing; lacks methodological comparability audit or spatial CV |
| **Shammi et al. (2024)** | *Soil & Sediment Contamination* | Meta-analysis of river sediment heavy metals & ecological risk in developing countries | Compiles sediment risk benchmarks; does not benchmark river-network ML or LORO CV |
| **Pandit et al. (2025)** (`10.1007/s11356-024-34225-6`) | *ESPR* 32(16):10240–10257 | PRISMA review of 55 docs (2001–2020), 10 river-water metals, seasonal & PCA source synthesis | **Direct competitor to generic review claims in Paper 3 & Paper 2.** Generic contamination summaries are saturated; Paper 2/3 survive only on ECR 2023 statutory shift, CEE appraisal, LOD/filtration stratification, and HydroRIVERS coverage |
| **Hasi et al. (2025)** (`10.1016/j.wmb.2025.100266`) | *Waste Management Bulletin* 3(4):100266 | 2010–2024 synthesis of agricultural soil, water, crops, and river sediments across Bangladesh | **Direct source & competitor to Papers 3, 5, and 6.** Paper 6 derives entirely from Hasi Tables 1 & 3; Paper 5 pulls 24 water rows from Table 2 |
| **Proshad et al. (2025)** (`10.3390/w17050630`) | *Water* 17(5):630 | 2007–2022 meta-analysis of Bangladesh river water, PMF source apportionment, MC risk | Directly covers pooled water metal risk & MC modeling; Paper 2 differentiates via ECR 2023 statutory tightening, HPI $1/S_i^2$ damping proof, HKSJ paired contrasts, and HydroRIVERS coverage |
| **Das et al. (2025)** | *Toxics* (2025) | 2005–2024 review of heavy metals & microplastics in Buriganga & Dhaleshwari | Urban-corridor synthesis; no national hydrographic coverage modeling |
| **Regional Bangladesh ML (2024–2026)** | *PLOS Water* (2026); Sundarbans (2024); Barapukuria (2025) | XGBoost/RF/ERT + SHAP/GIS on Dhaka lakes, Sundarbans sediments, Barapukuria soils | Use local primary surveys without national LORO transferability testing or Meyer–Pebesma (2021) Area of Applicability masking across HydroRIVERS |
| **Freshwater Dataset (Nov 2024)** | *Scientific Data* (2024) | Multi-year ICP-OES raw monitoring dataset (Styr River, 2018–2022) + HPI/HEI | Shows *Scientific Data* prioritizes dense primary monitoring series; a 58-coordinate literature compilation fits *Data in Brief* better |

---

## 3. Candidate Eligibility Ranking & Brutal Manuscript-by-Manuscript Review

| Rank | Deliverable | Recommended Target Venue | Verdict | Rationale |
|---|---|---|---|---|
| **1** | **Paper 2** (`paper_2_environmental_pollution`) | *Environmental Pollution* (WoS SCIE, $0 APC) | **Eligible (Fix & Submit First)** | Strongest reproducible script and clearest non-saturated novelty (ECR 2023 statutory shift, $1/S_i^2$ HPI algebraic proof, HKSJ paired contrasts, HydroRIVERS null model) |
| **2** | **Paper 3** (`paper_3_systematic_review`) | *Environmental Research* / *J. Env. Manage.* (WoS SCIE, $0 APC) | **Eligible (Rebuild Data/Refs)** | Distinct methodological-appraisal positioning vs. Pandit/Hasi, but currently damaged by P22/P23 swap, wrong PDF appraisals, hardcoded script values, and fake BibTeX |
| **3** | **Paper 1 + Paper 5 (Merged)** | *J. Hazardous Materials* / *J. Env. Manage.* (WoS SCIE, $0 APC) | **Conditional (Merge & Pivot)** | Must retire Paper 1's leaky code and Paper 5's corrupted Hasi water augmentation; salvage leak-free sediment UTM45N ML + LORO + AOA |
| **4** | **Paper 4** (`paper_4_data_descriptor`) | *Data in Brief* (Elsevier, $0 APC) | **Hold / Secondary** | Must fix Table 1 misstatements and publish live Zenodo archive first |
| **5** | **Paper 6** (`paper_6_soil_crop_bioaccumulation`) | *STOTEN* (Delisted) | **Ineligible / Retire** | 75.5% division-median soil imputation, imputation-artifact SHAP dominance, `F1=0.0000`, negative LOSO $R^2$ |
| **6** | **Conferences 1 & 2** (`conference_1_igarss`, `conference_2_water`) | IEEE IGARSS / IWA Water | **Retire** | Self-plagiarize Papers 1 & 2; Conference 1 carries broken `KFold` results |

### Brutal Weaknesses by Manuscript

1. **Paper 2 (`manuscripts/paper_2_environmental_pollution/main.tex` & `scripts/paper_2/reproduce_paper_2_results.py`):**
   - `df_confirmed_dissolved` wrongly includes `P04`, `P08`, `P20`, `P27`, and `P28`; only 5 studies (`P02`, `P09`, `P18`, `P21`, `P22`) are pre-acidification 0.45 µm filtered.
   - `P22` (20 ICP-MS rows) is misclassified as Flame-AAS.
   - `P18` (30 rows) sits on a single DMS-typo coordinate (`22.122261, 90.653683`) mislabeled `EXACT_POINT_DD`, distorting the 23-site HydroRIVERS spatial coverage and Monte Carlo null model.
   - Title `\StudyWindowYears` outputs `2010--2024` while water-metal studies span `2015--2024`; `GAP_STN_01..15` duplicates Paper 3's monitoring blueprint.

2. **Paper 3 (`manuscripts/paper_3_systematic_review/main.tex` & `scripts/paper_3/reproduce_paper_3_evidence_map.py`):**
   - `reproduce_paper_3_evidence_map.py` hardcodes PRISMA counts and coverage arrays (`cov_25km = [16.5, 16.0, 21.8]`) rather than computing them dynamically.
   - `P22`/`P23` swapped; `P08`, `P14`, `P18`, `P28` appraisals contradict source PDFs; `eval_sampling_design` awards `High` to studies with 10 co-located station labels on 1 coordinate.
   - Single-author `SM` extraction is misrepresented as `"Independently audited... Consensus reached"`.
   - Corrupted BibTeX entries (`Pandit2025`, `Islam2021kor`, etc.) and leftover overlap with Paper 2 (`85.6%` ECR 2023, `16.5%` coverage, 15-reach table).

3. **Paper 1 (`manuscripts/paper_1_stoten/main.tex`) & Paper 5 (`manuscripts/paper_5_spatial_ml_risk/main.tex`):**
   - **Paper 1:** Table 2 (`0.6393` Pb CatBoost from legacy `model_benchmark_all_metals.csv`) contradicts Table 3 (`0.5858` from `reproduce_paper_1_models.py`). Script reads stale `sediment_features_hydro.csv`, uses leaky `KFold(shuffle=True)`, loads a pre-existing `national_river_reach_predictions_risk.csv` instead of reproducing predictions, omits cross-metal covariance in `std_RI`, projects `55.76%` Very High Risk across unmonitored basins despite LORO $R^2 < 0$, and targets delisted STOTEN.
   - **Paper 5:**
     - Methods text (`main.tex` line 78) claims Hasi water values were converted to `µg/L` and `Ali2018` on Passur was excluded, whereas `train_track_b_and_augmented.py` stores `mg/L` directly and includes `HASI_Ali_2018` in the 24 augmented rows.
     - `HASI_Dey_2021` (Halda River) ingests **`Cu = 294.08 mg/L`** (~150× WHO limit — almost certainly a 1,000× `µg/L` error in Hasi Table 2) and raw `0.00` zeros, all mapped to arbitrary `RIVER_GAZETTEER_COORDS` centroids with zero seasons.
     - Primary water ML achieves $R^2_{\log} \le 0.0990$ (CatBoost `CoordGrouped_5Fold`: `-0.53` to `-0.89`) and covers **0.24% (134/55,668 reaches)** primary / **1.97%** augmented (`aoa_coverage_summary.csv`), yet Paper 5 feeds those negative-$R^2$ CatBoost models into 10,000-MC risk forecasting (`HI = 5.56–5.70`).

4. **Paper 4 (`manuscripts/paper_4_data_descriptor/main.tex`):**
   - Table 1 misstates nearly every schema: `prisma_screening_records.csv` has **16 rows × 5 cols** (not 1,420 × 8), `water_data.csv` has **50 cols / 172 georef** (not 49 / 171), `sediment_data.csv` has **33 cols / 134 georef** (not 32 / 133), `study_extraction_evidence.csv` has **22 cols** (not 17), `master_harmonized.csv` has **60 cols** (not 59), `station_hydrorivers_matched.csv` has **20 cols** (not 16), and `hydrorivers_bangladesh.gpkg` has **55,668 reaches** (not 2,224).
   - Claims live Zenodo DOI `10.5281/zenodo.24414976` (still Draft) and a `"double-blind"` 20% audit with zero discrepancies that contradicts Paper 2's audit log.

5. **Paper 6 (`manuscripts/paper_6_soil_crop_bioaccumulation/main.tex`):**
   - `extract_literature_augmentations.py` pairs 71/94 crop rows (75.5%) to **Division-wide median soils** from unrelated studies mapped onto **8 Division centroids**.
   - `track_b_treeshap_importance.csv` shows the #1 SHAP feature for Cr (`0.17387` vs `0.02925`), Pb (`0.09558` vs `0.03516`), Ni (`0.06578`), and Cd (`0.08955`) is **`soil_match_exact`** (the pairing-imputation flag).
   - Regression LOSO/LODO $R^2_{\log}$ is negative for almost all metals; classification AUROC is `0.02–0.59` for As/Pb/Ni/Cu, and Zn's `0.8639` AUROC has **`F1 = 0.0000`** on 3 positive cases (`5.8%` of 52).
   - MC THQ uses in-sample `cb_full` group medians (`N_obs` down to 2–10) with `LODO_Division` residual SD and targets delisted STOTEN.

---

## 4. Roadmap to Publication-Ready Manuscripts (Authentic Results Only)

### Phase 0: Ground-Truth Data & Provenance Repair (Mandatory Before Any Submission)
1. **Fix Primary Metadata (`P01`–`P28`):**
   - Populate `P22` `Detection_Method = ICP-MS (Agilent 7700)` in `studies.csv`; fix the `P22`/`P23` swap in `study_extraction_evidence.csv` and Paper 3 Table 1.
   - Enforce a 3-tier water phase taxonomy across scripts and tables: `Pre_Acid_045um_Dissolved` (`P02, P09, P18, P21, P22`), `Post_Digest_Total` (`P20, P28`), and `Unfiltered_or_Coarse` (`P04, P06, P08, P11, P27`).
   - Downgrade `P14` and `P18` from `EXACT_POINT_DD` to `REACH_BOUNDING_BOX`; resolve or exclude `P18`'s DMS typo (`22°43'` vs `22.122`).
2. **Audit `study_extraction_evidence.csv` & BibTeX:**
   - Replace templated `Evidence_Source_Location` entries with exact verified page/table/section citations; either complete and document an actual independent second-reviewer audit or remove `"Independently audited / double-blind / consensus"` claims.
   - Regenerate `paper_3_systematic_review/references.bib` against verified Crossref DOIs and `literatures/*.ris`.
3. **Venue & Package Hygiene:**
   - Delete or mark obsolete all archives in `manuscripts/submissions/*.zip`; remove STOTEN and *Chemosphere* from active venue plans; inject real author names, affiliations, and ORCIDs.

### Phase 1: First Submission — Paper 2 (*Environmental Pollution*, Q1)
1. Re-run `scripts/paper_2/reproduce_paper_2_results.py` after fixing `P22` ICP-MS classification, the true 5-study pre-acidification dissolved subset, and `P18` coordinate provenance (recomputing the 23-site coverage and MC null model).
2. Clarify `\StudyWindowYears` (2010–2024 search horizon vs. 2015–2024 water-metal publication span) and remove `GAP_STN_01..15` overlap with Paper 3.
3. Recompile solely from auto-generated `results_macros.tex` and verify all unit/integrity checks.

### Phase 2: Second Submission — Paper 3 (*Environmental Research* / *J. Env. Manage.*, Q1)
1. Refactor `scripts/paper_3/reproduce_paper_3_evidence_map.py` so PRISMA counts, 8-domain ratings (scoring unique spatial coordinate counts rather than co-located labels), and HydroRIVERS coverage compute dynamically from verified CSVs.
2. Remove Paper 2's ECR 2023 `85.6%` computation and 15-station table (cross-referencing Paper 2 cleanly once submitted).

### Phase 3: Consolidated Spatial ML Manuscript (Merge Paper 1 + Paper 5 → *Journal of Hazardous Materials* / *J. Env. Manage.*, Q1)
1. Retire Paper 1's broken pipeline (`sediment_features_hydro.csv`, `KFold`, `-63.85`, `55.76%`).
2. Drop Paper 5's unverified Hasi water augmentation (`294.08 mg/L` Cu, hardcoded river centroids) and negative-$R^2$ water MC risk forecasting.
3. Build one rigorous manuscript around **Bed Sediment** (retaining Primary Water strictly as a negative-transferability contrast) using the leak-free UTM 45N pipeline (`build_features.py` + `train_and_benchmark.py`): `CoordGrouped_5Fold`, `LORO`, `LOSO`, `ForwardTime`, UTM 45N OK/RK, TreeSHAP, and Meyer–Pebesma AOA masking (`29.07%` sediment AOA). Optionally add genuine continuous catchment covariates (SoilGrids, ESA WorldCover built-up %, VIIRS nighttime lights) and restrict MC risk strictly to metals and reaches inside AOA with positive CV skill.

### Phase 4: Data Descriptor — Paper 4 (*Data in Brief*, $0 APC)
1. Correct every Table 1 row/column/reach count, remove the false 1,420-row screening CSV claim, publish the cleaned dataset to Zenodo for a real live DOI, and submit after Papers 2 and 3 are under review.

### Phase 5: Retire Paper 6 & Conferences 1–2
- Permanently retire **Paper 6** (invalidated by 75.5% division-median soil imputation and `F1=0.0000`; revisit only if primary co-located soil–crop pairs with soil pH/OC/CEC are compiled) and **Conferences 1 & 2** to prevent self-plagiarism and publication of superseded metrics.
