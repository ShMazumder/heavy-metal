# Cover Letter for Submission to *Data in Brief*

**Date:** December 14, 2026  

**To:**  
The Editors  
*Data in Brief* (Elsevier — Subscription / No-APC Route Available)

**Subject:** Submission of Data Article: *"A Curated and Snapped Geospatial Database of Heavy Metal Concentrations in River Sediments and Waters Across Bangladesh (2010–2025)"*

Dear Editors,

We are pleased to submit our Data Article titled **"A Curated and Snapped Geospatial Database of Heavy Metal Concentrations in River Sediments and Waters Across Bangladesh (2010–2025)"** for consideration for publication in *Data in Brief*.

### Overview and Value to the Scientific Community
Heavy metal contamination in deltaic river systems poses severe environmental and public health risks to over 170 million people in Bangladesh. Although dozens of environmental studies have been published since 2010, the data have remained trapped in unstructured PDF tables, lack standardized coordinate validation, and conflate filtered dissolved solutes with total acid-digested or benthic sediment sinks.

To provide the scientific community with an open, harmonized digital asset, we have compiled, standardized, and hydrologically snapped a nationwide geospatial database of river heavy metals in Bangladesh:
1. **Curated & Provenance-Tracked Corpus:** 557 verified analytical records (289 bed sediment assays across 17 investigations and 268 surface water assays spanning 12 metal investigations and 5 bulk water-quality investigations across 12 major river systems) extracted from 28 peer-reviewed studies (2010–2025). The dataset uniquely indexes 222 distinct physical sampling stations (disambiguated by canonical `Station_UID` primary keys; 89 georeferenced stations with verified published coordinates across 62 unique coordinate locations, and 133 descriptive local gazetteer stations).
2. **Topological HydroSHEDS Snapping:** All 89 georeferenced sampling stations are projected to metric UTM Zone 45N (EPSG:32645) and snapped to reach polylines of the global HydroSHEDS HydroRIVERS v1.0 hydrographic network (mean offset: 460.5 m, median: 364.9 m, max: 1,854.4 m; 66.3% within 500 m, 96.6% within 1,000 m), enriching chemical observations with cumulative upstream catchment area, Strahler stream order, mean annual discharge, and distance to outlet.
3. **Analytical & Phase Stratification:** Includes three-tier water filtration phase classification (`Water_Phase_Class`), spectrometry sensitivity stratification separating GF-AAS/HG-AAS/ICP-MS (`N=97`) from Flame-AAS detection limits, Upper Continental Crust (UCC) geochemical plausibility checks, and an automated unit-test validation suite (`tests/test_repository_integrity.py`) alongside transparent single-curator provenance logs (`study_extraction_evidence.csv`, `data/results/surface_water_synthesis/audit_log.csv`).
4. **FAIR & Multi-Format Distribution:** Distributed under CC-BY 4.0 / MIT licensing as a relational SQLite database (`heavy_metal.db`, 8 tables, 2 views), flat CSVs, Apache Parquet, and GeoPackage files, complete with query examples in Python and R.

### Declarations
- The dataset and code are openly curated in the GitHub repository (`https://github.com/ShMazumder/heavy-metal`) with a reproducible Zenodo archival bundle (`scripts/package_zenodo_deposit.sh`; Zenodo DOI pending minting upon repository deposition).
- The manuscript is original and not under consideration elsewhere.
- All authors have approved the submission.
- No competing financial interests exist.

Thank you for your consideration.

Sincerely,  
**The Authors**  
Corresponding Author: `author.one@university.edu`
