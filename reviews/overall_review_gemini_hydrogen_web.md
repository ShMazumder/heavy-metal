This repository (`ShMazumder/heavy-metal`, audited at commit `68de2e4`) has already undergone a major internal cleanup that retired four flawed drafts (`paper_1_stoten`, `paper_6_soil_crop_bioaccumulation`, `conference_1_igarss`, `conference_2_water`), dropped a unit-corrupted external dataset (`Hasi et al., 2025`), repaired `P22`/`P23` and `P18`/`P26` provenance errors, and rebuilt a four-paper portfolio around a relational SQLite/Parquet database (`28` studies, `557` assays, `222` physical stations, `89` HydroRIVERS-snapped sites).

Despite that cleanup, **none of the four active manuscripts can be submitted as-is**, and the repository's own `docs/audits/brutal_repository_audit_and_roadmap.md` understates several severe methodological and peer-review vulnerabilities.

---

### 1. Brutal Forensic Repository Audit

#### What Is Genuine & Verified

* **Relational Database & Snapping Integrity:** `data/processed/heavy_metal.db` (`8` tables, `2` views) and its CSV/Parquet exports pass all `8` schema, foreign-key (`Station_UID`), bounding-box, and `EPSG:32645` UTM Zone 45N snapping checks (`222` stations; `89` georeferenced across `62` unique coordinates; `268` water rows across `17` studies; `289` sediment rows).
* **Authentic Regulatory & Analytical Findings:** In `surface_water_synthesis`, the Bangladesh **ECR 1997 vs. ECR 2023** Lead exceedance jump (`34.9%` to `85.6%`), the algebraic dominance of Cd (`60.2%`) and Pb (`18.1%`) in Prasad & Bose HPI (`1/S_i^2` weighting; Spearman $\rho = 0.976$ with HEI), and the Flame-AAS vs. High-Sens (`GF-AAS`/`ICP-MS`/`HG-AAS`, $N=97$) divergence (`0.1500` vs. `0.0200 mg/L`, $p = 1.37 \times 10^{-12}$) are mathematically sound and reproducible from `results.json`.
* **Retired Slop & Indexing Traps:** Retiring `paper_1_stoten` (leaky `KFold`) and `paper_6_soil_crop_bioaccumulation` (`75.5%` division-median imputation) was necessary, as was removing *Chemosphere* (delisted from Clarivate Web of Science on December 16, 2024) and *Science of The Total Environment* (STOTEN; delisted from Web of Science on November 18, 2025) from target venues.

#### Unresolved Blockers & Hidden Weaknesses Found in Code/Data

1. **Placeholder Authorship & CRediT Contradiction:** All four active `main.tex` files, cover letters, and `.zenodo.json` contain `Author One`, `Author Two`, `Author Three`, `University Name`, `Technical University`, `author.one@university.edu`, and empty ORCIDs. Worse, `manuscripts/systematic_evidence_map/main.tex` credits `Author Two` with *Data Extraction* and *Quality Assessment* while `study_extraction_evidence.csv` and `geospatial_data_descriptor/main.tex` explicitly state the audit was **single-curator** (`dual-reviewer CEE sign-off pending`).
2. **Broken Default Test Environment:** Running `python3 -m unittest discover -s tests -v` fails with `ModuleNotFoundError: No module named 'sklearn'` in `tests/test_prediction_model.py` because ML dependencies are isolated to an uncommitted `.venv` rather than handled gracefully or documented in CI.
3. **Unminted Zenodo DOI:** `manuscripts/geospatial_data_descriptor/main.tex` still states `DOI: pending minting upon repository deposition`, blocking submission of Paper 4.
4. **Aggregate-Only PRISMA Log (`16` rows):** `data/processed/prisma_screening_records.csv` only stores stage-level summary counts (`1,420` identified $\rightarrow$ `838` screened $\rightarrow$ `74` full-text $\rightarrow$ `28` included), not a citation-level screening table of the `46` excluded full-text papers.

---

### 2. Verified Comparative Literature Study (Web / Google Scholar / Scopus)

Every competing synthesis below was verified against Crossref, PubMed, Springer, Elsevier, MDPI, Taylor & Francis, or journal records:

