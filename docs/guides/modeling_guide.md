# Comprehensive Guide: Training a Publication-Grade Heavy Metal Prediction Model

> [!WARNING]
> **HISTORICAL / SUPERSEDED (predates commit `3664121`):** This guide reflects an earlier multi-track plan and mentions *Hasi et al. (2025)*, barred journals (*STOTEN*, *Chemosphere*), and unmasked 10,000-iteration national risk forecasting. Do **not** cite metrics or venues from this file. For current status and rules, see [REVIEW_STATUS.md](../audits/REVIEW_STATUS.md), [paper5_analysis_plan.md](../audits/paper5_analysis_plan.md), and [PHASE_1_AUTHOR_TASKS.md](../PHASE_1_AUTHOR_TASKS.md).

**Repository:** `ShMazumder/heavy-metal`  
**Reference Literature:** [Hasi et al. (2025)](../../literature/comparative/Hasi_2025_Waste_Mgmt_Bull_Bangladesh_HM.pdf) (*Waste Management Bulletin*, 3, 100266; 2010–2024 multi-compartment synthesis of soil, water, crops, and sediments) and [Pandit et al. (2025)](../../literature/comparative/Pandit_2025_ESPR_Bangladesh_Rivers_Review.pdf) (*Environ. Sci. Pollut. Res.*, 32:10240–10257; 2001–2020 PRISMA review of 18 rivers).

---

## 1. Strategic Framing & Non-Overlapping Prediction Tracks

Treating literature-compiled geochemical data as an i.i.d. tabular dataset leads to spatial leakage and desk rejection in Q1 journals (*Science of The Total Environment*, *Journal of Hazardous Materials*, *Environmental Pollution*, *Chemosphere*). Both reference syntheses highlight predictive modeling, spatiotemporal mapping, and probabilistic risk forecasting as unaddressed gaps.

Because this repository organizes active manuscripts around **`sediment_spatial_ml`** (primary sediment spatial ML + AOA + Monte Carlo risk in *Journal of Hazardous Materials*; replacing the retired `paper_1_stoten` prototype), **`surface_water_synthesis`** (water statutory audit, HPI damping, surveillance gaps), **`systematic_evidence_map`** (PRISMA/CEE critical evidence review), and **`geospatial_data_descriptor`** (geospatial data descriptor), frame modeling extensions carefully around these non-overlapping tracks:

1. **Track A — External-Covariate River-Network ML & Probabilistic Risk Forecasting (Implemented in [`src/studies/sediment_spatial_ml/`](../../src/studies/sediment_spatial_ml/train_and_benchmark.py)):**
   - Extends beyond HydroRIVERS-only covariates (which yielded negative `LORO R^2` in archived [`spatial_transferability_validation.csv`](../../archive/results/paper_1_stoten/phase_v_results/spatial_transferability_validation.csv)) by coupling station-level extractions from **`P01`–`P28`** with external GIS/climate proximity covariates (`EPSG:32645` industrial hub distances, HydroRIVERS topology) and seasonal encoding (`Winter` / `Pre-Monsoon Summer` / `Monsoon`). Note: in the primary `sediment_spatial_ml` manuscript, primary bed-sediment ML is contrasted directly against surface water as a negative-transferability control (`AOA`-filtered).
2. **Track B — Soil-to-Crop Bioaccumulation & Transfer Factor (TF) Modeling (Exploratory scripts archived in [`archive/scripts/`](../../archive/scripts/)):**
   - Exploratory prototype scripts derived from **Hasi et al. (2025)** remain archived after unit-conversion audits favored deferring crop meta-modeling pending primary-PDF verification.
3. **Track C — Multi-Compartment Hotspot & Probabilistic Health Risk Classification:**
   - Classify exposure risk tiers ($\text{THQ} > 1$, $\text{HI} > 1$, Carcinogenic Risk $\text{CR} > 10^{-4}$, sediment Håkanson $RI \ge 600$) across industrial corridors (Dhaka, Chattogram, Khulna, Rajshahi) by propagating ML prediction uncertainty through 10,000-iteration correlated Monte Carlo simulation within Meyer–Pebesma AOA bounds.

---

## 2. Dataset Harmonization & Anti-Leakage Safeguards

Before any modeling or feature engineering, resolve five structural traps across `Hasi et al. (2025)`, `Pandit et al. (2025)`, and `data/processed/`:

