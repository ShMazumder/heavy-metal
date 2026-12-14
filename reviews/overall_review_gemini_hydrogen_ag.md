Ran list repository files
Analyzed output.txt:L1-411
Analyzed README.md:L1-119
Analyzed Makefile:L1-30
Ran check git status and history
Analyzed brutal_repository_audit_and_roadmap.md:L1-84
Analyzed cross_manuscript_overlap_and_readiness_audit.md:L1-140
Ran run repository unittest suite
Analyzed literature_and_reference_audit.md:L1-203
Analyzed manuscript_inconsistency_audit.md:L1-159
Analyzed test_repository_integrity.py:L1-219
Analyzed test_prediction_model.py:L1-114
Analyzed benchmarks.py:L1-91
Analyzed normalize_database_and_spatial_identities.py:L1-200
Analyzed normalize_database_and_spatial_identities.py:L201-523
Analyzed build_features.py:L1-196
Analyzed metrics.py:L1-231
Analyzed reproduce.py:L1-400
Analyzed reproduce_evidence_map.py:L1-400
Analyzed run_meta_regression.py:L1-362
Analyzed train_and_benchmark.py:L1-400
Analyzed train_and_benchmark.py:L401-627
Analyzed generate_coverage_figure.py:L1-96
Analyzed reproduce.py:L650-1237
Analyzed reproduce.py:L400-650
Analyzed reproduce_evidence_map.py:L400-524
Analyzed results.json:L1-127
Ran inspect raw Excel workbook structure
Ran print key result CSV tables
Ran inspect studies and evidence tables · Exited with code 1
Analyzed output.txt:L45-87
Ran inspect studies and ML CV summary · Exited with code 1
Ran check studies, P27, and matrix overlap
Ran inspect ML CV benchmark table
Analyzed output.txt:L1-208
Ran find best models in ML CV benchmark
Analyzed main.tex:L1-282
Analyzed main.tex:L1-300
Analyzed main.tex:L1-287
Analyzed main.tex:L1-350
Analyzed main.tex:L301-441
Analyzed main.tex:L351-428
Analyzed main.tex:L260-350
Ran verify Table 2 stats and S0 reconciliation
Ran check Paper 5 numbers against CSV/Parquet
Ran audit seasonal, spatial, and audit_log CSVs
Searched "Bangladesh" "heavy metal" "river" "systematic review" OR "meta-analysis" "PRISMA" 2023 2024 2025 2026
Searched "Pandit" "Bangladesh" "heavy metal" "river" "Environmental Science and Pollution Research" 2025
Searched "Proshad" "Bangladesh" "heavy metal" "river water" "PMF" "Monte Carlo" 2025
Searched "Bangladesh" "heavy metal" "river sediment" "meta-analysis" OR "machine learning" 2023 2024 2025 2026
Searched "Bangladesh" "heavy metals" "rivers" "ECR 2023" OR "Environmental Conservation Rules 2023"
Searched "Data in Brief" OR "Scientific Data" "heavy metal" "Bangladesh" "river"
Searched "Area of Applicability" "Meyer" "heavy metal" "river" OR "sediment" "machine learning"
Searched "Bilal" 2023 "Bangladesh" "surface water" "heavy metal" "meta-analysis" "Kumar" 2024 "Shammi" 2024
Searched "Mortuza" 2024 "Fisheries and Aquatic Sciences" "Padma" "heavy metal" DOI
Searched "Environmental Conservation Rules 2023" Bangladesh "Schedule 2" drinking water standard lead cadmium nickel copper arsenic chromium
Searched "Heavy Metal Pollution Index" "HPI" critique OR limitation "1/Si" OR "weighting" "HEI"
Searched "Kumar" 2024 "Bangladesh" "heavy metal" "Environmental Science and Pollution Research" "143" OR "meta-analysis"
Searched "Hasi" 2025 "Waste Management Bulletin" "Bangladesh" "heavy metal"
Searched "Science of the Total Environment" "Chemosphere" "Web of Science" delisted OR "on hold" 2024 2025 2026
Searched "Bangladesh" "river" "heavy metals" "machine learning" "Random Forest" OR "XGBoost" OR "CatBoost" "SHAP" 2024 2025 2026
Searched "53-Law/2023" OR "Environment Conservation Rules, 2023" "Schedule-2" OR "Schedule 2" "Copper" "Nickel" "Lead" "Cadmium"
Searched "Shammi" "Concentration and Ecological Risk of Heavy Metals in River Sediments of a Developing Country" 2024
Searched "HydroRIVERS" "heavy metal" OR "trace metal" "machine learning" "Area of Applicability" OR "spatial cross-validation"
Searched "HPI" "quadratic" OR "1/Si^2" OR "1/S_i^2" "Prasad and Bose" "weighting"
Searched "Bilal" "Surface water quality, public health, and ecological risks in Bangladesh" 2023 DOI
Analyzed submission_and_venue_guide.md:L1-59
Ran check data edge cases, hardcoded text, and BibTeX keys
Ran verify AOA DI formula in Meyer & Pebesma 2021 PDF
Ran check study-level medians for chemical anomalies
Ran check BibTeX files for missing DOIs and flagged strings
Ran check P10 and P05 values against primary PDF
Ran inspect sediment_spatial_ml references.bib
Ran check P05 primary PDF tables and units
Ran extract P10 exact data table from PDF
Ran scan all studies for duplicated columns and rows
Ran inspect P18, P20, P24, P11 in master_harmonized · Exited with code 1
Ran check P18, P20, P24 values against primary PDFs
Ran inspect all P18, P20, P24 rows in water and sediment tables
Ran check all studies for duplicate concentration rows
Ran inspect P14, P06, and P11 duplicate rows
Ran verify P14, P06, P11 primary PDF tables

