# 🚀 Publication Launch Checklist (Authoritative: Option A — Review First)

> [!WARNING]
> **HISTORICAL / SUPERSEDED (predates commit `3664121`):** Use [PHASE_1_AUTHOR_TASKS.md](../PHASE_1_AUTHOR_TASKS.md) and [REVIEW_STATUS.md](../audits/REVIEW_STATUS.md) as the current pre-submission checklist.

> [!IMPORTANT]
> **Governing Publication Strategy:** See [brutal_repository_audit_and_roadmap.md](../audits/brutal_repository_audit_and_roadmap.md) (authoritative active roadmap) and [submission_and_venue_guide.md](../../manuscripts/shared/submission_and_venue_guide.md). Historical draft strategy notes are preserved in [archive/docs/plan_updated.md](../../archive/docs/plan_updated.md).
> Submission bundles are built via `make bundles` (`scripts/package_submissions.sh`) into `manuscripts/submissions/`. No manuscript should be uploaded until it passes author metadata injection, verified artifact synchronization, and Zenodo deposition rules.

---

## Strategic Publication Architecture (Sequential Launch)

```
[Phase 1: Flagship Review (Submit First)]
   └── systematic_evidence_map: Critical Systematic Review & Evidence Map (Environmental Research)
         │
         ├── [Phase 2: Water Regulatory Audit & Open Data Infrastructure]
         │     ├── surface_water_synthesis: Surface-Water Screening & Surveillance Deficits (Environmental Pollution)
         │     └── geospatial_data_descriptor: Curated Geospatial Data Descriptor (Data in Brief)
         │           └── Mint live Zenodo DOI upon editorial/data review request
         │
         └── [Phase 3: River-Network Spatial ML, AOA & Probabilistic Sediment Risk]
               └── sediment_spatial_ml: Spatial ML, AOA & Monte Carlo Risk (Journal of Hazardous Materials)
```

---

## Phase 0: Pre-Flight Blockers (Applies to All Papers)

### 1. Author Metadata Injection
Replace placeholder text in all manuscript `.tex`, markdown, and `.zenodo.json` files before any portal upload:
- `Author One` $\to$ Real First Author Name
- `Author Two` $\to$ Real Second Author Name
- `Author Three` $\to$ Real Third Author Name
- `University Name` / `Technical University` $\to$ Official Affiliated Institutions
- `author.one@university.edu` $\to$ Institutional email addresses
- ORCID fields $\to$ Verified 16-digit ORCID iDs

### 2. APC & Venue Funding Verification
- **`systematic_evidence_map` (*Environmental Research* / *J. Env. Manage.*):** Hybrid model $\to$ **$0 APC (Subscription route)**.
- **`surface_water_synthesis` (*Environmental Pollution*):** Hybrid model $\to$ **$0 APC (Subscription route)**.
- **`sediment_spatial_ml` (*Journal of Hazardous Materials*):** Hybrid model $\to$ **$0 APC (Subscription route)**.
- **`geospatial_data_descriptor` (*Data in Brief* / fallback *Scientific Data*):** *Data in Brief* provides Elsevier waiver/open-access options (with *Scientific Data* Gold OA at US\$2,690 only if institutional Read & Publish / full waiver is secured).

### 3. Zenodo Data Deposit Lifecycle
- Archive [`zenodo_heavy_metal_database_v1.0.0.zip`](../../manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip) (packaged via [`package_zenodo_deposit.sh`](../../scripts/package_zenodo_deposit.sh) with SQLite, Parquet, CSV, GeoPackage layers, and `.zenodo.json`) is staged locally for Zenodo upload.
- **Status:** Pending live Zenodo upload & DOI minting (never claim a live or reserved DOI string inside manuscripts until actually minted on Zenodo).
- **Trigger to Publish:** Upload & mint live DOI when `geospatial_data_descriptor` or `systematic_evidence_map` editors/reviewers require live repository access.

---

## Manuscript-by-Manuscript Go/No-Go Roadmap

