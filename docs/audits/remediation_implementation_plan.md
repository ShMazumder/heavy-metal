# Master Remediation & Publication Implementation Plan

**Governing Review Synthesis:** [reviews/review_synthesis_and_feedback.md](../../reviews/review_synthesis_and_feedback.md)  
**Companion Strategic Assessment:** [docs/audits/remediation_implementation_plan_chatgpt.md](remediation_implementation_plan_chatgpt.md)  
**Baseline Commit:** `68de2e4`  
**Objective:** Eliminate all verified primary-data corruptions, pseudoreplication, statistical/AOA defects, reproducibility breaks, and COPE salami-slicing risks so the surviving manuscripts are genuinely defensible at peer review.

---

## Execution Order & Hard Gates

```text
[Phase 0: Immutable Freeze, Raw-to-Processed ETL & PDF Re-Audit]
       │  (Gate: SHA-256 manifest, 0 duplicate rows, P10/P17 fixed, Censored_Flag, 2nd-reviewer kappa)
       ▼
[Phase 1: Authoritative Number Ledger, Statistical, Meta-Regression & AOA Code Fixes]
       │  (Gate: canonical Meyer-Pebesma AOA, cluster-aware stats, zero static CSV reads, unified denominators)
       ▼
[Phase 2: Portfolio Restructuring & Submission Sequence (Anti-Salami-Slicing)]
       │  (Gate: Live Zenodo DOI -> Flagship Water/Comparability Paper + DiB Co-submission -> ML Paper)
       ▼
[Phase 3: Verified Scopus/WoS/Scholar Refresh (Dec 2026) & Automated CI Gates]
       │  (Gate: `make all` passes in clean venv + value-level regression tests pass)
       ▼
[Phase 4: Pre-Submission Human Governance & Portal Upload]
```

---

## Phase 0 — Provenance Freeze, Primary Data & ETL Repair (`src/database/`, `data/`)

### 0.0 Immutable Provenance Freeze & Number-to-Source Ledger
- Create a tagged baseline commit before edits and generate a `SHA-256` manifest covering `data/raw/*` and `literature/primary/P01–P28.pdf`.
- Lock Python and package versions (`pip freeze` / exact `requirements.txt` parity for CI and local `.venv`).
- Maintain a machine-readable **Authoritative Number Ledger** reconciling all previously conflicting denominators before touching any `.tex` file:
  - `557` total database records (`289` sediment + `162` water metal + `106` bulk physicochemical) vs. **`451` trace-metal records** (`289` sediment + `162` water)—never label `557` as "heavy metal assays";
  - Complete-case counts (`Cd = 269` in Paper 4 Table 2 vs `289` total sediment rows) documented explicitly per metal;
  - Unique coordinates (`62` post-audit vs stale `58` in README) and ECR 1997 vs 2023 Lead exceedance (`34.9%` vs stale `57.5%`) regenerated from one script;
  - Coverage metrics (`21.8%` / `23.8%` / `76.2%` / `83.0%` / `89.0%`) strictly separated by population (Combined vs Water vs Sediment) and metric (Haversine vs Dijkstra).

### 0.1 Break Circular In-Place Mutation
- **Problem:** `src/database/normalize_database_and_spatial_identities.py` reads from and overwrites `data/processed/*.csv` instead of building cleanly from immutable inputs.
- **Implementation:**
  1. Treat `data/raw/Final_Data_Table.xlsx` (plus an explicit, version-controlled `data/raw/pdf_errata_overrides.csv` or JSON patch file documenting every primary-PDF correction with page/table provenance) as the **sole read-only input**.
  2. Refactor `src/database/normalize_database_and_spatial_identities.py` to build `master_harmonized`, `water_data`, `sediment_data`, `stations`, `studies`, `station_hydrorivers_matched`, `study_extraction_evidence`, and `heavy_metal.db` cleanly from `data/raw/` into `data/processed/`.
  3. Preserve raw-extracted values alongside harmonized values (`Value_Original`, `Unit_Original`, `Conversion_Factor`, `Basis` [`dry_weight` / `dissolved_045um` / `total_recoverable` / `dtpa`]).