### 2.1 Unit Standardization (`mg/L` vs. `ug/L`)
- **Hasi et al. (2025)** reports water concentrations in **$\text{mg}\cdot\text{L}^{-1}$** (Table 2; e.g., Cu up to `294.07 mg/L`), and [`data/processed/water_data.csv`](../../data/processed/water_data.csv) standardizes primary benchmarks in **$\text{mg}\cdot\text{L}^{-1}$** (alongside `_ug_L` dual columns) to match WHO & Bangladesh ECR 2023 limits (`0.010 mg/L` Pb).
- **Pandit et al. (2025)** reports water concentrations in **$\mu\text{g}\cdot\text{L}^{-1}$** (Tables 2–6; e.g., summer Fe mean `1,899.70 ug/L` vs. monsoon `1,056.27 ug/L`).
- **Rule:** Pick **one canonical unit** per matrix (`mg/L` or `ug/L` for water using exact factor `1 mg/L = 1,000 ug/L`; `mg/kg dw` for soil/sediment/crop) and store conversion provenance explicitly so unit-scaling errors (such as the historical $1{,}000\times$ `P27` error documented in `audit_log.csv`) cannot recur.

### 2.2 Three-Way Study & Station Deduplication
- `Hasi et al. (2025)`, `Pandit et al. (2025)`, and your existing 28-study corpus (`P01`–`P28` in [`studies.csv`](../../data/processed/studies.csv)) overlap on core studies (e.g., *Ali et al., 2016* Karnaphuli; *Islam et al., 2015* Korotoa; *Proshad et al.* Rupsha; *Bhuiyan et al., 2015* Buriganga).
- **Never train directly on aggregated review summary rows (`Table 1–4` means) mixed with point-level primary observations.** Always extract primary site-level rows from non-overlapping cited papers, key them with a canonical composite key `(Study_ID, FirstAuthor_Year, River, Site_Name, Season, Matrix)` mirroring [`Station_UID`](../../data/processed/stations.csv), and deduplicate **before** any CV split.

### 2.3 Canonical Schema Join (Avoid Stale Feature Views)
- Inside this repo, always join [`sediment_data.csv`](../../data/processed/sediment_data.csv) (`289` rows; `63` georeferenced `Station_UID`s / `37` unique coords) or [`water_data.csv`](../../data/processed/water_data.csv) (`162` metal rows; `23` unique coords) to [`stations.csv`](../../data/processed/stations.csv) and [`station_hydrorivers_matched.csv`](../../data/processed/station_hydrorivers_matched.csv) on **`Station_UID`** (or query SQL views `v_sediment_topological` / `v_water_topological` in [`heavy_metal.db`](../../data/processed/heavy_metal.db)). Avoid relying directly on [`sediment_features_hydro.csv`](../../data/processed/sediment_features_hydro.csv), which lacks `Station_UID` and lags commit `bf0af3b` by `P25_Korotoa_S1` (`OBS_0490`).

### 2.4 Extreme Skewness, Hotspots & Retransformation Bias
- Concentrations span 3–5 orders of magnitude (e.g., Hasi et al. soil Cr `0.01` to `10,573.02 mg/kg` near Hemayetpur/Hazaribagh tanneries). **Do not remove industrial hotspots as statistical outliers**—they are the primary risk signal.
- Train on $\log_{10}(C + \epsilon)$ (or Yeo-Johnson inside folds), evaluate metrics on both $\log_{10}$ and original units, and apply **Duan's smearing estimator** ($\hat{C} = 10^{\hat{y}} \cdot \frac{1}{n}\sum 10^{e_i}$) computed solely on training residuals to prevent retransformation bias.

### 2.5 Coordinate Precision & Detection Limits
- Preserve `Coord_Precision` (`Tier 1: EXACT_POINT_DD`, `Tier 2: Digitized/Centroid`, `Tier 3: Descriptive Gazetteer` — per [`coordinate_precision_breakdown.csv`](../../data/results/systematic_evidence_map/coordinate_precision_breakdown.csv)). **Never assign coarse district centroids and treat them as point GPS coordinates** in HydroSHEDS snapping or Kriging without running sensitivity runs on Tier 1-only sites.
- Never leak `Study_ID` or lab metadata as inference predictors; instead, retain `Is_High_Sensitivity` (`ICP-MS`/`GF-AAS`/`HG-AAS` vs. `Flame-AAS`) and `Confirmed_Dissolved_045um` (`water_data`) for sensitivity stratification (addressing the $2\times$–$6.7\times$ Flame-AAS LOD inflation).

