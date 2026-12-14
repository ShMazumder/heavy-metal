# Brutal Forensic Audit, Comparative Literature Study, Candidate Eligibility Ranking & Publication Roadmap (Verified & Remediated)

**Repository:** `ShMazumder/heavy-metal` (Base commit audited: `4ded1eb` / `48c8a6f`; Remediated workspace: `2026-12-14`)  
**Scope:** End-to-end verification and remediation across primary source PDFs (`P01.pdf`–`P28.pdf`), SQLite/CSV/Parquet databases (`heavy_metal.db`), HydroSHEDS snapping (`hydrorivers_bangladesh.gpkg`), all reproduction & ML pipelines, active vs. retired manuscripts, BibTeX metadata against Crossref/Web/Google Scholar/Scopus, and submission ZIP archives.

---

## Executive Verdict: Scientifically Remediated — Human Pre-Flight Metadata Required Before Portal Upload

Every algorithmic, statistical, coordinate-provenance, phase-classification, BibTeX, script-hardcoding, and venue-indexing defect identified in the initial forensic audit has now been **fixed, re-executed end-to-end, compiled into PDFs, repackaged, and verified by `12/12` automated tests (`unittest`)**.

What remains before journal portal submission is strictly **human-supplied pre-flight governance** (replacing `Author One`/`Author Two`/`Author Three` and `University Name` placeholders, minting the real Zenodo DOI from the generated dataset ZIP, and deciding whether to add an independent second reviewer to convert the transparently disclosed single-curator audit into a dual-reviewer audit).

---

## 1. Forensic Defects Identified & Exact Remediations Executed

### 1.1 Target-Journal Indexing Remediation
- **Defect:** `paper_1_stoten` and `paper_6_soil_crop_bioaccumulation` targeted *Science of The Total Environment* (STOTEN; placed on Clarivate Web of Science "On Hold" and delisted), while `manuscripts/shared/submission_and_venue_guide.md` listed STOTEN as Q1 IF 9.8 and suggested *Chemosphere* (delisted from WoS SCIE).
- **Fix Applied:** Marked `paper_1_stoten`, `paper_6_soil_crop_bioaccumulation`, `conference_1_igarss`, and `conference_2_water` cleanly as **`[RETIRED]`** (`RETIRED.md` + header notices in `main.tex`), removed obsolete `.zip` bundles from `manuscripts/submissions/`, updated [submission_and_venue_guide.md](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/shared/submission_and_venue_guide.md), and enforced test assertions barring STOTEN and *Chemosphere* from active manuscripts.