### 0.2 Fix Verified PDF-to-Database Corruptions
- **`P10` (`Nur-E-Alam et al., 2022`, Karnaphuli):** Replace the `15` copied `Cr` values (`33.91–65.47 mg/kg`) in `Cd_mg_kg_dw` with the true PDF Table 2 `Cd` values (`0.77–1.17 mg/kg`, mean `0.94`: S1 `1.05`, S2 `0.92`, S3 `0.95`, S4 `0.81`, S5 `0.77`, S6 `0.94`, S7 `1.02`, S8 `1.17`, S9 `0.99`, S10 `0.93`, S11 `1.06`, S12 `0.77`, S13 `0.93`, S14 `0.96`, S15 `0.77`).
- **`P17` (`Acharjee et al., 2022`, Surma):** Move `P17` DTPA-extractable `Cu` (`0.25–1.33 mg/kg`) and `Zn` (`0.02–0.16 mg/kg`) out of total-acid columns `Cu_mg_kg_dw` / `Zn_mg_kg_dw` (set to `NaN` in total-acid columns; store in `Cu_DTPA_mg_kg_dw` / `Zn_DTPA_mg_kg_dw` or tag `Digestion_Protocol = DTPA_Bioavailable` and filter strictly before total-metal aggregation and ML).
- **Remove Synthetic Pseudoreplication / Cloned Rows:**
  - `P14` (`Islam et al., 2017`, Paira): Collapse the `24` duplicated seasonal rows back to the `8` published station rows (`S1–S8`) with `Season = Annual/Mean`.
  - `P18` (`Ali et al., 2021`, Kirtankhola): Remove the `10` duplicated `2019 Winter` water rows and `10` duplicated `2019 Winter` sediment rows (keeping the true `20` Summer + Winter rows per matrix published in PDF Tables 1–2).
  - `P20` (`Proshad et al., 2021`, Rupsa): Collapse the `5` cloned rows back to the `2` published seasonal means (`Dry`, `Wet`) in PDF Table 1.
  - `P24` (`Kubra et al., 2022`, Rupsa): Collapse the `4` cloned rows back to `1` study mean record (`29.21, 43.20, 1.80, 5.18 mg/kg`).
  - Re-verify `P06` (`0.00297`, `0.00495`, `0.00792`) and `P11` (`0.083`, `BDL`) directly against PDF tables (`P06` Table 2, `P11` Table 1) so no silent duplication or unflagged substitution remains.

### 0.3 Add Explicit Censoring & Method Provenance Columns
- Add `Censored_Flag` (`0`/`1`), `LOD_Value`, `LOD_Unit`, and `Non_Detect_Rule` (`Reported_BDL`, `Substituted_Half_LOD`, `Substituted_0.99_LOD`, `Zero_Entered`, `Detected`) to `water_data` and `sediment_data`.
- Reconcile `Analytical_Instrument_Class` strictly from **stated analytical technique** in primary PDF methods text (remove brand-name substring inference like `'Agilent'` / `'Spectro'` in `build_features.py` L48 and `reproduce_evidence_map.py` L220). Confirm `P11` (`Flame-AAS` vs `GF-AAS` per element) directly in `P11.pdf`.
- Verify every ECR 2023 Schedule 2 & Schedule 3 limit (`Pb, Cd, Ni, Cr, As, Cu, Zn`) directly against the official Bangladesh Gazette PDF (`S.R.O. No. 53-Law/2023`) and archive the exact page/table citation in `src/common/benchmarks.py`.

---

## Phase 1 — Statistical, Meta-Regression & Spatial-ML Code Fixes (`src/`)