---

## 3. End-to-End Publication Modeling Pipeline

### Step 1: Geocoding & External Geospatial Enrichment (Metric UTM 45N)
Both `Hasi et al.` and `Pandit et al.` lack continuous environmental predictors. Reproject verified station coordinates to **UTM Zone 45N (`EPSG:32645`)** and enrich each station and target prediction reach (`55,668` reaches in [`hydrorivers_bangladesh.gpkg`](../../data/raw/hydrorivers_bangladesh.gpkg)) using open environmental layers:
- **Hydrology & Terrain:** HydroRIVERS (`UPLAND_SKM`, `DIS_AV_CMS`, `ORD_STRA`, `DIST_DN_KM`, `CATCH_SKM`), SRTM elevation & slope.
- **Anthropogenic Pressure (Critical to Fix Negative LORO $R^2$):** ESA WorldCover / Sentinel-2 urban & industrial built-up fractions (at 1 km, 5 km, and upstream HydroBASINS sub-catchment scales), VIIRS nighttime lights, WorldPop population density, and network/metric distance to industrial clusters (Hazaribagh/Savar/Hemayetpur tanneries, DEPZ, Narayanganj textiles, Sitakunda shipbreaking, Barapukuria coal area).
- **Soils & Climate:** SoilGrids 2.0 (`pH`, `SOC`, `clay %`, `CEC` — essential for Track B crop models and sediment adsorption), CHIRPS / ERA5 seasonal precipitation and runoff anomalies aligned with sampling period (`Winter: Nov–Feb`, `Pre-Monsoon/Summer: Mar–Jun`, `Monsoon: Jul–Oct`).
- **Diagnostic vs. Inference Model Separation:** Keep lab-measured in-situ covariates (`pH`, `OC_pct`, `DO`, `TSS`) strictly in a **Process-Diagnostic SHAP Model** unless matched gridded proxies exist across all unmonitored prediction targets.

### Step 2: Sparse Matrix Handling (No Listwise Deletion)
Metal coverage varies widely across published papers (e.g., Pandit et al. has $N=62$ studies for Pb vs. $N=12$ for Co; Hasi et al. has $N=50$ soil Cd vs. $N=19$ Mn; repo sediment spans `289` Pb down to `228` As).
- Train **single-target models per metal** (or native-NaN gradient boosting with `LightGBM`/`XGBoost`/`CatBoost`) rather than dropping entire rows due to missing co-metals.
- If augmenting sample size above $N > 200$–$500$ per metal, extract primary site-level tables from the remaining papers in Hasi/Pandit or integrate open national point surveys (e.g., BGS/DPHE National Hydrochemical Survey for As/Mn/Fe — tracked separately as an external-validation/background benchmark).

