# Cover Letter for Submission to *Data in Brief*

**To:**  
The Editors  
*Data in Brief* (Elsevier — Gold Open Access; Research4Life Group A Full APC Waiver Route)

**Subject:** Submission of Data Article: *"A Curated and Snapped Geospatial Database of Heavy Metal Concentrations in River Sediments and Waters Across Bangladesh (2010--2025)"*

Dear Editors,

We are pleased to submit our Data Article titled **"A Curated and Snapped Geospatial Database of Heavy Metal Concentrations in River Sediments and Waters Across Bangladesh (2010--2025)"** (formatted for Elsevier's mandatory *Data in Brief* Word template) for consideration in *Data in Brief*.

### Overview and Value for Reuse
1. **Deduplicated, Audited Corpus:** 503 verified primary analytical records (250 bed sediment across 16 campaigns; 253 surface water across 11 trace-metal and 5 bulk campaigns) compiled from 28 peer-reviewed articles (2010--2025) after quarantining 2 cross-article duplicate campaigns (`P21`, `P25`; 12 rows) and dropping 42 within-article clone rows.
2. **Tier-Disaggregated UTM Zone 45N Snapping:** Registers 211 physical sampling stations via composite `Station_UID` primary keys (49 Tier 1 exact GPS, 39 Tier 2 reach box/centroid proxies, 123 Tier 3 descriptive names) and snaps all 88 coordinate-bearing sites in `EPSG:32645` to HydroSHEDS HydroRIVERS (Tier 1 GPS mean offset: 222.9 m, median: 169.6 m, 100.0% $\le 1,000$ m; Tier 2 proxy mean offset: 749.2 m; combined mean: 456.1 m).
3. **Explicit Phase, Errata, and Censoring Fields:** Provides declarative PDF errata verification (`P10` Cd, `P17` DTPA Cu/Zn separation, `P06` $\mu\text{g/L}$ Pb), three-tier `Water_Phase_Class`, spectrometry stratification, explicit `<LOD` flags (`Censored_Flag = 1`), and multi-format FAIR distribution (9-table SQLite `heavy_metal.db`, CSV, Apache Parquet, GeoPackage) linked via Zenodo DOI (minted prior to final submission).

### Declarations
- Every author is affiliated exclusively with Bangladeshi institutions (Research4Life Group A country).
- No retired or archived drafts from this repository have ever been submitted, presented, or posted as preprints elsewhere.
- The manuscript is original, approved by all four authors, and free of competing financial interests.

Sincerely,  
**The Authors**  
Corresponding Author: `author.one@university.edu`