### 1.2 Primary-PDF Provenance & Database Repairs (`scripts/normalize_database_and_spatial_identities.py`, `data/processed/*`)
1. **`P22` vs. `P23` Swap & ICP-MS Misclassification:** Populated missing `Detection_Method` in [studies.csv](file:///Users/rohansmac/Documents/projects/heavy-metal/data/processed/studies.csv) (`P22` = `inductively coupled plasma-mass spectrometry (ICP-MS; Agilent 7700)` alongside repaired entries for `P15`, `P16`, `P23`, `P26`, and confirmed `P04` = `Flame-AAS` from `P04.pdf`), fixed the `P22`/`P23` swap in `study_extraction_evidence.csv` and Paper 3 Table 1, and unified spectrometry stratification across Papers 2, 3, and 4 (`High-Sens [ICP-MS, GF-AAS, HG-AAS] N=97` for Pb/Cr/Cd/As, `N=47` for Ni; `Pb High-Sens median = 0.0200 mg/L, 83.5% WHO exceedance`; Flame-AAS Pb `N=49, median = 0.1500 mg/L, 89.8%`, Mann-Whitney `U = 666.0, p = 1.37e-12`).
2. **Three-Tier Water Phase Taxonomy (`Water_Phase_Class`):** Replaced Paper 2's erroneous `k=10` "confirmed 0.45 µm dissolved" filter and fixed Paper 3's `'filtered' in 'unfiltered'` string bug via an explicit 3-tier `Water_Phase_Class` column in `water_data.csv` verified directly against `P01.pdf`–`P28.pdf`:
   - `Pre_Acid_045um_Dissolved`: `k=5` studies (`P02, P09, P18, P21, P22`, `N=87`)
   - `Post_Digest_Total`: `k=2` studies (`P20, P28`, `N=25`)
   - `Unfiltered_or_Coarse`: `k=5` studies (`P04, P06, P08, P11, P27`, `N=50`)
   - Plus `Bulk_WQ_Only` (`106` non-metal physicochemical rows across `5` studies) = `268` water rows total.
3. **Coordinate Provenance & Metric UTM 45N Snapping:** Fixed `P18` (Kirtankhola Barishal transect midpoint `22.685327, 90.366286` `REACH_BOUNDING_BOX` instead of mis-parsed Bhola coordinates), `P14` (Paira `22.399204, 90.413646` `REACH_BOUNDING_BOX`), `P08`/`P20`/`P27` precision classes, and `P26` `S1`–`S4` Padma DMS GPS coordinates from `P26.pdf` Table 1 (`EXACT_POINT_DD`). Rebuilding the database yields **`89` georeferenced stations across `62` unique coordinates** (Tier 1: `49`, Tier 2: `40`, Tier 3: `133` descriptive gazetteer entries = `222` physical stations), snapping in UTM Zone 45N (`EPSG:32645`) with **mean `460.5 m`**, **median `364.9 m`**, **max `1,854.4 m`**, **`59/89` (`66.3%`) `<= 500 m`**, **`86/89` (`96.6%`) `<= 1,000 m`**, and only `3` stations `> 1,000 m` (`P20_Rupsa_S1` `1,854.4 m`, `P08_Padma_S1` `1,406.9 m`, `P27_Padma_S1` `1,026.6 m`).

### 1.3 Scientific Fraud/Artifact Removal & ML Consolidation (Paper 1 + Paper 5)
- Retired Paper 1 (`KFold` leakage, stale `sediment_features_hydro.csv`, unmasked national extrapolation) and retired Paper 6 (`75.5%` division-median soil imputation, `soil_match_exact` artifact, `Zn F1=0.0000`).
- Dropped the corrupted `Hasi et al. (2025)` water augmentation (which injected `294.08 mg/L` Cu and gazetteer centroids) and suppressed invalid water Monte Carlo risk (`Water_MC_Risk_Suppressed = 1`). Deleted obsolete Hasi/Track-B derived artifacts from `data/derived/prediction_model/`.
- Consolidated Bed-Sediment ML (`134` rows, `63` `Station_UID`s, `37` unique coordinates) + Primary Water negative-transferability contrast (`146` rows, `23` unique coordinates) inside `scripts/prediction_model/train_and_benchmark.py` and `manuscripts/paper_5_spatial_ml_risk/main.tex` (`492` CV rows incl. tuned `CatBoost_Optuna`, Meyer–Pebesma AOA `31.15%` sediment [`17,343/55,668` reaches] vs `0.23%` water [`127/55,668` reaches], and within-AOA 10,000-MC sediment risk mean `RI = 463.25` vs `535.25` unmasked).

### 1.4 BibTeX, Provenance & Schema Fixes
- Repaired >20 erroneous BibTeX entries across `paper_2`, `paper_3`, `paper_4`, and `paper_5` against Crossref DOIs (`Ali2021`, `Baki2019`, `Mortuza2024` `66--75`, `Pandit2025` `10.1007/s11356-024-34225-6`, `Proshad2020`, `Proshad2021`, `Haddaway2018ROSES`).
- Removed fabricated `"double-blind"` concordance claims from Paper 4 and `study_extraction_evidence.csv`, replacing them with transparent single-curator provenance (`Single-curator audit reconciled against primary PDFs (P01-P28); dual-reviewer CEE sign-off pending`).
- Fixed Paper 4 `tab:manifest` dimensions, `water_records` / `station_hydrorivers` SQLite queries, Paper 3 dynamic PRISMA/HydroRIVERS computations (`23.8%` combined / `16.9%` water / `16.5%` sediment at 25 km), and standalone figure paths.

---

## 2. Comparative Study Against Verified Published Works (Web / Google Scholar / Scopus)

| Published / Competing Work | Verified Venue & Year | Scope & Methodology | Overlap vs. Authentic Differentiation of Remediated Portfolio |
|---|---|---|---|
| **Islam et al. (2018)** (`10.3390/ijerph15122825`) | *IJERPH* (2018) | Qualitative synthesis of soil, water, and food trace metals in Bangladesh | Descriptive summary only; no PRISMA/CEE critical appraisal, regulatory shift audit, or HydroRIVERS topology |
| **Bilal et al. (2023)** (`10.1007/s11356-023-28879-x`) | *ESPR* 30(40):91710–91728 | 20-year PRISMA review & risk meta-analysis of Bangladesh surface waters | Compiles pooled exceedances; lacks ECR 2023 statutory shift audit, $1/S_i^2$ HPI algebraic proof, HKSJ paired contrasts, or HydroRIVERS null model |
| **Kumar et al. (2024)** (`10.1007/s11356-024-33836-3`) | *ESPR* 31(28):40958–40975 | Multi-landscape meta-analysis (143 articles) across urban, industrial, rural, and coastal Bangladesh ecosystems | Broad multi-matrix overview; does not stratify GF-AAS/ICP-MS vs. Flame-AAS detection limits, audit 3-tier water filtration, or evaluate cross-river ML LORO/LOSO breakdown |
| **Shammi et al. (2024)** (`10.1080/15320383.2023.2301499`) | *Soil & Sediment Contamination* (2024) | Meta-analysis of Bangladesh river sediments (1998–2021) identifying Cd and Pb dominance | Summarizes sediment pollution indices; does not test river-network ML transferability, SHAP drivers, or Meyer–Pebesma AOA limits |
| **Proshad et al. (2024)** (`10.1016/j.scitotenv.2024.175746`) | *STOTEN* 951:175746 (2024) | Machine learning evaluation of heavy metals in Sundarbans mangrove sediments | Single-ecosystem primary survey without multi-basin LORO/LOSO transferability stress testing or national HydroRIVERS AOA masking (plus STOTEN later delisted) |
| **Pandit et al. (2025)** (`10.1007/s11356-024-34225-6`) | *ESPR* 32(16):10240–10257 | PRISMA review of 55 articles (2001–2020), 10 river-water metals, seasonal comparison, and PCA sources | **Direct competitor to generic review framing.** Paper 3 survives on 8-domain CEE methodological appraisal, `Pre_Acid_045um_Dissolved` vs. `Post_Digest_Total` vs. `Unfiltered_or_Coarse` proof, Flame-AAS truncation factor ($1.7\times$–$7.9\times$), and cluster-robust sediment meta-regression |
| **Hasi et al. (2025)** (`10.1016/j.wmb.2025.100266`) | *Waste Management Bulletin* 3(4):100266 | 2010–2024 synthesis of agricultural soil, water, crops, and sediments across Bangladesh | **Audit established why Papers 5 & 6 had to drop it:** re-using extracted summary tables causes unit corruption (`Cu = 294.08 mg/L`) and centroid-imputation collapse |
| **Proshad et al. (2025)** (`10.3390/w17050630`) | *Water* 17(5):630 (2025) | 2007–2022 meta-analysis of Bangladesh river water with PMF source apportionment & Monte Carlo health risk | Covers pooled water risk; **Paper 2 differentiates sharply** via WHO vs. Bangladesh ECR 1997/2023 statutory divergence, mathematical proof of $\mathrm{HPI}$ $1/S_i^2$ Cd/Pb weight collapse, HKSJ paired seasonal ratios, and Dijkstra/Monte Carlo HydroRIVERS surveillance bias |
| **Local Bangladesh ML Studies (2024–2026)** | Dhaka lakes (*PLOS Water*); Barapukuria soil/water ML + SHAP | Site-specific RF/ERT/GBRT/XGBoost + SHAP inside single lakes or mining fields | **Paper 5 differentiates** by diagnosing multi-study cross-river generalization limits (sediment Ni LORO `0.3518` / LOSO `0.6637` vs. primary water failure) and enforcing Meyer–Pebesma AOA before 10k-MC risk projection |

---

## 3. Ranked Candidate List for Publication & Brutal Weaknesses Audit

| Rank | Manuscript Bundle | Primary Target Venue | Verdict | Verified Key Numbers | Remaining Brutal Weaknesses & Pre-Flight Gates |
|---|---|---|---|---|---|
| **1** | **Paper 3** ([main.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/paper_3_systematic_review/main.pdf), 24 pp; `env_res_paper_3_submission.zip`) | ***Environmental Research*** (Elsevier, Q1 WoS SCIE, $0 Subscription Option) | **Highest Impact / Submit #1** | 28 studies, 557 assays, 222 `Station_UID`s (`49` Tier 1, `40` Tier 2, `133` Tier 3), `89` snapped sites (`460.5 m` mean), `23.8%` combined 25 km HydroRIVERS coverage (`16.9%` water, `16.5%` sediment), Cr urban-industrial OR = `33.95` (`p=0.002`) | **Weaknesses:** (1) Single-curator PDF appraisal (`dual-reviewer CEE sign-off pending`); (2) Dry-season publication skew; (3) Placeholder `Author One/Two/Three` metadata must be replaced |
| **2** | **Paper 2** ([main.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/paper_2_environmental_pollution/main.pdf), 26 pp; `env_poll_paper_2_submission.zip`) | ***Environmental Pollution*** (Elsevier, Q1 WoS SCIE, $0 Subscription Option) | **Publishable / Submit #2** | `16` water studies (`268` rows: `162` metal + `106` bulk), Pb High-Sens `N=97` (`83.5%` WHO exceed) vs Flame-AAS `N=49` (`89.8%`, `p=1.37e-12`), `Pre_Acid_045um_Dissolved` `k=5, N=87`, HKSJ paired seasonal CIs span unity, HydroRIVERS MC null model | **Weaknesses:** (1) `k=2`–`7` paired seasonal studies limit statistical power (explicitly reframed as non-conclusive rather than proved null); (2) Excludes unpublished DoE/BWDB monitoring; (3) Placeholder author metadata |
| **3** | **Paper 5** ([main.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/paper_5_spatial_ml_risk/main.pdf), 15 pp; `jhm_paper_5_submission.zip`) | ***Journal of Hazardous Materials*** / ***J. Env. Manage.*** (Elsevier, Q1 WoS SCIE, $0 Subscription) | **Strong Technical Paper / Submit #3** | `492` CV rows (`Sediment` + `Water` contrast + `CatBoost_Optuna`), Sediment Ni grouped `R2_log=0.6577`, LOSO `0.6637`, LORO `0.3518`; ForwardTime As `0.8527`, Cu `0.6909`; Water LOSO `<0` contrast; AOA `31.15%` (`17,343` reaches) vs `0.23%`; 10k-MC `RI=463.25` | **Weaknesses:** (1) Sediment `N=134` across `37` unique coordinates limits LORO predictability for Pb/Cr/Cd (honestly framed with AOA boundary); (2) Relies on static HydroRIVERS + hub distance rather than dynamic industrial discharge covariates; (3) Placeholder author metadata |
| **4** | **Paper 4** ([main.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/paper_4_data_descriptor/main.pdf), 8 pp; `data_in_brief_paper_4_submission.zip` + `zenodo_heavy_metal_database_v1.0.0.zip`) | ***Data in Brief*** (Elsevier, $0 Subscription Option) | **Eligible Secondary Data Asset / Submit After Minting Zenodo DOI** | `heavy_metal.db` (`8` tables, `2` views), `557` records, `222` `Station_UID`s (`89` matched / `62` unique coords), unified High-Sens `N=97` Table 3 (`p=1.37e-12` Pb) | **Weaknesses:** (1) Permanent Zenodo DOI not yet minted (bundle packaged locally; DOI marked pending); (2) Single-curator extraction; (3) Placeholder authors in `main.tex` & `.zenodo.json` |
| **—** | **Paper 1, Paper 6, Conf 1, Conf 2** | N/A | **`[RETIRED]`** | Archive only (`RETIRED.md` present in each folder) | Superseded, leaky `KFold` / Hasi unit corruption / STOTEN indexing risk / conference overlap |

---

## 4. Verification Status & Final Pre-Submission Roadmap

### Completed & Automated Verification
- Core database & snapping: `.venv/bin/python scripts/normalize_database_and_spatial_identities.py` -> `222` stations (`89` georeferenced across `62` unique coordinates; UTM 45N snap mean `460.5 m`, median `364.9 m`, `66.3% <= 500 m`, `96.6% <= 1,000 m`).
- Paper 2, Paper 3, Paper 4 figure, and Paper 5 ML (`--tune`, 492 benchmark combinations, 10,000-MC within-AOA propagation) scripts all re-executed cleanly against the repaired database.
- All 4 active LaTeX manuscripts (`paper_2` 26 pp, `paper_3` 24 pp, `paper_4` 8 pp, `paper_5` 15 pp) compiled with `0` undefined citations, `0` undefined references, and `0` BibTeX warnings.
- Active submission ZIPs rebuilt in `manuscripts/submissions/` (`env_poll_paper_2_submission.zip`, `env_res_paper_3_submission.zip`, `data_in_brief_paper_4_submission.zip`, `jhm_paper_5_submission.zip`, `zenodo_heavy_metal_database_v1.0.0.zip`).
- Automated test suite (`.venv/bin/python -m unittest discover -s tests -v`): **12/12 tests passing** (checking cardinalities, SQLite views, `P18`/`P26`/`P22` provenance, `Water_Phase_Class`, single-curator status, `492` ML CV rows, `31.15%`/`0.23%` AOA, suppression of water MC, absence of Hasi/Track-B artifacts, retired banners, zero STOTEN/Chemosphere/draft-Zenodo claims).

### Final Human Action Checklist Before Clicking "Submit"
1. **Inject Real Authorship & Affiliations:** Replace `Author One`, `Author Two`, `Author Three`, `University Name`, `Technical University`, `author.one@university.edu`, and ORCID IDs across `.zenodo.json`, `manuscripts/paper_{2,3,4,5}_*/main.tex`, and `cover_letter_*.md`, then re-run `scripts/repackage_all_submissions.sh`.
2. **Mint Live Zenodo DOI (Before Paper 4):** Upload `manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip` to Zenodo, record the minted DOI in `paper_4_data_descriptor/main.tex` and `cover_letter_data_in_brief.md`, recompile Paper 4, and repackage.
3. **Optional Co-Author Audit (Recommended for Paper 3):** If co-authors can perform a quick 6-to-10-article second-reviewer check, update `Verification_Status` in `study_extraction_evidence.csv` with documented kappa concordance before submitting to *Environmental Research*.
4. **Select Subscription Publishing ($0 APC):** On Elsevier Editorial Manager for *Environmental Research*, *Environmental Pollution*, *Journal of Hazardous Materials*, and *Data in Brief*, explicitly choose the subscription / Green OA license option unless dedicated APC funding is available.