This repository presents itself as a remediated, submission-ready four-paper portfolio backed by `12/12` passing automated tests. That claim does not survive first-principles inspection.

Running the existing code, checking the processed tables directly against the primary PDFs in `literature/primary/`, and verifying competing literature online exposes **severe primary-data corruption, synthetic row duplication, statistical/ML methodological defects, and major COPE salami-slicing overlap** that the repository's own audit ([brutal_repository_audit_and_roadmap.md](file:///Users/rohansmac/Documents/projects/heavy-metal/docs/audits/brutal_repository_audit_and_roadmap.md)) missed. **None of the four active manuscripts is safe to submit today.**

---

## 1. Brutal Forensic Audit of the Repository (Verified Defects)

Even though `.venv/bin/python -m unittest discover -s tests -v` passes `12/12` tests in `0.653 s`, those tests only assert hardcoded summary counts and keyword bans—they do not check primary-PDF data fidelity, row independence, or statistical validity.

### 1.1 Critical Primary-Data Corruptions & Pseudoreplication
Direct comparison of [sediment_data.csv](file:///Users/rohansmac/Documents/projects/heavy-metal/data/processed/sediment_data.csv) and [water_data.csv](file:///Users/rohansmac/Documents/projects/heavy-metal/data/processed/water_data.csv) against the primary PDFs proves the processed database is corrupted:

1. **Catastrophic `Cd = Cr` Column Swap in `P10` (`15` sediment rows, ~45× inflation):**
   - In [sediment_data.csv](file:///Users/rohansmac/Documents/projects/heavy-metal/data/processed/sediment_data.csv), all `15` rows of `P10` (`Nur-E-Alam et al., 2022`, Karnaphuli) have **`Cd_mg_kg_dw == Cr_mg_kg_dw` identically** (`33.91`–`65.47 mg/kg`, median `40.57`, max `65.47`).
   - In [P10_Nur_E_Alam_et_al_2022_Karnaphuli.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P10_Nur_E_Alam_et_al_2022_Karnaphuli.pdf) (Table 2, p. 6), `Cr` is `33.91–65.47 mg/kg` (mean `42.77`), whereas **`Cd` is `0.77–1.17 mg/kg` (mean `0.94`)**.
   - **Downstream fallout:** Because Hakanson $RI$ weights Cd by $T_r / C_0 = 30 / 0.1 = 300$, these 15 fake `Cd` values corrupt [geospatial_data_descriptor/main.tex](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/geospatial_data_descriptor/main.tex) Table 2 (`Cd` Sediment Max = `65.47`, Mean = `5.57`), [systematic_evidence_map/main.tex](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/systematic_evidence_map/main.tex) (`sediment_enrichment_summary.csv`), and **every Cd ML model, TreeSHAP score, and 10,000-MC Hakanson `RI = 463.25` projection** in [sediment_spatial_ml/main.tex](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/sediment_spatial_ml/main.tex) (`11.2%` of the `N=134` training set).

2. **DTPA Bioavailable Extract Mixed with Total Acid Digestion in `P17` (`5` sediment rows):**
   - [systematic_evidence_map/main.tex](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/systematic_evidence_map/main.tex) (L130) explicitly notes that `P17` ([P17_Acharjee_et_al_2022_Surma.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P17_Acharjee_et_al_2022_Surma.pdf)) extracted Cu and Zn using **DTPA** (`Cu = 0.34–0.54 mg/kg`, `Zn` median `0.06 mg/kg`), not total acid digestion (`~49 mg/kg` Cu nationally).
   - Yet [train_and_benchmark.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/studies/sediment_spatial_ml/train_and_benchmark.py) feeds those 5 DTPA rows directly into the total `Cu_mg_kg_dw` regression target (`N=84`), and [geospatial_data_descriptor/main.tex](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/geospatial_data_descriptor/main.tex) Table 2 reports them as total sediment `Cu` (`Min = 0.25 mg/kg`).

3. **Synthetic Row Duplication (Pseudoreplication) Across 4 Studies (`29/289` sediment rows; `16/162` water metal rows):**
   - **`P18` ([P18_Ali_et_al_2021_Kirtankhola.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P18_Ali_et_al_2021_Kirtankhola.pdf), Tables 1–2):** The PDF reports only 2 seasons (`Summer`, `Winter`) across 10 sites (`20` rows per matrix). In both `water_data.csv` (rows `176–195`) and `sediment_data.csv` (rows `190–209`), the 10 `2018 Winter` rows were duplicated verbatim as `2019 Winter` (`10` fake rows per matrix). This inflates Kirtankhola from `20` to `30`, `Pre_Acid_045um_Dissolved` from `77` to `87`, `HighSens` Pb from `87` to `97`, `Core-4 HPI` from `102` to `112`, and ML training/test splits.
   - **`P14` ([P14_Islam_et_al_2017_Paira.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P14_Islam_et_al_2017_Paira.pdf), Table 2):** The PDF reports 8 station-level means (`S1–S8`). In `sediment_data.csv`, those exact 8 numbers were cloned 3× across `Winter`, `Summer`, and `Rainy` (`24` rows instead of `8` — `16` duplicate rows).
   - **`P20` ([P20_Proshad_et_al_2021_Rupsa.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P20_Proshad_et_al_2021_Rupsa.pdf), Table 1):** Reports `2` seasonal means (`Dry`, `Wet`), cloned into `5` rows (`Late Autumn` + `2× Winter` + `Summer` + `Rainy`) in `water_data.csv`.
   - **`P24` ([P24_Kubra_et_al_2022_Rupsa.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P24_Kubra_et_al_2022_Rupsa.pdf)):** Reports `1` overall mean (`29.21, 43.2, 1.8, 5.18`), cloned `4×` across seasons/years in `sediment_data.csv`.

4. **Missing Non-Detect Schema & Unflagged Censored Values:**
   - [geospatial_data_descriptor/main.tex](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/geospatial_data_descriptor/main.tex) (L128) states non-detects are flagged with `Censored_Flag = 1`. **`Censored_Flag` does not exist** in `water_data.csv` or `sediment_data.csv`. Meanwhile, `P11` `BDL` cells are dropped to `NaN` (`As = 0.000` kept literally), and `P06` contains `0.00297` / `0.00495` (`0.99 × LOD` substitutions), contradicting Paper 2's claim of *"only 3 non-detect records."*

### 1.2 Pipeline, Provenance, and Textual Integrity Bugs
- **Circular DB rebuild:** [normalize_database_and_spatial_identities.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/database/normalize_database_and_spatial_identities.py) (L100–103) reads from and mutates `data/processed/*.csv` in place instead of parsing [Final_Data_Table.xlsx](file:///Users/rohansmac/Documents/projects/heavy-metal/data/raw/Final_Data_Table.xlsx). It also hardcodes the 16 aggregate rows of `prisma_screening_records.csv` (`1,420 -> 28`) with no article-level screening log or bibliographic list of the 46 excluded full-text articles (violating PRISMA 2020 Item 16b).
- **Stale unregenerated CSVs & hardcoded drift in Paper 2:** [surface_water_synthesis/reproduce.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/studies/surface_water_synthesis/reproduce.py) reads static `supplement_s1_studies.csv` (L334) and `priority_future_monitoring_stations.csv` (L960) without regenerating them; `supplement_s0_study_reconciliation.csv` still references `"Paper 1 / STOTEN"`; [surface_water_synthesis/main.tex](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/surface_water_synthesis/main.tex) L383 hardcodes `(3,841.9~km across 1,890 segments)` contradicting its own `\UnsampledLengthTwentyFiveKm` macro (`3,815.8 km` across `1,882` segments in [results.json](file:///Users/rohansmac/Documents/projects/heavy-metal/data/results/surface_water_synthesis/results.json)); and L423 still links an anonymized `anonymous.4open.science` URL while Papers 3 & 4 link `github.com/ShMazumder/heavy-metal`.
- **Orphaned banned citation:** [sediment_spatial_ml/references.bib](file:///Users/rohansmac/Documents/projects/heavy-metal/manuscripts/sediment_spatial_ml/references.bib) still contains `HASI2025100266`, and all four manuscripts still carry `Author One`/`University Name` placeholders and an unminted Zenodo DOI.

### 1.3 Statistical & Spatial-ML Methodological Defects
- **Quasi-separated L2 meta-regression (Paper 3):** [run_meta_regression.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/studies/systematic_evidence_map/run_meta_regression.py) (L187–205) fits `sklearn.linear_model.LogisticRegression(C=10.0)` with 2,000 cluster bootstrap draws on `k = 9–12` studies. Because 5 parameters on `9–12` clusters triggers quasi-complete separation, L2 regularization shrinks coefficients unevenly and yields absurd CIs in [meta_regression_results.csv](file:///Users/rohansmac/Documents/projects/heavy-metal/data/results/systematic_evidence_map/meta_regression_results.csv): `Cr` urban `OR = 33.95 [5.00–829.59]`, `As` High-Sens `OR = 71.52 [0.96–1068.50]`.
- **Incorrect Meyer–Pebesma (2021) AOA implementation:** Checking [metrics.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/features/metrics.py) (`compute_aoa_dissimilarity`) directly against [Meyer_Pebesma_2021_MEE_Area_of_Applicability.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/methodology/Meyer_Pebesma_2021_MEE_Area_of_Applicability.pdf) (pp. 4–5) shows three deviations:
  1. It omits CV-fold exclusion when computing the training `DI` threshold (`CAST::aoa` computes distance to the nearest training point **not in the same CV fold**); within-river neighbors artificially shrink `DI_thr`.
  2. It weights standardized predictors by `sqrt(w_j)` instead of `w_j`.
  3. It normalizes by mean nearest-neighbor distance instead of the mean of **all pairwise training distances** $\bar{d}$.
- **Non-topological ML features & invalid national `RI` propagation (Paper 5):** Despite calling the framework *"river-network-informed,"* [build_features.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/features/build_features.py) computes industrial hub distances strictly as planar Euclidean `np.hypot`, ignoring upstream/downstream flow connectivity and catchment divides. Across all 11 models, **5 of 6 sediment metals (`Pb, Cr, Cd, As, Cu`) have negative `LORO` $R^2_{\log}$**, and naive `RiverMean` beats every ML model on `Pb` (`0.2612` vs `0.1126`) and `As` (`0.5524` vs `0.4481`) in `CoordGrouped_5Fold`. Fitting full-data `CatBoost` (on `15` corrupted `Cd=Cr` rows + `29` duplicate rows) to project `10,000-MC` Hakanson `RI` across `17,343` reaches is scientifically indefensible.

---

## 2. Comparative Study Against Verified Published Works (Web / Google Scholar / Scopus)

Web, PubMed, Crossref, and publisher verification confirms the competing landscape (2018–2026) and journal status:

| Competing Work (Verified) | Venue & Scope | Direct Overlap With This Repo | Authentic Unclaimed Niche Remaining |
|---|---|---|---|
| **Islam et al. (2018)** (`10.3390/ijerph15122825`) | *IJERPH*; narrative review of Bangladesh soil, water, food metals | Broad regional heavy-metal context | No PRISMA/CEE quality appraisal, ECR 2023 audit, or HydroRIVERS analysis |
| **Bilal et al. (2023)** (`10.1007/s11356-023-28879-x`) | *ESPR* 30(40):91710–91728; 20-yr PRISMA surface water meta-analysis | Pooled surface-water exceedances & health risk across Bangladesh rivers | Lacks ECR 2023 shift, $1/S_i^2$ HPI decomposition, 3-tier filtration audit, and HydroRIVERS coverage |
| **Kumar et al. (2024)** (`10.1007/s11356-024-33836-3`) | *ESPR* 31(28):40958–40975; 143-article multi-landscape Bangladesh synthesis | Multi-matrix summary (soil, water, sediment, food) | Does not stratify Flame-AAS vs GF-AAS/ICP-MS LOD bias or test cross-basin ML transferability |
| **Shammi et al. (2024)** (`10.1080/15320383.2023.2301499`) | *Soil & Sediment Contamination* 33(8):1269–1295; 1998–2021 sediment meta-analysis | Pooled sediment enrichment, Cd/Pb dominance, PCA across Bangladesh rivers | Does not audit DTPA vs total acid digestion, spatial coordinate provenance, or LORO/LOSO ML limits |
| **Pandit et al. (2025)** (`10.1007/s11356-024-34225-6`) | *ESPR* 32(16):10240–10257 (epub 2024); PRISMA review of 55 articles (2001–2020), 10 river-water metals | **Direct competitor to generic review/water exceedance claims** | Treats primary papers as comparable; omits CEE appraisal, filtration phase split, ECR 2023, & HydroRIVERS |
| **Proshad et al. (2025)** (`10.3390/w17050630`) | *Water* 17(5):630; 2007–2022 Bangladesh river-water PMF + Monte Carlo risk | **Direct competitor to Paper 2's water exceedance & MC risk framing** | Lacks ECR 2023 vs 1997 audit, algebraic HPI $1/S_i^2$ proof, HKSJ paired ratios, & HydroRIVERS null model |
| **Hasi et al. (2025)** (`10.1016/j.wmb.2025.100266`) | *Waste Management Bulletin* 3(4):100266; 2010–2024 soil/water/crop/sediment synthesis | Broad multi-matrix overview | Summary-table compilation; rightly excluded from modeling due to unit/centroid distortion |
| **Local Bangladesh ML + SHAP Studies (2024–2026)** | Dhaka rivers/lakes (*PLOS Water*), Sundarbans (*STOTEN*, delisted), coastal sediments | Tree ensembles (RF/XGBoost/CatBoost) + TreeSHAP on local Bangladesh sites | Single-corridor/site models; none test multi-basin LORO/LOSO breakdown or Meyer–Pebesma AOA |
| **Existing *Data in Brief* / *Scientific Data*** | No national SQLite/Parquet HydroRIVERS-snapped Bangladesh river metal corpus found | N/A | Genuine open-data gap **only if** row-level errors (`P10`, `P14`, `P17`, `P18`, `P20`, `P24`) are fixed first |

**Verified Journal & Regulatory Checks:**
- **Clarivate WoS Delistings Confirmed:** *Chemosphere* was delisted from Web of Science Core Collection on **December 16, 2024**, and *Science of The Total Environment (STOTEN)* was placed on hold in Oct 2024 and **delisted in November 2025**. Avoiding both is mandatory.
- **ECR 2023 Schedule 2 & `Mortuza (2024)`:** Online verification confirms `Mortuza (2024)` DOI `10.47853/FAS.2024.e8` (Vol. 27, No. 2, pp. 66–75), and confirms ECR 2023 (S.R.O. No. 53-Law/2023) tightened potable Pb (`0.01 mg/L`), Cd (`0.003 mg/L`), and Ni (`0.05 mg/L`)—though one citation in ECR 2023 summaries notes Cu variations (`1.0–1.5 mg/L`), so the official Bangladesh Gazette PDF of Schedule 2 must be checked and cited directly by page/table.

---

## 3. Best Candidate List Eligible for Publication (COPE Anti-Salami-Slicing Triage)

Submitting Papers 2, 3, and 4 concurrently to Elsevier journals (*Environmental Research*, *Environmental Pollution*, *Data in Brief*) creates **extreme self-overlap / salami-slicing rejection risk**:
- Both Paper 2 and Paper 3 analyze the exact same `162` water metal records, both compute the same `High-Sens (N=97)` vs `Flame-AAS (N=49)` Mann-Whitney test, both compute the same `Water_Phase_Class` split, both present the exact same $1/S_i^2$ HPI critique, and both compute the exact same `2,224`-reach HydroRIVERS `25 km` surveillance deficit.
- Paper 4 duplicates the same PRISMA funnel, the same `High-Sens N=97` Table 3 (`p = 1.37e-12`), and the same HydroRIVERS bar chart.

### Eligible Candidate Ranking (After Deduplicating Scope)

| Rank | Candidate | Target Venue | Publication Verdict | Why It Survives / Fails |
|---:|---|---|---|---|
| **1** | **Paper 3 (`systematic_evidence_map`)** — *Lead Flagship* | ***Environmental Research*** (Elsevier, Q1, Subscription `$0`) or ***Journal of Environmental Management*** | **BEST CANDIDATE — Publish #1 after data & stats repair** | Directly answers *why* Bilal (2023), Shammi (2024), Pandit (2025), and Proshad (2025) cannot be taken at face value: 8-domain CEE appraisal, Flame-AAS LOD bias, 3-tier water filtration split, DTPA vs acid-digest contamination, HPI/RI fragility, and HydroRIVERS coverage gap. |
| **2** | **Paper 2 (`surface_water_synthesis`)** — *Focused Companion or Merged Section* | ***Environmental Pollution*** (Elsevier, Q1, Subscription `$0`) or ***Water Research*** (if deeply strengthened) | **ELIGIBLE #2 — Only if strictly decoupled from Paper 3 (or merged into Paper 3)** | Holds genuine novelty in **ECR 2023 vs ECR 1997 statutory shift**, **algebraic HPI $1/S_i^2$ proof**, **HKSJ paired seasonal meta-analysis**, and **Dijkstra + MC spatial null model**—*provided* Paper 3 drops the duplicated HPI proof, ECR 2023 audit, and water-specific coverage tables (and vice versa for PRISMA/Flame-AAS). |
| **3** | **Paper 4 (`geospatial_data_descriptor`)** | ***Data in Brief*** (Elsevier, Subscription `$0`) or ***Scientific Data*** (waiver needed) | **CONDITIONAL #3 — Submit ONLY after fixing DB bugs + minting Zenodo DOI** | Useful relational SQLite/Parquet/GeoPackage asset once `P10`, `P14`, `P17`, `P18`, `P20`, `P24`, and `Censored_Flag` are repaired. Must remove duplicated statistical hypothesis tests (`Table 3` Mann-Whitney `p`) and serve strictly as technical validation of the dataset. |
| **4** | **Paper 5 (`sediment_spatial_ml`)** | ***Journal of Hazardous Materials*** / ***Ecological Indicators*** | **NOT ELIGIBLE IN CURRENT FORM (Hold / Major Technical Rebuild)** | Fatal flaw: `15` fake `Cd=Cr` rows + `29` duplicate rows + `5` DTPA Cu rows + broken Meyer–Pebesma AOA + planar Euclidean features + `5/6` metals with negative LORO $R^2_{\log}$ yet still publishing 10k-MC `RI` maps. Must pivot to a **methodological negative-result / limits-of-extrapolation paper** (suppressing national `RI` maps!) OR add real river-network routing + external catchment covariates (e.g., HydroATLAS, population density, industrial/land-use rasters). |
| **—** | `paper_1_stoten`, `paper_6_soil_crop`, `conf_1`, `conf_2` | N/A | **RETAIN AS `[RETIRED]`** | Rightly retired due to data leakage, Hasi corruption, overlap, and STOTEN delisting. |

---

## 4. Brutal Weakness Review Per Candidate

### Candidate 1: `systematic_evidence_map` (Paper 3)
1. **Unreproducible / incomplete PRISMA 2020 compliance:** `prisma_screening_records.csv` only stores 16 summary count rows (`1,420 -> 28`); reviewers expecting PRISMA 2020 Item 16b will demand the list/bibliography of the 46 excluded full-text articles with per-article exclusion reasons.
2. **Broken meta-regression:** L2-penalized `LogisticRegression(C=10.0)` with cluster bootstrap on `k=9–12` studies produces `OR = 33.95 [5.00–829.59]` and `OR = 71.52 [0.96–1068.50]`. This looks like severe separation/overfitting to any biostatistician.
3. **Single-curator bias:** For a systematic review claiming CEE/ROSES rigor in *Environmental Research*, single-person extraction and appraisal (`Verification_Status = ...pending`) is a classic desk-reject / major-revision trigger.
4. **Corrupted underlying counts:** `P18`, `P20`, `P24`, `P14`, `P10`, and `P17` errors distort sample sizes (`N=557`), `High-Sens N=97` (`10` duplicate rows from `P18`), and sediment Cd enrichment (`97.0%` includes `P10`'s `15` copied Cr values).
5. **COPE overlap with Paper 2:** Currently reprints Paper 2's HPI critique, High-Sens vs Flame-AAS table, 3-tier water phase stats, and 2,224-reach HydroRIVERS coverage table.

### Candidate 2: `surface_water_synthesis` (Paper 2)
1. **Small `N` after deduplication:** Removing `16` duplicate rows (`P18`: 10, `P20`: 3, `P11`: check if identical values are truly distinct sites in PDF) shrinks metal records from `162` to `~149` across only `12` studies (`10` with Pb).
2. **Underpowered seasonal meta-analysis (`k = 3–5`):** All HKSJ 95% CIs span unity, meaning the paper spends a major section reporting statistically inconclusive seasonal ratios—though the tripartite pre-monsoon Arsenic finding (`N=41`) is interesting if verified free of study confounding.
3. **Hardcoded discrepancies & dead/unreproducible links:** Line 383 hardcodes stale `3,841.9 km / 1,890 segments`; `reproduce.py` reads unregenerated CSVs (`supplement_s1_studies.csv` still carries `10.47853/FAS.2024.e8` fine, `supplement_s0` still says `Paper 1 / STOTEN`); L423 uses `anonymous.4open.science`.
4. **ECR 2023 Schedule 2 legal nuance:** Must explicitly cite the exact gazette table/page of S.R.O. No. 53-Law/2023 (Schedule 2 vs Schedule 3) to confirm every single threshold (`Cu = 1.5` vs `1.0`, `Ni = 0.05`, `Pb = 0.01`, `Cd = 0.003`).

### Candidate 3: `geospatial_data_descriptor` (Paper 4)
1. **Cannot publish corrupted data:** Publishing `P10` (`Cd=Cr`), `P14` (3× cloned), `P18` (2× cloned Winter), `P20`/`P24` (mean-cloned), `P17` (DTPA Cu/Zn), and missing `Censored_Flag` in a *Data in Brief* article guarantees post-publication errata or retraction.
2. **Missing live Zenodo DOI** and circular ETL (`normalize_database_and_spatial_identities.py` does not rebuild from raw Excel/source tables).
3. **Unnecessary inferential statistics (`Table 3`):** *Data in Brief* wants technical data validation (schema, unit verification, missingness, non-detects, coordinate snapping error), not hypothesis-testing overlap with Paper 3.

### Candidate 4: `sediment_spatial_ml` (Paper 5)
1. **Garbage-in, garbage-out targets:** `15` `P10` rows (`Cd=Cr`), `29` duplicated rows (`P14`, `P18`, `P24`), and `5` DTPA `Cu` rows (`P17`) invalidate the benchmark, SHAP, and Monte Carlo `RI` results.
2. **Model failure masked by optimistic framing:** After deduplication, unique sediment coordinates drop to `~37` across `8` rivers and `11` studies. `RiverMean` beats ML on `Pb` and `As` in grouped CV, and **all 11 models fail out-of-basin (`LORO < 0`) for 5 of 6 metals**. Projecting `10,000-MC` Hakanson `RI` onto `17,343` reaches—including basins never seen in training—using a model whose primary risk driver (`Cd`) has `LORO = -0.2473` and `LOSO = -0.3130` is invalid.
3. **Flawed AOA & non-topological features:** `compute_aoa_dissimilarity` omits CV-fold nearest-neighbor exclusion (`Meyer & Pebesma 2021`), uses `sqrt(w_j)` weights, and relies on planar Euclidean hub distances rather than HydroRIVERS upstream/downstream network distance or HydroATLAS catchment land-use/population covariates.
4. **Orphan `HASI2025100266` entry** still present in `references.bib`.

---

## 5. Roadmap to Publication-Ready Manuscripts (Valid, Authentic Results)

### Phase 0: Mandatory Data & Pipeline Repair (Do This Before Touching Any Manuscript)
1. **Re-audit all 28 PDFs into a clean raw-to-processed ETL (`P01–P28`):**
   - Fix `P10` `Cd` values directly from [P10_Nur_E_Alam_et_al_2022_Karnaphuli.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P10_Nur_E_Alam_et_al_2022_Karnaphuli.pdf) Table 2 (`0.77–1.17 mg/kg`).
   - Separate `P17` DTPA-extractable `Cu, Zn` into `Cu_DTPA_mg_kg` / `NaN` in total-acid columns (`Cu_mg_kg_dw`, `Zn_mg_kg_dw`).
   - Remove exact synthetic duplicates (`P14`: keep 8 station rows, mark season = `Annual/Mean`; `P18`: keep 20 rows [10 Summer + 10 Winter] per matrix; `P20`: keep 2 seasonal means; `P24`: keep 1 study mean).
   - Add explicit `Censored_Flag` (`0`/`1`) and `LOD_mg_L` / `LOD_mg_kg` columns; properly handle `P06` (`0.99×LOD`), `P11` (`BDL`), `P04`, and `P08` non-detects via Kaplan-Meier / ROS or explicit sensitivity bounds (`0`, `LOD/2`, `LOD`).
   - Make `normalize_database_and_spatial_identities.py` read deterministically from a clean versioned source table (`data/raw/`) rather than mutating `data/processed/` in place, and add `unittest` assertions for **zero duplicate `(Station_UID, Season, Sample_Type)` metal vectors** and **`Cd != Cr`**.

### Phase 1: Fix Statistical & Spatial-ML Engines
2. **Repair Paper 3 Meta-Regression ([run_meta_regression.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/studies/systematic_evidence_map/run_meta_regression.py)):**
   - Replace penalized `LogisticRegression(C=10)` on clustered rows with a proper **binomial-normal GLMM / random-effects proportion meta-regression (`metafor` or Python `statsmodels` GEE / exact study-level proportion regression with Firth bias-reduction or univariate/bivariate moderators)** so separation CIs (`[0.96–1068.50]`) disappear.
   - Generate a true article-level `full_text_excluded_studies.csv` (listing all 46 excluded full-text citations and reasons) to satisfy PRISMA 2020 Item 16b.
3. **Repair Paper 2 Reproduction ([reproduce.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/studies/surface_water_synthesis/reproduce.py)):**
   - Generate `supplement_s1_studies.csv` and `priority_future_monitoring_stations.csv` dynamically inside `reproduce.py`.
   - Replace hardcoded `3,841.9 km / 1,890 segments` in `main.tex` L383 with `\UnsampledLengthTwentyFiveKm` and `\UnsampledCountTwentyFiveKm` macros, unify GitHub URLs, and verify every threshold against the official Bangladesh Gazette PDF of ECR 2023 Schedule 2.
4. **Repair Meyer–Pebesma AOA & Reframe Paper 5 ([metrics.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/features/metrics.py), [train_and_benchmark.py](file:///Users/rohansmac/Documents/projects/heavy-metal/src/studies/sediment_spatial_ml/train_and_benchmark.py)):**
   - Fix `compute_aoa_dissimilarity` to match Meyer & Pebesma (2021) exact equations: `w_j` (not `sqrt(w_j)`), $\bar{d}$ over all pairwise training distances, and **cross-validated fold-excluded training `DI`** (`folds` parameter matched to `CoordGrouped_5Fold` / `LORO` / `LOSO`).
   - Remove `HASI2025100266` from `sediment_spatial_ml/references.bib`.
   - **Critical strategic pivot for Paper 5:** Recompute all benchmarks on the deduplicated, `P10`/`P17`-repaired sediment dataset (`N ≈ 99` rows). Do **not** publish national 10k-MC `RI` maps for metals whose `LORO` $R^2_{\log} \le 0$. Either:
     - *(Option A — Fast & Honest)* Reframe Paper 5 strictly as a **spatial-validation & negative-transferability methodology study** proving why literature-compiled HydroRIVERS ML cannot safely generate national `RI` maps in point-source deltas (retaining `RI` only for strictly validated in-domain reaches if `LORO > 0`, or strictly as an error-inflation demonstration), **OR**
     - *(Option B — High-Impact Predictive Paper)* Enrich reaches with **HydroATLAS catchment covariates** (upstream urban fraction, population density, industrial land cover, soil clay/SOC) and **along-network downstream decay distance** from industrial outfalls, then re-test whether `LORO` becomes positive.

### Phase 2: Resolve COPE Overlap & Execute Submission Sequence
5. **Eliminate cross-manuscript overlap (Mandatory before submitting):**
   - **Recommended consolidation:** Keep **3 clean, non-overlapping publications** instead of 4 overlapping ones—or strictly partition:
     - **Submit #1 — Paper 3 (`systematic_evidence_map` -> *Environmental Research*):** Complete PRISMA 2020 + 8-domain CEE appraisal (with 2nd-reviewer dual-audit sign-off on at least a 100% or 30% calibrated subset + Cohen's $\kappa$), analytical comparability (Flame-AAS vs GF-AAS/ICP-MS, 3-tier water phase, DTPA vs total acid sediment), and national HydroRIVERS surveillance deficit. **Remove** the HPI algebraic proof and ECR 2023 statutory tables (cite Paper 2).
     - **Submit #2 — Paper 4 (`geospatial_data_descriptor` -> *Data in Brief*):** Mint the live **Zenodo DOI** on the repaired database first (`zenodo_heavy_metal_database_v1.0.0.zip`), remove inferential `Table 3` Mann-Whitney tests, and keep strictly to schema, unit harmonization, non-detect flags, and UTM 45N HydroRIVERS snapping metrics.
     - **Submit #3 — Paper 2 (`surface_water_synthesis` -> *Environmental Pollution*):** Focus exclusively on **ECR 2023 Schedule 2 vs ECR 1997 regulatory shift**, the **mathematical $1/S_i^2$ HPI decomposition + HEI/HQ alternative**, **paired HKSJ seasonal contrasts + tripartite pre-monsoon As**, and the **Dijkstra + 1,000-MC HydroRIVERS spatial null model**. **Remove** PRISMA screening narrative and duplicated Flame-AAS tables (cite Paper 3/Paper 4). *(Alternative: merge Paper 2's HPI proof + ECR 2023 audit into Paper 3 if you want one bulletproof *Environmental Research* / *Water Research* flagship rather than risking desk-rejection for companion overlap.)*
     - **Submit #4 — Paper 5 (`sediment_spatial_ml` -> *Journal of Hazardous Materials* / *J. Env. Manage.*):** Submit **only after** `P10`/`P14`/`P17`/`P18`/`P24` fixes, true CV-fold Meyer–Pebesma AOA, and Option A or Option B validation rebuild are completed.
6. **Human Pre-Flight Governance:**
   - Replace `Author One/Two/Three`, institutional placeholders, and `anonymous.4open.science` across all `.tex`, `.md`, and `.zenodo.json` files; add ORCIDs, CRediT roles, dual-reviewer $\kappa$ verification in `study_extraction_evidence.csv`, and COPE companion disclosures in cover letters; select **Subscription / Green OA (`$0` APC)** on Elsevier Editorial Manager unless APC funds are secured.