### 1.1 Study-Clustered & Censored Statistics (`src/studies/surface_water_synthesis/reproduce.py`)
- **Stop reading static outputs:** Generate `supplement_s1_studies.csv`, `supplement_s0_study_reconciliation.csv`, and `priority_future_monitoring_stations.csv` dynamically inside `reproduce.py` from `data/processed/heavy_metal.db` and `hydrorivers_bangladesh.gpkg` (removing stale `"Paper 1 / STOTEN"` strings).
- **Cluster-aware instrument & fraction tests:** Replace naive row-level `mannwhitneyu` (`geospatial_data_descriptor` Table 3 / `reproduce_evidence_map.py`) with study-level summaries, linear mixed-effects / cluster-bootstrap / GEE models on $\log_{10}(\text{concentration})$ adjusting for `Water_Phase_Class`, river corridor, and `Study_ID` clustering. Clearly distinguish observational cross-study associations from causal instrument effects.
- **Censored-data sensitivity:** Implement Regression on Order Statistics (ROS) or bounded `[min_exceed, max_exceed]` censoring intervals (`0` vs `LOD/2` vs `LOD`) for elements with `BDL` records (`P04, P06, P08, P11, P22`).
- **Fix spatial polygon clipping:** Use Shapely/GeoPandas (`data/raw/bangladesh_boundary.geojson`) rather than `matplotlib.path.Path(poly[0])` so enclaves/holes and line-intersection checks are exact, and sync `results_macros.tex` for **all** numbers (eliminating hardcoded `3,841.9 km / 1,890 segments` in `surface_water_synthesis/main.tex` L383).

### 1.2 Fix Meta-Regression & PRISMA Reproducibility (`src/studies/systematic_evidence_map/`)
- **Replace penalized logistic regression (`run_meta_regression.py` L187):** Remove `LogisticRegression(C=10.0)` with 5 parameters on `K = 9–12` clusters. Replace with:
  - Random-effects meta-regression on logit-transformed study proportions (DerSimonian–Laird / REML with Hartung–Knapp adjustment and single/bivariate moderators where $K \ge 10$), OR cluster-robust GEE / Firth-penalized univariable models, explicitly reporting $K$, $\tau^2$, $I^2$, and small-sample warnings.
- **Record-level PRISMA 2020 export:** Replace the hardcoded 16-row `prisma_records` list in `normalize_database_and_spatial_identities.py` with:
  - Archived database query strings, execution timestamps (updated through **December 2026**), and deduplicated screening exports;
  - `prisma_fulltext_excluded.csv` listing all **excluded full-text articles** (DOI/title/year + primary exclusion code) to satisfy PRISMA 2020 Item 16b.

### 1.3 Fix Meyer–Pebesma (2021) AOA & Rebuild Spatial ML (`src/features/metrics.py`, `src/studies/sediment_spatial_ml/`)
- **Canonical AOA implementation in `compute_aoa_dissimilarity()`:**
  1. Weight standardized predictors by `w_j` (not `np.sqrt(w_j)`), matching Meyer & Pebesma (2021) Section 2.2 (`Xsw_j = w_j * Xs_j`).
  2. Normalize distances by $\bar{d}$, the mean of **all pairwise training distances** (Section 2.4), not `mean_nn_train`.
  3. Accept explicit CV `folds` / `groups` (`CoordGrouped_5Fold`, `LORO`, `LOSO`) and compute each training point's `DI` strictly to the nearest training point **not in the same CV fold** (Section 2.4, p. 5) before taking `Q3 + 1.5 * IQR`.
  4. Compute feature weights $w_j$ strictly inside each outer training fold (never leak full-data TreeSHAP into CV AOA).
- **Decide Paper 5's scientific direction after deduplicating `P14`, `P18`, `P24`, and removing `P17` DTPA `Cu`:**
  - Re-run `train_and_benchmark.py` with nested model selection (avoiding post-hoc best-model picking), Tier-1-GPS-only vs Tier-1+Tier-2 sensitivity checks, and trivial distance/median baselines.
  - **Gate:** Unless adding genuine **along-network upstream/downstream distances** and **HydroATLAS catchment covariates** (urban land cover, population density, industrial density, soil texture/SOC) produces positive out-of-basin `LORO` on both $\log_{10}$ and native scales, **permanently remove the 17,343-reach `10k-MC` Hakanson `RI` projection** and reframe the paper strictly as a **cautionary spatial-transferability & AOA diagnostic** (citing the Bangladesh coastal mangrove LOCO ML precedent).
