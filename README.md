# Heavy Metal Contamination and Fluvial Risk in Bangladesh River Systems

A multi-publication research repository consolidating, modeling, and synthesizing heavy metal contamination across river corridors of Bangladesh from 28 audited peer-reviewed investigations (2010–2025; yielding 26 unique primary campaigns and 503 deduplicated primary analytical assays across 211 physical stations and 55,668 HydroRIVERS reaches after quarantining 2 duplicate campaigns and 42 within-study clones).

See [Author Onboarding Guide & Task Split](docs/AUTHOR_ONBOARDING_AND_TASK_SPLIT.md), [Architecture & Naming Conventions](docs/architecture.md), the [Paper 5 Pre-Specified Analysis Plan](docs/audits/paper5_analysis_plan.md), and the [Repository Audit & Publication Roadmap](docs/audits/brutal_repository_audit_and_roadmap.md).

---

## 📚 Active Publications & Deliverables (3-Paper Consolidated Portfolio)

Every study uses a canonical `snake_case` slug shared across `src/studies/<slug>/`, `data/results/<slug>/`, and `manuscripts/<slug>/`. To prevent cross-paper overlap, `surface_water_synthesis` has been merged into the Flagship manuscript (`systematic_evidence_map`) and archived under `archive/manuscripts/surface_water_synthesis/`.