| Published Work | Verified Venue & Year | Scope & Method | Overlap vs. Repository Differentiation |
| --- | --- | --- | --- |
| **Islam et al. (2018)** | *IJERPH* 15(12):2825 | Narrative/critical review of soil, water, and food metals in Bangladesh | Descriptive only; no PRISMA/CEE appraisal, ECR 2023 audit, or HydroRIVERS topology. |
| **Bilal et al. (2023)** | *ESPR* 30(40):91710–91728 | 20-year PRISMA review & risk meta-analysis of Bangladesh surface waters | Pools concentrations; lacks ECR 2023 statutory shift, $1/S_i^2$ HPI proof, or spatial null modeling. |
| **Shammi et al. (2024)** | *Soil & Sediment Contam.* 33(8):1269–1295 | Meta-analysis of Bangladesh river sediments (1998–2021) | Summarizes CF/PERI (Cd/Pb dominance); no river-network ML transferability or AOA testing. |
| **Kumar et al. (2024)** | *ESPR* 31(28):40958–40975 | Multi-landscape synthesis (143 articles) across soil, water, sediment, and food | Broad descriptive synthesis; does not stratify Flame-AAS vs. ICP-MS/GF-AAS or 3-tier water filtration. |
| **Proshad et al. (2024)** | *STOTEN* 951:175746 | Machine learning (ERT/LISA) on Sundarbans mangrove sediments | Single-ecosystem primary study; no cross-basin LORO/LOSO stress test or national AOA masking (and STOTEN was later delisted). |
| **Pandit et al. (2025)** | *ESPR* 32(16):10240–10257 | PRISMA review (55 articles, 2001–2020) of 10 river-water metals + PCA | **Direct competitor to Paper 3.** Paper 3 differentiates only through 8-domain CEE quality scoring, Flame-AAS truncation quantification, and filtration-phase auditing. |
| **Proshad et al. (2025)** | *Water* 17(5):630 | Overview of Bangladesh surface river water metals with PMF + Monte Carlo risk | **Direct competitor to Paper 2.** Paper 2 differentiates sharply via ECR 1997 vs. 2023 compliance shift, HPI $1/S_i^2$ algebraic critique, and HydroRIVERS coverage null model. |
| **Das et al. (2025)** | *Toxics* 13(9):803 | Critical review of heavy metals & microplastics in Buriganga and Dhaleshwari | Restricted to two Dhaka-corridor rivers; does not address national spatial bias or analytical bias. |
| **Hasi et al. (2025)** | *Waste Mgmt. Bull.* 3(4):100266 | Multi-matrix synthesis of soil, water, plants, and river sediments | Broad narrative/table compilation; lacks station-level SQLite/HydroRIVERS harmonization. |
| **Hoque et al. (2026)** | *J. Glob. Ecol. Environ.* 22(4):174–195 | PRISMA 2020 + ROSES systematic evidence map of **204** Bangladesh river effluent studies | **Newly identified 2026 competitor** missing from the repo's comparative table. Already documents the Dhaka/Buriganga spatial bias (44% Dhaka, 42 Buriganga studies) using a 7-item abstract checklist, though it lacks full-text 8-domain QA, analytical LOD/filtration stratification, and HydroRIVERS null modeling. |

---

### 3. Eligible Candidate List & Brutal Peer Review

All four active manuscripts are structurally complete, but each carries distinct peer-review risks:

#### Candidate 1: `surface_water_synthesis` (Paper 2 — *Environmental Pollution*)

* **Core Strength:** Sharpest, most defensible **original analytical findings** that no competitor (`Pandit et al., 2025`; `Proshad et al., 2025`) has published: ECR 1997 vs. 2023 Lead exceedance jump (`34.9%` $\rightarrow$ `85.6%`), $1/S_i^2$ HPI weight collapse (`78.3%` on Cd+Pb), 3-tier filtration audit (`Pre_Acid_045um_Dissolved` $N=87$, `89.7%` WHO Pb exceedance), and HydroRIVERS `1,000`-run spatial null model (`17.0%` vs. `38.2%`, $p \le 0.001$).
* **Brutal Weaknesses:**
1. **Small Sample & Paired-Study Power:** Only `12` metal studies (`162` rows across `23` unique coordinates). Paired seasonal HKSJ ratios rely on $k=2\text{–}4$ studies with CIs spanning unity (As `1.43 [0.60–3.41]`; Pb `1.28 [0.56–2.95]`), making seasonal dilution inconclusive.
2. **Single-Curator Extraction:** Lacks independent dual-reviewer verification.
3. **Exclusion of Gray Literature:** Omits DoE/BWDB/DPHE statutory monitoring archives.