- Remove orphaned `HASI2025100266` from `manuscripts/sediment_spatial_ml/references.bib`.

---

## Phase 2 — Portfolio Restructuring, Policy Alignment & Submission Sequence

To prevent COPE redundant-publication rejection across Elsevier journals and align with verified *Data in Brief* editorial/APC rules:

| Order | Deliverable | Target Venue & Verified Fee Model | Strict Scope Boundary (Zero Overlap) | Mandatory Pre-Submission Gates |
|---:|---|---|---|---|
| **1** | **Flagship: Surface-Water Comparability, Regulatory Audit & Spatial Deficits** *(Consolidates Paper 2 + Paper 3 water/comparability core)* | ***Environmental Pollution*** or ***Environmental Research*** (Elsevier Q1, **`$0` Subscription / Green OA**) | **Core thesis:** *Can published river-water metal measurements in Bangladesh be compared reliably?* Covers analytical incomparability (`Flame-AAS` vs `GF-AAS/ICP-MS`, `3`-tier filtration, censoring sensitivity), `ECR 1997 -> 2023` statutory audit (distinguishing potable Schedule 2 vs ambient surface-water classes), HPI $1/S_i^2$ sensitivity framed strictly as a practical Bangladesh sensitivity check (citing Danube HPI / Cai 2015 / Rajkumar 2020 rather than claiming new theory), and HydroRIVERS Dijkstra + 1,000-MC spatial null model. | 1. Clean Phase 0 DB (`P18/P20` deduplicated, `Censored_Flag` populated)<br>2. Dual independent re-extraction on 100% of water metal studies (`k=12`) with reported Cohen's $\kappa$ / error rate<br>3. Live **Zenodo DOI** minted (`CC-BY 4.0`) + remove `anonymous.4open.science`<br>4. Archived Dec 2026 Scopus/WoS/Scholar queries reconciling `Hoque et al. (2026)`, `Hossen & Mostafa (2023)`, `Pandit (2025)`, `Proshad (2025)`, `Bilal (2023)` |
| **1b / 2** | **`geospatial_data_descriptor`** (Paper 4) | ***Data in Brief*** (Elsevier **Gold Open Access**: **100% Research4Life Group A waiver** if all co-authors are Bangladesh-affiliated; confirm before submission) | **Co-submit alongside Flagship #1** (or submit standalone after #1 enters review) using the **official *Data in Brief* template** (replace `Scientific Data` headings `Background & Summary`/`Data Records`). Covers schema, PDF page/table/row provenance, raw + harmonized units, `Censored_Flag`, UTM 45N snapping metrics, and technical validation only. **Remove** inferential Mann–Whitney `Table 3` and `"study/results/conclusions"` phrasing per DiB rules. | 1. Clean Phase 0 DB (`P10/P14/P17/P18/P20/P24` fixed)<br>2. Live **Zenodo DOI** (`CC-BY 4.0`)<br>3. Complete data dictionary & changelog<br>4. Verify all co-authors meet Research4Life Group A waiver (or secure APC) |
| **3** | **Optional Separate `systematic_evidence_map`** *(Only if NOT merged into #1)* | ***Environmental Research*** (`$0` Subscription) | **Only viable separately** if search is re-run through Dec 2026 with exported record-level PRISMA trail (`prisma_fulltext_excluded.csv`), dual-reviewer 8-domain CEE appraisal ($\kappa$ reported), repaired meta-regression, and strict focus on **cross-matrix sediment + water evidence-readiness** without duplicating Flagship #1's tables or figures. | Full OSF protocol registration, record-level PRISMA archive, dual-reviewer CEE sign-off, repaired meta-regression, `Author Two` CRediT reconciliation |
| **4** | **`sediment_spatial_ml`** (Paper 5) | ***Ecological Indicators*** or ***Environmental Modelling & Software*** (or *J. Env. Manage.* if `LORO > 0`) | Cross-river / cross-study ML transferability, canonical fold-aware Meyer–Pebesma AOA, Tier-1 vs Tier-2 coordinate sensitivity. Cite coastal mangrove LOCO ML precedent & 2026 primary sediment papers (`Gorai`, `Sundarbans`, `Turag–Shitalakshya`, `Buriganga`). | Clean deduplicated sediment table (`P14/P17/P18/P24` fixed), canonical `metrics.py` AOA, `HASI2025100266` deleted, honest negative-result framing or HydroATLAS/network-distance rebuild |

---

## Phase 3 — Literature Refresh, Automated Verification & CI Gates (`tests/`)

### 3.1 Documented Institutional Search Archive (Through December 2026)
- Execute and export full queries on **Scopus, Web of Science, PubMed, and Google Scholar** with exact dates, query strings, exported RIS/CSV records, deduplication logs, and `prisma_fulltext_excluded.csv` (stopping the current March 2025 cutoff is a critical weakness).
- Compare competing studies by **inclusion criteria and research questions**, not raw article counts (`28` metal-only vs `204` broader wastewater/river-health in Hoque et al., 2026).

### 3.2 Upgrade Automated Tests (`tests/`)
Upgrade `tests/test_repository_integrity.py` and `tests/test_prediction_model.py` so tests verify **scientific invariants**, not stale snapshot counts:
1. **Chemical & PDF-parity assertions:**
   - Assert `P10` `Cd_mg_kg_dw != Cr_mg_kg_dw` and `P10` `Cd` max $\le 1.5\text{ mg/kg}$ (PDF Table 2 max `1.17`).
   - Assert `P17` DTPA `Cu/Zn` rows are excluded from `Cu_mg_kg_dw` / `Zn_mg_kg_dw` total-acid targets.
   - Assert **zero duplicate `(Station_UID, Season)` concentration vectors** inside any study in `water_data.csv` and `sediment_data.csv` (blocks `P14/P18/P20/P24` cloning).
   - Assert `Censored_Flag` exists and is populated cleanly.
2. **AOA & ML unit tests:**
   - Add deterministic unit test on `compute_aoa_dissimilarity()` verifying CV-fold exclusion (`DI_train` changes when points share a fold), `w_j` linear weighting, and all-pairwise $\bar{d}$ normalization against a hand-calculated reference.
   - Guard optional ML test imports (`try/except ImportError` with `unittest.skipUnless`) or configure `.github/workflows/ci.yml` to install `requirements.txt` so `unittest` behaves predictably.
3. **Manuscript parity assertions:**
   - Fail if any active `main.tex` contains `Author One`, `University Name`, `anonymous.4open.science`, `pending minting`, or unmacroed spatial numbers (`3,841.9`, `1,890`), or if `references.bib` contains unused/banned keys (`HASI2025100266`) or non-resolving DOIs.

---

## Phase 4 — Human Pre-Flight Governance Checklist

1. **Second Reviewer & Authorship:** Conduct independent dual-reviewer verification on primary PDFs (`P01–P28`), record agreement rate / Cohen's $\kappa$ in `study_extraction_evidence.csv`, and align real names, affiliations, ORCIDs, and CRediT roles across all `.tex`, `.md`, and `.zenodo.json` files.
2. **Audit `reviews/` Provenance & AI Disclosure:** Verify whether `reviews/surface_water_synthesis/round_1..6` came from real journal peer review or AI/internal runs; keep internal/AI critiques separate from journal responses and include accurate AI-assistance declarations per Elsevier policy.
3. **Data Release:** Upload clean `zenodo_heavy_metal_database_v1.0.0.zip` with **CC-BY 4.0** data license (separate from MIT code license), mint the live Zenodo DOI, and run full `make all` (`db`, `studies`, `pdfs`, `bundles`, `test`) before portal upload under **Subscription (`$0` APC)**.