### 1. Paper 3: Critical Systematic Review & Evidence Map (FLAGSHIP — SUBMIT FIRST)
- **Status:** **REBUILD COMPLETE — READY FOR SUBMISSION**
- **Target Venue:** *Environmental Research* (Elsevier, IF 7.7, $0 APC) or *Journal of Environmental Management* (Elsevier, IF 8.0, $0 APC).
- **Core Contribution:**
  - Evaluates whether published research (2000–2026) can support reliable national-scale spatial inference.
  - 5 RQs: (1) Spatio-temporal evolution; (2) Analytical comparability & LOD handling; (3) Geographical representativeness & coordinate accuracy; (4) Risk index comparability ($CF, I_{\mathrm{geo}}, PLI, RI, HPI$); (5) Defensible national monitoring framework.
  - 8-domain CEE / ROSES critical appraisal framework.
  - Dedicated Review Evidence Atlas (Figure 3: Panel A River breakdown, Panel B Population deficit; SHA256: `5090fdf0...`).
  - Spatial representativeness benchmark: 21.8% major river coverage at 25 km (78.2% surveillance deficit; $N=58$ unique coordinate sites across 85 georeferenced stations).
- **Gate to Submit:** Replace author metadata placeholders $\to$ Ready for immediate submission as Phase 1 lead.

### 2. Paper 2: Surface Water Regulatory Audit & Surveillance Deficits
- **Status:** **READY FOR SUBMISSION UPON REVIEW PAPER LAUNCH**
- **Target Venue:** *Environmental Pollution* (Elsevier, IF 8.9, Q1, $0 APC).
- **Core Contribution:**
  - ECR 2023 Schedule 2 potable regulatory update (Pb potable exceedance surge to 85.6%).
  - Confirmed dissolved (0.45 $\mu\text{m}$) sensitivity analysis ($k=10$ studies).
  - HPI mathematical damping proof ($1/S_i^2$ quadratic scaling; 78.3% weight on Cd/Pb).
  - Stream network surveillance coverage (16.5% coverage at 25 km; 23 random sites Monte Carlo $p \le 0.001$).
- **Gate to Submit:** Disclose companion relationship with Paper 3; submit once Paper 3 is under review.

### 3. Paper 4: Geospatial Data Descriptor
- **Status:** **DATA ARCHITECTURE & MANUSCRIPT REBUILT; AWAITING APC/ZENODO LIVE ACTION**
- **Target Venue:** Nature *Scientific Data* (Gold OA, $2,690 APC) or *Data in Brief* ($0 APC).
- **Core Contribution:**
  - Reusable, multi-format (SQLite 8 tables/2 views, Parquet, CSV, GeoPackage) relational dataset.
  - Disambiguated `Station_UID` primary key indexing 222 physical stations (85 georeferenced, 137 descriptive gazetteer).
  - Metric UTM Zone 45N HydroRIVERS snapping (85 stations, mean offset 379.6 m, median 262.1 m; 75.3% $\le 500$ m).
  - 557 verified assays across 28 peer-reviewed studies (2010–2025).
- **Gate to Submit:** Secure APC waiver or confirm institutional funding; convert Zenodo from Draft to Live upon editorial request.

### 4. `sediment_spatial_ml`: Industrial-Proximity River-Network ML & AOA Bed-Sediment Risk
- **Status:** **READY PENDING AUTHOR METADATA** (replaces retired `archive/manuscripts/paper_1_stoten/`)
- **Target Venue:** *Journal of Hazardous Materials* (Elsevier, $0 APC subscription route).
- **Core Contribution:**
  - Leak-free evaluation across coordinate-grouped, LORO, LOSO, and forward-time regimes for both bed sediments and surface water negative-transferability controls.
  - UTM Zone 45N industrial-corridor proximity drivers (`EPSG:32645`) and TreeSHAP global feature attribution.
  - Meyer–Pebesma Area of Applicability (AOA) masking and correlated 10,000-iteration Monte Carlo Håkanson $RI$ uncertainty propagation inside AOA bounds.
- **Gate to Submit:** Author metadata replacement and COPE companion disclosure.