#### Candidate 2: `systematic_evidence_map` (Paper 3 — *Environmental Research*)

* **Core Strength:** First 8-domain CEE appraisal + PRISMA 2020/ROSES synthesis across `28` primary PDFs (`557` assays), quantifying Flame-AAS inflation (`1.7x–7.9x`) and `60.7%` LOD omission.
* **Brutal Weaknesses:**
1. **Severe Inclusion Shrinkage (`28` studies vs. `55`–`204` in competitors):** Reviewers will question why only `28` studies survived when `Pandit et al. (2025)` analyzed `55` and `Hoque et al. (2026)` mapped `204`—especially since `prisma_screening_records.csv` lacks the citation-level list of the `46` excluded full-text articles.
2. **Over-Parameterized Meta-Regression (`meta_regression_results.csv`):** Fitting `5` parameters (intercept + `4` covariates) on $K = 9\text{–}12$ study clusters yields confidence intervals spanning 3–4 orders of magnitude (e.g., As `Is_High_Sens` OR `71.52 [0.96–1068.50]`; Cr `Is_Urban_Corridor` OR `33.95 [5.00–829.59]`), with only `1/20` tests below $p=0.05$.
3. **Single-Reviewer Appraisal + CRediT Mismatch:** CEE/PRISMA standards strongly expect dual independent reviewers with Cohen's $\kappa$, and `main.tex` currently contradicts `study_extraction_evidence.csv` on `Author Two`'s role.



#### Candidate 3: `sediment_spatial_ml` (Paper 5 — *Journal of Hazardous Materials*)

* **Core Strength:** Honest spatial-CV architecture (`CoordGrouped_5Fold`, `LORO`, `LOSO`, `ForwardTime_2016Plus`) and Meyer–Pebesma AOA masking (`31.15%` sediment vs. `0.23%` water).
* **Brutal Weaknesses (Fatal at *JHM* as Currently Framed):**
1. **Negative Cross-River Generalization (`LORO`):** In `cv_benchmark_all_models.csv`, **5 of 6 metals have negative LORO `R2_log**` (`As = -0.1772`, `Cd = -0.1020`, `Cr = -0.1480`, `Cu = -0.2757`, `Pb = -0.1758`)—meaning the ML models perform **worse than predicting the training mean on unseen rivers**. Even `Ni` (`R2_log = 0.3518`) has negative native-scale `R2_native = -0.0079`.
2. **Contradictory National Monte Carlo Risk Projection:** Projecting a 10,000-iteration correlated Monte Carlo Håkanson Risk Index (`RI = 463.25`, $\Pr(RI \ge 600) = 0.3579$) across `17,343` unseen HydroRIVERS reaches using models trained on `37` unique coordinates that fail LORO for 5/6 metals is scientifically indefensible at a top Q1 journal (*JHM*, IF ~10.6, ~14% acceptance).



#### Candidate 4: `geospatial_data_descriptor` (Paper 4 — *Data in Brief*)

* **Core Strength:** Clean, reproducible SQLite/Parquet/GeoPackage schema and UTM 45N snapping.
* **Brutal Weaknesses:** Small dataset (`557` rows, `62` unique coordinates), unminted Zenodo DOI, and single-curator provenance.

#### Retired Candidates (`archive/manuscripts/`)

`paper_1_stoten`, `paper_6_soil_crop_bioaccumulation`, `conference_1_igarss`, and `conference_2_water` are rightly retired and ineligible for submission.

---

### 4. Best Candidate for Journal Submission