### Step 3: Domain Feature Engineering
- Encode hydro-climatic **season** (`Winter`, `Pre-Monsoon Summer`, `Monsoon`) to capture peak summer/pre-monsoon effluent concentration vs. monsoon dilution (documented in Pandit et al. Table 6 and Paper 2's tripartite As analysis).
- Test **sampling decade / period** (`2001–2010`, `2011–2020`, `2021–2025`) cautiously: only use temporal terms in **forward-time validation (`2001–2015 -> 2016–2025`)** and verify on repeated rivers so temporal trends are not confounded with which rivers happened to be sampled in each year.
- For **Track B (Crop Uptake)**, encode `crop_functional_group` (`leafy` / `root-tuber` / `cereal` / `fruit`) and `irrigation_source` (`groundwater` vs. `surface river water`).

### Step 4: Leak-Free Validation & Nested Hyperparameter Tuning
Run **all** scalers, Duan smearing, Kriging variograms, and `Optuna` hyperparameter searches **strictly inside training folds** across four complementary validation experiments (with fixed `SEED=42`):
1. **Coordinate-Grouped / Spatial-Block CV (`GroupKFold` on `(Lat_WGS84, Lon_WGS84)` / `Station_UID`):** Prevents co-located seasonal replicates from leaking across train/test splits; estimates **within-corridor interpolation**.
2. **Leave-One-River-Out (`LORO`) / Leave-One-Division-Out:** Tests true **out-of-basin spatial generalization**.
3. **Leave-One-Study-Out (`LOSO` on `Study_ID`):** Tests robustness to inter-study methodological variance.
4. **Forward-Time Rolling Split (where temporal support allows):** Train `<= 2015`, test `>= 2016` to evaluate temporal stability.

### Step 5: Model Selection Matrix & Paired Baselines
Evaluate **every model family on the exact same CV folds**:

| Model Family | Role in Benchmark | Key Constraints on Literature HM Data ($N \approx 50\text{–}300$) |
|---|---|---|
| **Fold Mean / River Mean & ElasticNet / PLS** | Interpretability & linear baselines | Justify ML non-linearity; PLS handles co-metal multicollinearity |
| **GAM / Mixed-Effects (`Study_ID` random intercept)** | Smooth non-linear statistical baseline | Explicitly accounts for study-level clustering |
| **Random Forest / Extra Trees** | Variance-stable non-linear baseline | Resistant to heavy industrial outliers; weak outside training hull |
| **XGBoost / LightGBM / CatBoost** | Primary predictors + native NaN handling | Require nested CV regularization (`max_depth=3..5`) when $N < 150$ |
| **SVR (RBF / Polynomial kernel)** | Small-$N$ margin regression comparator | Needs inside-fold scaling on $\log_{10}$ features |
| **Ordinary Kriging & Regression Kriging (UTM 45N)** | Geostatistical spatial residual baseline | Fit variograms/GPs on `EPSG:32645` meters, never raw degrees |
| **Tabular Deep Learning (MLP / TabNet)** | Multi-output joint predictor | **Omit unless augmented to $N \ge 500+$**; high overfitting risk |

### Step 6: Explainability Bridged to Classical Source Apportionment
- Compute **TreeSHAP** mean $|\phi_j|$ and spatial dependence plots to identify dominant drivers (e.g., upstream industrial land cover, `DIST_DN_KM`, SoilGrids `pH`).
- Cross-check SHAP feature clusters against classical **PCA-MLR / PMF** source factors (e.g., Pandit et al. Table 8: `PC1 = 83.74%` electroplating/textile/agrochemical vs. `PC2 = 14.67%` coal/batteries/paint) to verify mechanistic consistency across linear and non-linear paradigms.

### Step 7: Uncertainty Quantification, AOA Masking & Monte Carlo Risk
1. **Conformal / Quantile Intervals:** Train CatBoost/LightGBM quantile models (`0.05`, `0.50`, `0.95`) or **station/study-clustered bootstraps**, calibrated with out-of-fold split conformal prediction to guarantee **empirical Prediction Interval Coverage Probability (PICP ~90% or 95%)**.
2. **Area of Applicability (AOA) / Dissimilarity Index:** Measure multivariate covariate distance ($DI$, Meyer & Pebesma 2021) across all `55,668` HydroRIVERS reaches; explicitly **mask or hatch high-extrapolation reaches** (such as unmonitored `ORD_STRA >= 8` Jamuna/Padma mainstems) rather than claiming deterministic national maps.
3. **Correlated Risk Propagation (10,000-Iteration Monte Carlo):** Propagate metal prediction distributions (incorporating empirical cross-metal error covariance for multi-metal indices like `RI` or `HI`) into **HQ**, **HI**, and **CR** against WHO, USEPA, and Bangladesh ECR 2023 thresholds.

---

## 4. Reviewer-Proof Reporting & Verification Checklist

- **Dual-Scale Metrics:** Report **$R^2$**, **RMSE**, **MAE**, **Bias**, **NSE**, and **Lin's Concordance Correlation Coefficient (CCC)** on both $\log_{10}$ and native back-transformed scales, alongside **95% PICP**.
- **Transparent Generalization Hierarchy:** Report **Interpolative (Coordinate-Grouped CV)** alongside **Extrapolative (LORO / LOSO / Forward-Time)** metrics side-by-side—if LORO collapses on point-source industrial metals, highlight it as an empirical applicability-domain result.
- **Repository Quality Gates:** Keep dependencies pinned in [`requirements.txt`](../../requirements.txt) / [`environment.yml`](../../environment.yml) and run repository integrity checks before committing or packaging:
  ```bash
  python -m unittest discover -s tests -v
  ```