| Study Slug | Target Venue | Focus | PDF | Build Command |
|---|---|---|---:|---|
| [`systematic_evidence_map`](manuscripts/systematic_evidence_map/main.pdf) *(Submit #1 — Flagship)* | *Environmental Research* (`$0` Sub) | Merged systematic review & statutory synthesis: 8-domain CEE audit, `0.45 µm` dissolved water under ECR 2023 Drinking & Inland Surface Water (`Ka-1`), MacDonald TEC/PEC sediment guidelines, HPI weighting (`supplement.pdf`), and `5–50 km` HydroRIVERS coverage (`16.9%` water / `23.8%` all at 25 km) | 19 pp + 1 p supp | `cd manuscripts/systematic_evidence_map && ./build.sh` |
| [`geospatial_data_descriptor`](manuscripts/geospatial_data_descriptor/main.pdf) *(Submit #2)* | *Data in Brief* (Group A Waiver) | Curated and UTM Zone 45N snapped relational geospatial database (`211` physical sites: `49` Tier 1 GPS + `39` Tier 2 proxies + `123` Tier 3 names; DTPA isolation & censoring) | 9 pp | `cd manuscripts/geospatial_data_descriptor && ./build.sh` |
| [`sediment_spatial_ml`](manuscripts/sediment_spatial_ml/main.pdf) *(Submit #3)* | *Journal of Hazardous Materials* (`$0` Sub) | Spatial-block (`10/25/50 km`), LORO, LOSO, and strictly disjoint temporal CV (`680` combos), isolating Ni transferability (`0.3865`–`0.4283`), canonical Meyer–Pebesma AOA (`26.55%`), and strict suppression of national multi-metal RI extrapolation | 13 pp | `cd manuscripts/sediment_spatial_ml && ./build.sh` |

Archived prototype/merged drafts (`surface_water_synthesis`, `paper_1_stoten`, `paper_6_soil_crop_bioaccumulation`, `conference_1_igarss`, `conference_2_water`) are preserved under [`archive/manuscripts/`](archive/manuscripts/) (none were ever submitted elsewhere). See [submission_and_venue_guide.md](manuscripts/shared/submission_and_venue_guide.md) for APC models, submission sequence, and pre-flight author metadata checks.

---

## 🗂 Repository Structure

```text
heavy-metal/
├── Makefile                                  # Standard entrypoint (db, studies, pdfs, bundles, test, all)
├── README.md                                 # Project overview & reproduction guide
├── requirements.txt / environment.yml        # Python dependencies
│
├── src/                                      # Clean modular Python pipelines
│   ├── common/benchmarks.py                  # WHO / ECR 1997 / ECR 2023 / FAO / UCC / Hakanson Tr constants
│   ├── database/
│   │   └── normalize_database_and_spatial_identities.py  # Relational SQLite, CSV, Parquet & UTM 45N snapping
│   ├── features/
│   │   ├── build_features.py                 # HydroRIVERS + UTM 45N industrial-proximity feature engineering
│   │   └── metrics.py                        # Duan smearing, Lin's CCC, split conformal PICP, Meyer-Pebesma AOA
│   └── studies/
│       ├── surface_water_synthesis/reproduce.py
│       ├── systematic_evidence_map/{reproduce_evidence_map.py,run_meta_regression.py}
│       ├── geospatial_data_descriptor/generate_coverage_figure.py
│       └── sediment_spatial_ml/train_and_benchmark.py
│
├── scripts/
│   ├── package_submissions.sh                # Package 4 active manuscript ZIPs + Zenodo deposit
│   └── package_zenodo_deposit.sh             # Build zenodo_heavy_metal_database_v1.0.0.zip
│
├── data/
│   ├── data/raw/                                  # Final_Data_Table.xlsx, station/study CSVs, errata JSON, HydroRIVERS, boundary GeoJSON
│   ├── processed/                            # heavy_metal.db (9 tables, 2 views), CSVs & Apache Parquet exports
│   └── results/                              # Reproducible per-study outputs
│       ├── surface_water_synthesis/
│       ├── systematic_evidence_map/
│       └── sediment_spatial_ml/
│
├── literature/                               # Categorized literature corpus & synthesis audit
│   ├── primary/                              # P01–P28 synthesized primary PDFs
│   ├── comparative/                          # Benchmark syntheses (Pandit 2025, Hasi 2025, Islam 2018, Proshad 2025, Das 2025)
│   ├── methodology/                          # Spatial AOA, PRISMA/ROSES, conformal prediction references
│   ├── README.md                             # Literature catalog index
│   └── COMPREHENSIVE_PAPERS_REPORT.md        # Detailed matrix of RQ, methods, outcomes, limits & repo usage
│
├── manuscripts/
│   ├── systematic_evidence_map/              # Merged Flagship main.tex, supplement.tex, figures, macros, cover letter
│   ├── geospatial_data_descriptor/
│   ├── sediment_spatial_ml/
│   ├── shared/                               # supplementary_table_s1_audited_studies.md & submission_and_venue_guide.md
│   └── submissions/                          # 3 active editorial ZIPs + Zenodo deposit archive
│
├── reviews/                                  # Peer-review logs & point-by-point responses
│   └── surface_water_synthesis/              # round_1, round_2, round_3, round_5, round_6
│
├── docs/
│   ├── architecture.md                       # Repository naming & layout contract
│   ├── audits/                               # Forensic audits & brutal repository roadmap
│   ├── guides/                               # Modeling guide & pre-submission checklist
│   └── mindmaps/                             # Conceptual & workflow mindmaps
│
├── tests/                                    # Automated schema, metric, and manuscript integrity tests
│   ├── test_prediction_model.py
│   └── test_repository_integrity.py
│
└── archive/                                  # Retired manuscripts, historical plans, and legacy scripts
```

---

## ⚡ Quick Start & Full Reproduction

### 1. Environment Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
*(Or create the Conda environment via `conda env create -f environment.yml && conda activate heavy-metal`.)*

### 2. Run Pipelines via `Makefile`

```bash
make db       # Rebuild data/processed/heavy_metal.db, CSVs, Parquet exports, and UTM 45N snapping
make studies  # Execute all four active study analysis, meta-regression, figure & ML pipelines
make pdfs     # Compile LaTeX sources to main.pdf across all 4 active manuscripts
make bundles  # Package submission ZIP bundles + Zenodo archive in manuscripts/submissions/
make test     # Run automated unittest suite (tests/test_prediction_model.py & tests/test_repository_integrity.py)
make all      # Full end-to-end rebuild and verification
```

---

## 🔍 Verified Headline Findings

1. **Regulatory Benchmark Discordance ([`surface_water_synthesis`](manuscripts/surface_water_synthesis/main.pdf)):** Under Bangladesh ECR 2023 compared against repealed ECR 1997 standards, potable Lead exceedance jumps from **34.9%** to **85.6%**, formally aligning with the WHO drinking-water guideline; across high-sensitivity spectrometry (`GF-AAS`/`ICP-MS`/`HG-AAS`, $N=97$), Lead median is **0.0200 mg/L** with **83.5%** WHO exceedance, and strictly filtered dissolved assays (`0.45 um`, $N=87$) reach **89.7%** WHO exceedance (`0.0236 mg/L`).
2. **HPI Weighting Concentration ([`surface_water_synthesis`](manuscripts/surface_water_synthesis/main.pdf)):** Quadratic $1/S_i^2$ weighting in the Prasad & Bose HPI concentrates **78.3%** of Core-4 index weight onto Cd (**60.2%**) and Pb (**18.1%**), yielding nearly identical medians across Core-4, Core-5, and All-7 formulations on common subsets and correlating strongly with linear HEI (Spearman $\rho = 0.976$).
3. **Hydrographic Surveillance Deficit ([`surface_water_synthesis`](manuscripts/surface_water_synthesis/main.pdf) & [`systematic_evidence_map`](manuscripts/systematic_evidence_map/main.pdf)):** Across 2,224 major river segments (`4,599.1 km`) inside Bangladesh, surface-water monitoring (`23` unique coordinates) covers **17.0% (`783.3 km`)** at a 25 km Euclidean buffer compared to **38.2%** spatial random expectation (1,000-run Monte Carlo $p \le 0.001$; **83.0%** Euclidean / **89.0%** along-network unmonitored).
4. **Spatial Transferability & Meyer–Pebesma AOA Guardrails ([`sediment_spatial_ml`](manuscripts/sediment_spatial_ml/main.pdf)):** Across `55,668` HydroRIVERS reaches, Meyer–Pebesma Area of Applicability masking confines reliable multi-metal prediction to **31.15% (`17,343` reaches)** for bed sediments and only **0.23% (`127` reaches)** for surface water (`99.77%` outside AOA), preventing speculative national water mapping; within sediment AOA bounds, 10,000-iteration correlated Monte Carlo propagation yields a mean reach-median Håkanson $RI = 463.25$ ($\Pr(RI \ge 600) = 0.3579$) vs. unmasked inflation ($RI = 535.25$).