* **Top Recommendation: `surface_water_synthesis` (Paper 2) $\rightarrow$ *Environmental Pollution* (Elsevier, Q1 SCIE, IF ~7.2–8.0, SJR `2.022`, $0 Subscription option).**
* *Why Paper 2 beats Paper 3 right now:* Paper 3's `28`-study corpus and `16`-row aggregate PRISMA log are highly vulnerable to comparison against `Pandit et al. (2025)` (`55` studies) and `Hoque et al. (2026)` (`204` studies), plus its meta-regression is severely underpowered ($K=9\text{–}12$) and lacks dual-reviewer $\kappa$. By contrast, Paper 2's core contributions—the **ECR 1997 vs. 2023 statutory shift**, the **HPI $1/S_i^2$ algebraic collapse**, the **0.45 µm filtration stratification**, and the **HydroRIVERS Monte Carlo spatial null model**—are original, mathematically airtight, and far less sensitive to single-curator critique.
* *Backup venues for Paper 2:* *Environmental Monitoring and Assessment* or *Science of Water* / *Environmental Science and Pollution Research*.


* **Second-Stage Submission: `systematic_evidence_map` (Paper 3) $\rightarrow$ *Environmental Research* (Elsevier, Q1 SCIE, IF ~8.2, SJR `1.836`, $0 Subscription option)** — *only after* adding a full excluded-studies table, dual-reviewer $\kappa$ check, and simplifying the meta-regression.
* **Third-Stage Submission: `geospatial_data_descriptor` (Paper 4) $\rightarrow$ *Data in Brief* (Elsevier, ESCI/Scopus, IF ~1.9–2.8)** — immediately after minting the Zenodo DOI and pairing it with Paper 2/3.
* **Hold / Reframe: `sediment_spatial_ml` (Paper 5)** — Do **not** submit to *Journal of Hazardous Materials* as a national risk-prediction paper while 5/6 metals fail LORO. Either reframe it explicitly as a **methodological negative-result & AOA diagnostic** for *Environmental Modelling & Software* / *Ecological Indicators* (removing the 17,343-reach multi-metal `RI` projection), or expand the sediment dataset substantially before targeting *JHM*.

---

### 5. Roadmap to a Publication-Ready Manuscript (Priority: Paper 2 $\rightarrow$ Paper 3)

1. **Pre-Flight Governance (All Active Papers, Day 1):**
* Replace all `Author One`/`Two`/`Three`, `University Name`, `Technical University`, `author.one@university.edu`, and empty ORCID fields across `.zenodo.json`, `main.tex`, and `cover_letter_*.md`.
* Align CRediT author roles with actual provenance (fix the `Author Two` contradiction in Paper 3).
* Upload `zenodo_heavy_metal_database_v1.0.0.zip` to Zenodo, mint the permanent DOI, and embed it in Paper 4 and Data Availability statements.


2. **Hardening Paper 2 (*Environmental Pollution*, Target #1):**
* Add a concise comparison paragraph citing **`Hoque et al. (2026)`** alongside `Pandit et al. (2025)` and `Proshad et al. (2025)` to show awareness of the latest 2026 evidence-map literature.
* Explicitly frame the paired seasonal HKSJ analysis ($k=2\text{–}4$) as exploratory/non-conclusive power evidence, keeping the spotlight on ECR 2023, HPI weighting, filtration/LOD bias, and HydroRIVERS coverage.
* Optionally perform a 25%–50% independent co-author spot-check of the `12` metal water studies (`N=162`) and log the agreement rate in `audit_log.csv`.


3. **Hardening Paper 3 (*Environmental Research*, Target #2):**
* Export the **74 full-text screened citations** with individual exclusion reasons as a Supplementary Table (closing the `16`-row PRISMA log gap).
* Conduct a dual-reviewer CEE appraisal on at least a 30%–100% subset of the `28` studies and report Cohen's $\kappa$.
* Drop the 4-covariate regularized logistic meta-regression (which produces `1000+` OR upper bounds on $K=9\text{–}12$ studies) in favor of univariable / two-predictor exact or cluster-adjusted models, or report it strictly as an underpowered sensitivity check.


4. **Fixing Paper 5 (`sediment_spatial_ml`) Before Any Submission:**
* Remove the `17,343`-reach within-AOA `RI = 463.25` Monte Carlo projection (or restrict spatial prediction strictly to `Ni`/`Cu` where `LOSO > 0.35`, explicitly warning that `Pb`, `Cr`, `Cd`, and `As` cannot be transferred across rivers).
* Fix `tests/test_prediction_model.py` to skip cleanly with an informative message when optional ML packages are absent outside `.venv`.