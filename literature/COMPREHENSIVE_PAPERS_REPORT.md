# Comprehensive Observation Report: All Primary Analyzed (`P01`–`P28`), Comparative, and Methodological Papers (41 Works)

**Workspace:** `literature/`  
**Generated:** 2026-12-14  
**Total Literature Observed:** **41 papers** — **28** primary analyzed PDFs ([literature/primary/](primary/)), **8** full-text-inspected comparative & methodological papers (**7** local OA PDFs in [literature/comparative/](comparative/) and [literature/methodology/](methodology/), plus **1** user-provided OA PDF read in full across all 8 pages: *Haddaway et al., 2018*), and **5** paywalled/gated works verified via Crossref metadata.

> [!WARNING]
> **Critical New Audit Finding Discovered During `P10` Full-PDF Inspection:** Direct inspection of [P10_Nur_E_Alam_et_al_2022_Karnaphuli.pdf](primary/P10_Nur_E_Alam_et_al_2022_Karnaphuli.pdf) (p. 8) shows that actual bed-sediment **Cd** in *Nur-E-Alam et al. (2022)* ranged from **0.77–1.17 mg/kg (mean 0.94 mg/kg)**, whereas `data/processed/sediment_data.csv` accidentally copied **Cr** (`33.91–65.47 mg/kg`, `N=15`) into `Cd_mg_kg_dw`. Because `P10` is ungeoreferenced (`GeoStns=0`), Paper 5 ML and Paper 2 water analyses are **unaffected**, but `P10` explains `Cd Max = 65.47 mg/kg` in Paper 4 Table 2 and pooled sediment Cd upper tail in Paper 3.

---

## Executive Inventory Summary

| Category | Count | Location / Access Status | Usage Across Our Repository |
|---|---|---|---|
| **Primary Analyzed Corpus (`P01`–`P28`)** | 28 PDFs | Local in `literature/primary/` (`557` total assays: `289` sediment, `268` water; `222` physical `Station_UID`s across `12` rivers) | **17** water studies (`12` metal + `5` bulk WQ) in **Paper 2**; all **28** in **Paper 3** & **Paper 4**; **11** georeferenced sediment (`N=134`) + **8** georeferenced water metal contrast in **Paper 5** |
| **Full-Text Inspected Comparative & Method Works** | 8 papers | 7 local PDFs in `literature/comparative/` (`Das_2025`, `Hasi_2025`, `Islam_2018`, `Pandit_2025`, `Proshad_2025`) & `literature/methodology/` (`Meyer_Pebesma_2021`, `Page_2021`), plus all 8 pp of user-supplied `Haddaway_2018` | Benchmarking against competing syntheses (Papers 2–5); PRISMA 2020, ROSES, & Meyer–Pebesma AOA methods (`Page_2021`, `Haddaway_2018`, `Meyer_Pebesma_2021`); exclusion proof for corrupted `Hasi_2025` augmentation |
| **Closed/Gated Comparative & Method Works** | 5 works | Audited via Crossref API (`Bilal_2023`, `Kumar_2024`, `Shammi_2024`, `Proshad_2024`, `Lehner_Grill_2013`); no paywall bypass | Comparative positioning (Papers 2, 3, 5); HydroRIVERS v1.0 backbone (`Lehner_Grill_2013`) |

---

## Part I — Primary Analyzed Literature Corpus (`P01`–`P28`, 28 PDFs)

### P01 — Islam et al. (2017/2018) · Buriganga River (`Sediment`, `N=30`)
- **PDF & DOI:** [P01_Islam_et_al_2017_Buriganga.pdf](primary/P01_Islam_et_al_2017_Buriganga.pdf) (`23 pp`) | *Human and Ecological Risk Assessment* | `10.1080/10807039.2017.1397499`
- **Core Contributions:** Multi-season trace-element baseline (`Pb, Cr, Cd, As, Ni, Cu`) along urban-industrial Buriganga bed sediments showing extreme battery/tannery enrichment.
- **Methods:** ICP-MS (`Agilent 7700`), `<106 um` dry-weight sieving, `NMIJ CRM 7303`, `15` physical stations (`0` GPS coordinates) across `3` seasons (`Dry, Pre-monsoon, Monsoon`), ecological risk (`CF, PLI, Igeo, RI`).
- **Research Questions (RQ):** How severely do seasonal regimes and urban-industrial effluents elevate trace metals and potential ecological risk across Buriganga sediments?
- **Research Outcomes:** Severe hotspot peaks in bed sediment (`Pb 43.0–3,312.0` [med `168.0`], `Cr 17.0–841.0` [med `106.0`], `Cd 2.0–18.0` [med `6.45`], `As 7.6–67.0` [med `16.0`], `Ni 61.0–539.0`, `Cu 61.6–712.0` mg/kg dw).
- **Limitations:** No tabulated GPS coordinates (`Tier 3`, `GeoStns=0`); numerical LOD/LOQ not tabulated in text.
- **What We Are Solving:** Assigns `15` disambiguated `Station_UID`s, documents `<106 um` grain-size fraction bias in Paper 3's 8-domain CEE audit, and prevents ungeoreferenced leakage into Paper 5 spatial ML.
- **What We Used From It:** All `30` sediment rows in **Paper 3** (meta-regression & enrichment) and **Paper 4** (`heavy_metal.db`); excluded from Paper 5 ML due to `GeoStns=0`.

### P02 — Bhuiyan et al. (2015) · Buriganga River (`Sediment & Water`, `N=30`)
- **PDF & DOI:** [P02_Bhuiyan_et_al_2015_Buriganga.pdf](primary/P02_Bhuiyan_et_al_2015_Buriganga.pdf) (`21 pp`) | *Environ. Monit. Assess.* | `10.1007/s10661-014-4075-0`
- **Core Contributions:** Coupled multi-season assessment of dissolved water (`0.45 um` filtered) and tannery-impacted Buriganga sediments (`Cr` > `1,800 mg/kg`), pairing AAS water data with XRF/NAA/AAS sediment assays and multivariate source apportionment.
- **Methods:** Water: `PerkinElmer 3110` Flame-AAS after **pre-acidification 0.45 um Millipore filtration** (`Pre_Acid_045um_Dissolved`); Sediment: EDXRF/NAA/AAS; `NIST SRM-1640` & IAEA SRMs; explicit MLDs tabulated; `15` DB station rows collapsing to `1` unique centroid (`3` seasons: Pre-monsoon, Monsoon, Post-monsoon).
- **RQ:** What geochemical associations and anthropogenic sources control dissolved vs. benthic heavy metal pollution in Dhaka's Buriganga corridor?
- **Research Outcomes:** Water (`N=15`): `Pb 0.0199–0.21` (med `0.12`), `Cr 0.012–0.18` (med `0.11`), `Cd 0.0099–0.09` (med `0.07`), `As 0.0099–0.22` (med `0.14`) mg/L; Sediment (`N=15`): extreme Hazaribagh tannery `Cr 1,019–1,884` (med `1,456`), `Pb 50.12–80.2`, `Cd 4.2–11.28` mg/kg dw.
- **Limitations:** Older `Flame-AAS` water sensitivity inflates dissolved medians (`Pb med 0.12` vs `0.02 mg/L` High-Sens); only `1` unique reach centroid extracted for spatial joins.
- **What We Are Solving:** Separates `Pre_Acid_045um_Dissolved` phase rigor from Flame-AAS detection truncation (`Paper 2`/`3`) and groups shared centroids in spatial CV (`Paper 5`).
- **What We Used From It:** `15` water + `15` sediment rows used across **Papers 2, 3, 4, and 5** (paired seasonal HKSJ ratio in Paper 2; `Pre_Acid_045um_Dissolved` subset).

### P03 — Islam et al. (2022) · Old Brahmaputra River (`Sediment`, `N=5`)
- **PDF & DOI:** [P03_Islam_et_al_2022_Old_Brahmaputra.pdf](primary/P03_Islam_et_al_2022_Old_Brahmaputra.pdf) (`30 pp`) | *Chemistry and Ecology* | `10.1080/02757540.2022.2152015`
- **Core Contributions:** Georeferenced rural/agricultural baseline for Old Brahmaputra sediments using high-precision ICP-MS across `5` GPS-resolved sites.
- **Methods:** ICP-MS (`Agilent 7500i`), `<2 mm` nylon sieve, `NMIJ CRM 7303-a` triplicate QA, single winter dry grab (`5` stations, `5` unique WGS84 coordinates).
- **RQ:** What is the spatial contamination and ecological risk status of sediments in an agriculturally dominated tributary outside Dhaka/Chattogram?
- **Research Outcomes:** Lower industrial signature for Pb/Cr (`Pb 7.29–32.29`, `Cr 23.91–41.5`, `As 1.07–3.24` mg/kg) alongside moderate `Cd` (`0.47–4.92`, med `4.36 mg/kg`) and `Ni` (`49.02–78.43 mg/kg`).
- **Limitations:** Single dry-season grab (`N=5`), unstated numerical LOD/LOQ table, coarser `<2 mm` sieving vs. `<106 um` studies.
- **What We Are Solving:** Supplies critical rural/non-industrial contrast so Paper 5 ML does not only learn urban Dhaka/Chattogram hotspots.
- **What We Used From It:** All `5` georeferenced sediment records in **Paper 3, Paper 4, and Paper 5** (`Sediment` LORO/LOSO benchmarks).

### P04 — Hossain et al. (2021) · Buriganga & Turag (`Sediment & Water`, `N=40`)
- **PDF & DOI:** [P04_Hossain_et_al_2021_Buriganga.pdf](primary/P04_Hossain_et_al_2021_Buriganga.pdf) (`16 pp`) | *SN Applied Sciences* | `10.1007/s42452-021-04464-0`
- **Core Contributions:** Four-season comparative multi-matrix assessment (water, sediment, fish) across `10` Dhaka industrial outfalls (`Buriganga, Turag`).
- **Methods:** `PerkinElmer PinAAcle 900H` Flame-AAS (acetylene burner confirmed in Sec. 2.2.3); unfiltered water microwave acid-digested + Whatman No. 1 (`~11 um` coarse filter -> `Unfiltered_or_Coarse`); `4` seasons; no matrix CRM; `10` stations, `0` GPS coordinates.
- **RQ:** How do heavy metal burdens and human health risks vary across four hydrological seasons in Dhaka's Buriganga and Turag rivers?
- **Research Outcomes:** High water totals (`Pb 0.01–0.70`, med `0.275`; `Cr 0.01–7.55`, med `0.73`; `Ni 0.02–2.53`; `Zn 0.28–3.20` mg/L); moderate sediments (`Cr 27.26–158.37`, `Pb 12.44–46.25` mg/kg).
- **Limitations:** `Unfiltered_or_Coarse` digestion inflates aqueous concentrations by dissolving suspended particulates; no matrix CRM or numerical LOD table; `GeoStns=0`.
- **What We Are Solving:** Reclassified `P04` water cleanly out of the old false "0.45 µm dissolved" bucket (`Paper 2`), repaired `Analytical_Instrument_Class = Flame-AAS` from PDF text, and fed paired 4-season contrasts (`Paper 2`).
- **What We Used From It:** `20` water rows in **Paper 2**; all `40` rows in **Paper 3 & 4**; excluded from Paper 5 ML (`GeoStns=0`).

### P05 — Nargis et al. (2019) · Buriganga (`Sediment`, `N=14`)
- **PDF & DOI:** [P05_Nargis_et_al_2019_Buriganga.pdf](primary/P05_Nargis_et_al_2019_Buriganga.pdf) (`14 pp`) | *Int. J. Environ. Sci. Technol.* | `10.1007/s13762-018-1822-8`
- **Core Contributions:** Georeferenced (`7` unique coordinates) ICP-MS multi-element digestion of Buriganga sediment cores (`14` rows across outfall transects).
- **Methods:** `Spectro MS` ICP-MS (Germany), bulk `HNO3+HF+H2O2` microwave total digestion (stronger silicate dissolution than aqua regia), duplicate CRMs, pre-monsoon grab.
- **RQ:** What is the total-digestion trace element distribution and potential ecological risk in sediments adjacent to Buriganga tannery/industrial zones?
- **Research Outcomes:** Lower `Cd` (`0.18–0.26 mg/kg`) and `As` (`0.01–0.38 mg/kg`) than earlier aqua-regia Dhaka studies, `Cr 21.34–76.44`, `Pb 3.11–45.22`, `Zn 14.59–122.72` mg/kg dw (post-tannery relocation shift signal).
- **Limitations:** Single pre-monsoon snapshot; `HF` total digestion vs. pseudo-total aqua regia elsewhere introduces cross-study methodological heterogeneity.
- **What We Are Solving:** Quantifies total vs. pseudo-total digestion variance in Paper 3's CEE appraisal and supplies `7` uniquely GPS-pinned training points for Paper 5 sediment ML.
- **What We Used From It:** All `14` sediment records across **Papers 3, 4, and 5**.

### P06 — Baki et al. (2019) · Buriganga & Turag (`Water`, `N=6`)
- **PDF & DOI:** [P06_Baki_et_al_2019_Buriganga.pdf](primary/P06_Baki_et_al_2019_Buriganga.pdf) (`13 pp`) | *Environ. Geochem. Health* | `10.1007/s10653-019-00386-4`
- **Core Contributions:** Two-season (`Pre-monsoon, Post-monsoon`) water-and-fish trophic bioaccumulation audit across Dhaka's Buriganga and Turag.
- **Methods:** `Flame-AAS`, bulk Whatman 41 (`~20–25 um` coarse filter -> `Unfiltered_or_Coarse`), no matrix CRM, `2` georeferenced river-level stations (`2` unique coordinates).
- **RQ:** Do urban river waters transfer toxic metals into commercially harvested freshwater fishes (*Puntius ticto*, *Heteropneustes fossilis*, *Channa punctatus*)?
- **Research Outcomes:** Low reported dissolved-range values (`Cr 0.0098–0.0129`, `Cd 0.00297`, `As 0.00297–0.00825`, `Ni 0.00055–0.01085` mg/L) dominated by BDL/flat values (`Cd = 0.00297`, `Cu = 0.00495`).
- **Limitations:** Coarse Whatman 41 filtration, censored flat values without LOD table, only `N=6` observations; BibTeX year originally mis-labeled `2018` (`Baki2019` fixed against Crossref).
- **What We Are Solving:** Fixed BibTeX year (`Baki2019`), classified water phase (`Unfiltered_or_Coarse`), and retained seasonal pairs in Paper 2.
- **What We Used From It:** All `6` water rows in **Papers 2, 3, 4, and 5** (Water contrast).

### P07 — Kadir et al. (2022) · Surma River (`Bulk WQ`, `N=12`)
- **PDF & DOI:** [P07_Kadir_et_al_2022_Surma.pdf](primary/P07_Kadir_et_al_2022_Surma.pdf) (`16 pp`) | *Water* | `10.3390/w14010017`
- **Core Contributions:** Quantifies LULC-driven bulk physicochemical degradation (`pH, DO, EC, TDS, TSS, BOD`) across georeferenced upper Surma stations (`Sylhet`).
- **Methods:** Multiparameter field probes (`Bulk_WQ_Only`; no trace metals), `3` GPS-pinned stations (`3` unique coordinates), `12` seasonal/site observations.
- **RQ:** How do watershed land-use changes govern spatiotemporal physicochemical water quality in the northeastern Surma River?
- **Research Outcomes:** Documents urban Sylhet DO depletion and BOD/TSS shifts across upper Surma reaches (no heavy metal assays).
- **Limitations:** Does not quantify dissolved or particulate heavy metals (`As..Zn` all null).
- **What We Are Solving:** Isolated cleanly into `Bulk_WQ_Only` so bulk physicochemical studies never pollute heavy-metal exceedance denominators in Paper 2 or Paper 3.
- **What We Used From It:** Context/physicochemical corpus in **Papers 2, 3, and 4**; excluded from Paper 2 metal exceedances & Paper 5 trace-metal ML targets.

### P08 — Hasan et al. (2024) · Five Major Rivers (`Water`, `N=15`)
- **PDF & DOI:** [P08_Hasan_et_al_2024_Buriganga.pdf](primary/P08_Hasan_et_al_2024_Buriganga.pdf) (`23 pp`) | *Pollution* | `10.22059/poll.2024.368080.2137`
- **Core Contributions:** Rare synchronous three-season comparative snapshot across **five** major Bangladeshi rivers (`Buriganga, Karnaphuli, Meghna, Padma, Shitalakhya`).
- **Methods:** `PerkinElmer PinAAcle 900H` Flame-AAS, unfiltered water acidified + microwave `HNO3+H2O2` digestion prior to filtration (`Unfiltered_or_Coarse`), `5` stations (`5` unique `REACH_BOUNDING_BOX` midpoints after our audit fix; `P08_Padma_S1` snaps `1,406.9 m` to wide Padma mainstem HydroRIVERS line).
- **RQ:** How do trace metal burdens differ simultaneously across Bangladesh's five primary industrial and transboundary river corridors?
- **Research Outcomes:** Wide multi-river gradients in total recoverable water (`Pb 0.011–0.343`, med `0.197`; `Cr 0.021–5.531`, med `0.060`; `Cd 0.0–0.081`, med `0.015`; `Ni 0.018–2.888`, med `0.667` mg/L).
- **Limitations:** No matrix CRM, no numerical LOD table, unfiltered microwave acid digestion (contradicting the repository's prior false `"0.45 µm filtered"` label), reach bounding-box coordinates (`Tier 2`).
- **What We Are Solving:** Reclassified `P08` precision (`REACH_BOUNDING_BOX`) and phase (`Unfiltered_or_Coarse`), plus resolved local `S1`–`S5` cross-river ID collisions with `Station_UID`.
- **What We Used From It:** All `15` water rows in **Papers 2, 3, 4, and 5** (crucial multi-river Water contrast).

### P09 — Ali et al. (2016) · Karnaphuli (`Sediment & Water`, `N=40`)
- **PDF & DOI:** [P09_Ali_et_al_2016_Karnaphuli.pdf](primary/P09_Ali_et_al_2016_Karnaphuli.pdf) (`9 pp`) | *Environ. Nanotechnol. Monit. Manag.* | `10.1016/j.enmm.2016.01.002`
- **Core Contributions:** Gold-standard 4-season, `10`-GPS-station paired water-and-sediment baseline for the industrial Chattogram Karnaphuli corridor.
- **Methods:** `Analytik Jena ZEEnit 700P` (`GF-AAS / HG-AAS`), pre-acidification `0.45 um` filtration (`Pre_Acid_045um_Dissolved`), sediment `<2 mm`, `DORM-4` CRM (`89–99%` recovery), `10` unique WGS84 coordinates, `4` seasons.
- **RQ:** What are the spatial gradients and seasonal ecological risks of `As, Pb, Cr, Cd` across industrial and estuarine zones of the Karnaphuli River?
- **Research Outcomes:** Dissolved water (`N=20`): `Pb 0.0053–0.0275` (med `0.0121`), `Cr 0.0461–0.1124` (med `0.0792`), `Cd 0.0025–0.0183` (med `0.0073`), `As 0.0133–0.0539` (med `0.0289`) mg/L; Sediment (`N=20`): `Pb 21.98–73.42`, `Cr 37.23–160.32`, `Cd 0.63–3.56`, `As 11.56–35.48` mg/kg dw.
- **Limitations:** Covers only `4` elements (`no Ni, Cu, Zn`); LODs cited in external supplement rather than main article text.
- **What We Are Solving:** Anchors High-Sens `Pre_Acid_045um_Dissolved` proof (`Paper 2/3/4`) and provides `10` distinct GPS coordinates driving Chattogram representation in Paper 5.
- **What We Used From It:** All `20` water + `20` sediment records across **Papers 2, 3, 4, and 5**.

### P10 — Nur-E-Alam et al. (2022) · Karnaphuli (`Sediment`, `N=15`)
- **PDF & DOI:** [P10_Nur_E_Alam_et_al_2022_Karnaphuli.pdf](primary/P10_Nur_E_Alam_et_al_2022_Karnaphuli.pdf) (`18 pp`) | *Sustainability* | `10.3390/su14095033`
- **Core Contributions:** Two-season spatial/IDW risk mapping across `15` Karnaphuli port and Kalurghat-to-Patenga stations showing industrial `Cr` exceedance near leather/pulp effluents.
- **Methods:** Flame-AAS, `10-mesh (~2 mm)` dry-weight sieving, blanks/spikes (no matrix CRM), `2` seasons (`Dry, Wet`), `15` stations (`0` GPS coordinates), ArcGIS IDW planar mapping.
- **RQ:** How do sediment pH, organic matter, and Kalurghat-to-Patenga industrial discharges regulate `Cr, Cd, Pb, Ni, Cu, Zn` distributions?
- **Research Outcomes (PDF verified):** `Cr 33.91–65.47 mg/kg` (exceeding USEPA `26 mg/kg`), `Cd 0.77–1.17 mg/kg` (mean `0.94`), `Pb 7.99–11.84 mg/kg` (CSV `10.44` med, max `12.9`), `Ni 2.73–5.36 mg/kg`, `Cu 0.62–1.61 mg/kg`.
- **Limitations:** Flame-AAS without matrix CRM or numerical LOD table; `GeoStns=0`; uses planar ArcGIS IDW rather than HydroRIVERS routing; **DB Extraction Bug Found:** `sediment_data.csv` accidentally copied `Cr` (`33.91–65.47`) into `Cd_mg_kg_dw` instead of `0.77–1.17 mg/kg`!
- **What We Are Solving:** Critiques planar IDW (`Paper 4/5`) and documents `P10` (`Tier 3`) + newly detected `Cd` extraction anomaly for clean follow-up repair.
- **What We Used From It:** `15` sediment rows in **Paper 3** & **Paper 4** (`GeoStns=0`, excluded from Paper 2 and Paper 5 ML).

### P11 — Khatun et al. (2021) · Karnaphuli Estuary (`Water`, `N=6`)
- **PDF & DOI:** [P11_Khatun_et_al_2021_Karnaphuli.pdf](primary/P11_Khatun_et_al_2021_Karnaphuli.pdf) (`14 pp`) | *Toxicol. Environ. Health Sci.* | `10.1007/s13530-021-00101-w`
- **Core Contributions:** Assesses carcinogenic/non-carcinogenic human health risks from Karnaphuli estuarine water and commonly consumed fishes (`Cr, As, Cu`).
- **Methods:** Mixed `Flame-AAS / GF-AAS`, acidified whole water digested and filtered through Whatman No. 40 (`Unfiltered_or_Coarse`), no matrix CRM (`95–97%` calibration recovery), `3` stations (`GeoStns=0`), single grab.
- **RQ:** Do Karnaphuli estuarine water and commercial fishes pose unacceptable chronic THQ/CR risks to consumers?
- **Research Outcomes:** Elevated `Cr 0.083–0.091 mg/L` (`N=6`), trace `As 0.0–0.002 mg/L` (`N=4`), `Cu 0.038 mg/L` (`N=1`); fish burdens drove primary EDI concerns.
- **Limitations:** Very small `N=6` single grab, Whatman 40 coarse filtration, `GeoStns=0`, unstated numerical LOD table despite BDL flags.
- **What We Are Solving:** Properly excludes `P11` from `Pre_Acid_045um_Dissolved` (`Paper 2/3`) while handling its mixed `Flame-AAS / GF-AAS` sensitivity tier accurately across Papers 2, 3, and 4.
- **What We Used From It:** `6` water rows in **Papers 2, 3, and 4**; excluded from Paper 5 spatial ML (`GeoStns=0`).

### P12 — Ahmed et al. (2025) · Karnaphuli Estuary (`Sediment`, `N=6`)
- **PDF & DOI:** [P12_Ahmed_et_al_2025_Karnaphuli.pdf](primary/P12_Ahmed_et_al_2025_Karnaphuli.pdf) (`7 pp`) | *J. Trace Elem. Miner.* | `10.1016/j.jtemin.2025.100220`
- **Core Contributions:** Recent 2025 shipyard/navigation footprint survey along Karnaphuli estuary with unusually transparent CRM and LOD/LOQ reporting.
- **Methods:** `PerkinElmer AAnalyst 700` Flame-AAS, `<2 mm` dry-weight sieving, `NMIJ CRM 7303`, explicit LOD & LOQ values tabulated in Section 2.3, `6` stations (`GeoStns=0`).
- **RQ:** How do shipyard and navigation industrial footprints drive benthic trace element contamination in Karnaphuli estuary in 2025?
- **Research Outcomes:** Moderately elevated industrial sediment loads (`Pb 40.48–60.19`, `Cr 77.13–165.29`, `Cd 1.11–2.79`, `Ni 40.31–51.19`, `Cu 53.28–73.66`, `Zn 67.86–83.29` mg/kg dw).
- **Limitations:** Only `6` single-grab sites lacking explicit coordinate table (`GeoStns=0`).
- **What We Are Solving:** Exemplifies best-practice LOD/CRM compliance in Paper 3's 8-domain audit despite spatial coordinate omission.
- **What We Used From It:** `6` sediment rows in **Papers 3 and 4**; excluded from Paper 2 (sediment-only) and Paper 5 ML (`GeoStns=0`).

### P13 — Islam et al. (2015) · Paira River (`Sediment`, `N=16`)
- **PDF & DOI:** [P13_Islam_et_al_2015_Paira.pdf](primary/P13_Islam_et_al_2015_Paira.pdf) (`12 pp`) | *Environ. Earth Sci.* | `10.1007/s12665-014-3538-5`
- **Core Contributions:** First high-precision, GPS-referenced 2-season baseline (`8` unique coordinates) for coastal Paira River sediments in southern Bangladesh.
- **Methods:** `Agilent 7700` ICP-MS, `<106 um` sieving, duplicate CRMs + blanks, `2` seasons (`Summer, Winter`), `8` physical stations across `8` unique GPS coordinates.
- **RQ:** What are the baseline sediment metal concentrations and seasonal variations in an unindustrialized southern coastal Paira corridor?
- **Research Outcomes:** Moderate crustal-to-low enrichment (`Pb 9.1–58.0` [med `19.0`], `Cr 18.0–93.0` [med `43.5`], `Cd 0.15–1.60` [med `0.67`], `As 2.6–29.0` [med `7.45`], `Ni 20.0–63.0`, `Cu 10.0–65.0` mg/kg dw).
- **Limitations:** Numerical LOD/LOQ table omitted from main article text; excludes `Zn`.
- **What We Are Solving:** Provides crucial southern coastal Tier-1 GPS anchors (`8` unique points) enabling Paper 5 cross-basin (`LORO`) testing outside Dhaka.
- **What We Used From It:** All `16` georeferenced sediment rows in **Papers 3, 4, and 5**.

### P14 — Islam et al. (2017) · Paira River (`Sediment`, `N=24`)
- **PDF & DOI:** [P14_Islam_et_al_2017_Paira.pdf](primary/P14_Islam_et_al_2017_Paira.pdf) (`13 pp`) | *AIMS Environ. Sci.* | `10.3934/environsci.2017.2.310`
- **Core Contributions:** Three-season sediment-and-fish trophic survey on Paira River with explicit `ng/kg` ICP-MS detection limits and dual CRMs (`NMIJ CRM 7303`, `DORM-2`).
- **Methods:** ICP-MS (Yokohama National Univ.), `<2 mm` sieving, `3` seasons (`Summer, Monsoon, Winter`), `8` station rows mapped to `1` study-area `REACH_BOUNDING_BOX` midpoint (`22.399204, 90.413646`) after our audit repair.
- **RQ:** How do seasonal hydrological cycles alter trace element accumulation across Paira sediments and estuarine fishes?
- **Research Outcomes:** Consistent Paira benthic signature (`Pb 12.0–49.0`, med `19.0`; `Cr 26.0–67.0`, med `41.0`; `Cd 0.38–1.20`, med `0.60`; `As 4.0–27.0`, med `9.0` mg/kg dw).
- **Limitations:** Source PDF only prints study-area bounding box (`Tier 2`), previously mislabeled `Tier 1 EXACT_POINT_DD` in the database.
- **What We Are Solving:** Repaired Paira centroid (`22.399204, 90.413646`) & downgraded to `REACH_BOUNDING_BOX` (`Tier 2`) so coordinate-grouped CV does not treat bounding-box replicates as distinct independent locations.
- **What We Used From It:** All `24` sediment records across **Papers 3, 4, and 5**.

### P15 — Dey et al. (2017) · Karnaphuli (`Bulk WQ`, `N=12`)
- **PDF & DOI:** [P15_Dey_et_al_2017_Karnaphuli.pdf](primary/P15_Dey_et_al_2017_Karnaphuli.pdf) (`8 pp`) | *J. Pure Appl. Microbiol.* | `10.22207/JPAM.11.4.10`
- **Core Contributions:** Physicochemical and bacteriological sanitation profile across `4` Karnaphuli municipal/port outfalls.
- **Methods:** APHA field probes & titrimetric/colorimetric BOD/COD (`Bulk_WQ_Only`, zero metals), `4` stations (`GeoStns=0`), `12` records.
- **RQ:** How severely do municipal and industrial discharges degrade sanitary physicochemical and coliform water quality along Karnaphuli port reaches?
- **Research Outcomes:** Documents hypoxic/organic pollution stress (`pH, DO, EC, TDS, TSS, BOD, COD, Temp`, all `N=12`).
- **Limitations:** No trace metal assays, no GPS coordinates, no analytical CRM/LOD applicable.
- **What We Are Solving:** Backfilled previously missing `Detection_Method` in `studies.csv` and segregated strictly into `Bulk_WQ_Only`.
- **What We Used From It:** Physicochemical corpus metadata in **Papers 2, 3, and 4**; excluded from trace-metal analytics & Paper 5 ML.

### P16 — Uddin et al. (2020) · Karnaphuli Estuary (`Bulk WQ`, `N=60`)
- **PDF & DOI:** [P16_Uddin_et_al_2020_Karnaphuli.pdf](primary/P16_Uddin_et_al_2020_Karnaphuli.pdf) (`18 pp`) | *Water Science* | `10.1080/11104929.2020.1803662`
- **Core Contributions:** Large `10`-station, 2-season GPS-resolved salinity/corrosivity survey (`N=60`) across the tidal Karnaphuli estuary.
- **Methods:** APHA probes + `Shimadzu UV-1650PC` spectrophotometer (`Bulk_WQ_Only`), `10` unique WGS84 coordinates, `Dry` and `Monsoon` seasons (`pH, TDS, Temp`).
- **RQ:** What seasonal salinity and corrosivity gradients characterize Chattogram's tidal Karnaphuli estuary?
- **Research Outcomes:** Quantifies dry-vs-monsoon TDS/pH tidal intrusion across `60` estuarine observations (`GeoStns=10`).
- **Limitations:** No trace elements analyzed; originally missing `Detection_Method` in `studies.csv`.
- **What We Are Solving:** Repaired `studies.csv` method metadata (`Shimadzu UV-1650PC & APHA meters`) and segregated cleanly from metal denominators.
- **What We Used From It:** Physicochemical metadata and estuarine spatial footprint context in **Papers 2, 3, and 4**.

### P17 — Acharjee et al. (2022) · Surma River (`Sediment`, `N=15`)
- **PDF & DOI:** [P17_Acharjee_et_al_2022_Surma.pdf](primary/P17_Acharjee_et_al_2022_Surma.pdf) (`16 pp`) | *Water* | `10.3390/w14020180`
- **Core Contributions:** Coupled Monte Carlo + PCA ecological risk appraisal of `15` urban Sylhet Surma sediment stations across Pre/Post-monsoon.
- **Methods:** `Shimadzu AA-7000` Flame-AAS; **critical dual digestion**: `HNO3-HClO4` for `Ni, Pb, Cd` vs. **DTPA bioavailable extraction** for `Cu, Zn`; local SRDI reference soil (no international CRM); `15` stations at `1` unique centroid; `2` seasons.
- **RQ:** What is the probabilistic ecological risk (`Monte Carlo`) and multivariate apportionment of metals in Surma urban sediments?
- **Research Outcomes:** Ultra-low DTPA-extracted `Cu` (`0.25–1.33`, med `0.48`) and `Zn` (`0.02–0.16`, med `0.06` mg/kg) alongside total-acid `Cd` (`2.25–52.5`, med `9.6`), `Pb` (`0.34–12.88`), `Ni` (`6.69–19.35`) mg/kg dw.
- **Limitations:** **Mixing DTPA bioavailable `Cu/Zn` (~100x lower than total digestion) with pseudo-total acid datasets creates severe extraction bias**; only `1` coordinate centroid; BibTeX metadata originally corrupted (`Acharjee2022` fixed).
- **What We Are Solving:** Explicitly flags `P17` DTPA vs. pseudo-total mismatch in **Paper 3** & **Paper 5** discussion and fixes BibTeX metadata.
- **What We Used From It:** `15` sediment records in **Paper 3**, **Paper 4**, and **Paper 5** (`Sediment` modeling benchmark).

### P18 — Ali et al. (2021) · Kirtankhola River (`Sediment & Water`, `N=60`)
- **PDF & DOI:** [P18_Ali_et_al_2021_Kirtankhola.pdf](primary/P18_Ali_et_al_2021_Kirtankhola.pdf) (`17 pp`) | *Toxin Reviews* | `10.1080/15569543.2021.2001829`
- **Core Contributions:** Largest single-river 4-season paired study (`30` dissolved water + `30` sediment = `60` rows) on the fish-resource Kirtankhola River in Barishal.
- **Methods:** `Analytik Jena ZEEnit 700P` (`GF-AAS / HG-AAS`), pre-acidification `0.45 um` filtration (`Pre_Acid_045um_Dissolved`), `<106 um` sediment sieving, `DORM-4` & `NMIJ CRM 7303`, `10` stations across `4` seasons; PDF prints DMS typo bounding box for Barishal transect.
- **RQ:** How do four seasonal hydrological regimes govern dissolved and benthic `As, Pb, Cr, Cd` risk along Kirtankhola's Barishal fish corridor?
- **Research Outcomes:** High-Sens dissolved water (`N=30`): `Pb 0.0080–0.0357` (med `0.0189`), `Cr 0.0126–0.0487` (med `0.0315`), `Cd 1e-5–0.0016` (med `0.00058`), `As 0.0017–0.0073` (med `0.0049`) mg/L; Sediment (`N=30`): `Pb 6.37–41.43`, `Cr 14.76–47.08`, `Cd 0.01–2.03`, `As 2.09–6.89` mg/kg dw.
- **Limitations:** Original DB mis-parsed DMS typo into Bhola (`22.122, 90.654`) & labeled `Tier 1 EXACT_POINT_DD` across `10` co-located labels; cited as wrong year (`Ali2020`) in manuscripts; unstated numerical LOD table.
- **What We Are Solving:** Repaired coordinates to Barishal Kirtankhola (`22.685327, 90.366286`, `REACH_BOUNDING_BOX`, snapping `493.2 m` to `HYRIV_ID 41095527`), fixed BibTeX to `Ali2021`, and corrected spatial coverage/ML/null-model metrics across all 4 papers.
- **What We Used From It:** `30` water + `30` sediment records across **Papers 2, 3, 4, and 5** (largest `Pre_Acid_045um_Dissolved` contributor).

### P19 — Proshad et al. (2019) · Rupsa River (`Sediment`, `N=42`)
- **PDF & DOI:** [P19_Proshad_et_al_2019_Rupsa.pdf](primary/P19_Proshad_et_al_2019_Rupsa.pdf) (`26 pp`) | *Toxin Reviews* | `10.1080/15569543.2018.1564143`
- **Core Contributions:** Largest Khulna-city benthic dataset (`42` records across `21` industrial Rupsa stations in Summer & Winter) via ICP-MS.
- **Methods:** `Agilent 7700` ICP-MS, `<106 um` sieving, duplicate CRMs + blanks, `2` seasons, `21` stations (`GeoStns=0`).
- **RQ:** How do Khulna city shipyards, fish-processing, and power discharges contaminate Rupsa bed sediments across dry and wet seasons?
- **Research Outcomes:** Elevated `Cu` (`6.45–151.84`, med `61.83`), `Ni` (`4.42–151.48`, med `34.08`), `Pb` (`5.48–80.67`, med `30.25`), `Cd` (`0.94–7.46`, med `2.19`) mg/kg dw.
- **Limitations:** Omitted numerical coordinates (`Tier 3`, `GeoStns=0`) and unstated numerical LOD table.
- **What We Are Solving:** Quantifies spatial blindness impact in **Paper 3** (large ICP-MS study unusable for spatial ML due to zero coordinates).
- **What We Used From It:** `42` sediment rows in **Papers 3 and 4**; excluded from Paper 2 and Paper 5 ML (`GeoStns=0`).

### P20 — Proshad et al. (2021) · Rupsa River (`Water`, `N=5`)
- **PDF & DOI:** [P20_Proshad_et_al_2021_Rupsa.pdf](primary/P20_Proshad_et_al_2021_Rupsa.pdf) (`13 pp`) | *ESPR* | `10.1007/s11356-021-13077-4`
- **Core Contributions:** Multivariate toxicity & cancer/non-cancer risk evaluation on Khulna industrial waterways using ICP-MS.
- **Methods:** `Agilent 7700` ICP-MS; **whole water acidified (pH~1), microwave digested (`HNO3+HCl`), then 0.45 um PTFE filtered -> `Post_Digest_Total`**; blanks/duplicates (no matrix CRM in PDF); `REACH_BOUNDING_BOX` (`P20_Rupsa_S1` snaps `1,854.4 m` in wide tidal estuary).
- **RQ:** What spatial multivariate toxicity patterns and human health risks arise from trace metals in Khulna's Rupsa industrial reach?
- **Research Outcomes:** Very tight ICP-MS range (`Pb 0.00709–0.00732`, `Cr 0.0072–0.0089`, `Cd 0.00098–0.00138`, `As 0.00545–0.00605` mg/L).
- **Limitations:** **Post-digestion filtration = total recoverable fraction, NOT dissolved**; shares virtually identical concentration bounds with `P21` (`Proshad et al., 2020`); `P20_Rupsa_S1` is the widest snapping offset (`1,854.4 m`); BibTeX `Proshad2021` year/volume fixed against Crossref.
- **What We Are Solving:** Reclassified out of the false `0.45 µm dissolved` subset into `Post_Digest_Total`, fixed `REACH_BOUNDING_BOX`, and flagged shared `P20`/`P21` data overlap.
- **What We Used From It:** `5` water rows in **Papers 2, 3, 4, and 5** (Water contrast).

### P21 — Proshad et al. (2020) · Rupsa River (`Water`, `N=2`)
- **PDF & DOI:** [P21_Proshad_et_al_2020_Rupsa.pdf](primary/P21_Proshad_et_al_2020_Rupsa.pdf) (`18 pp`) | *Toxin Reviews* | `10.1080/15569543.2020.1780615`
- **Core Contributions:** Heavy metal toxicity index & health risk appraisal in canal/river confluence zones near Khulna industries via ICP-MS.
- **Methods:** `Agilent 7700` ICP-MS, **pre-acidification 0.45 um Millipore filtration** (`Pre_Acid_045um_Dissolved`), CRM analyzed in duplicate, `N=2` station rows (`GeoStns=0`).
- **RQ:** How do novel toxicity indices characterize urban canal confluence waters near Khulna industries?
- **Research Outcomes:** Identical bounding water endpoints to `P20` (`Pb 0.00709–0.00732`, `Cr 0.0072–0.00887`, `Cd 0.000975–0.00138` mg/L).
- **Limitations:** `N=2` summary rows without coordinates (`GeoStns=0`); potential duplicate sampling frame overlap with `P20`; BibTeX `Proshad2020` year/volume fixed against Crossref.
- **What We Are Solving:** Correctly classified as `Pre_Acid_045um_Dissolved` (`Paper 2/3`), repaired BibTeX (`Toxin Reviews 40(4):803–819, 2021` / DOI `2020.1780615`), and flagged potential campaign overlap.
- **What We Used From It:** `2` water rows in **Papers 2, 3, and 4**; excluded from Paper 5 ML (`GeoStns=0`).

### P22 — Islam (2021) · Korotoa River (`Water`, `N=20`)
- **PDF & DOI:** [P22_Islam_2021_Korotoa.pdf](primary/P22_Islam_2021_Korotoa.pdf) (`17 pp`) | *ESPR* | `10.1007/s11356-021-12541-5`
- **Core Contributions:** Rare surface-vs-deep water profile (`20` assays across `5` stations x `2` seasons x `2` depths) in urban Bogura's Korotoa River via ICP-MS + TMDA-70.2 CRM.
- **Methods:** `Agilent 7700` ICP-MS, **pre-acidification 0.45 um Millipore filtration** (`Pre_Acid_045um_Dissolved`), `STD TMDA-70.2` CRM (`96.1–103.3%` recovery), half-LOD substitution documented, `10` station rows (`GeoStns=0`), `Dry & Monsoon`.
- **RQ:** Do trace element burdens differ between surface and bottom-depth waters across Dry and Monsoon regimes in the Korotoa River?
- **Research Outcomes:** Significant aqueous exceedances (`Pb 0.0266–0.0977` [med `0.0459`], `Cr 0.0388–0.173` [med `0.100`], `Cd 0.00039–0.123`, `As 0.0031–0.352`, `Ni 0.033–0.157` mg/L).
- **Limitations:** Coordinates omitted in PDF (`GeoStns=0`). **Previously Corrupted in Repo:** `studies.csv` left `Detection_Method` blank (`NaN`), throwing all 20 ICP-MS rows into `Flame-AAS`, and `study_extraction_evidence.csv` swapped `P22` with `P23`!
- **What We Are Solving:** Populated `P22` = `ICP-MS (Agilent 7700)`, fixed the `P22`/`P23` swap in DB and Paper 3 Table 1, lifting High-Sens dissolved Pb from `N=77` (`79.2%`) to `N=97` (`83.5%` WHO exceedance across Papers 2, 3, and 4).
- **What We Used From It:** All `20` water rows in **Papers 2, 3, and 4**; excluded from Paper 5 spatial ML (`GeoStns=0`).

### P23 — Islam et al. (2022) · Korotoa River (`Bulk WQ`, `N=10`)
- **PDF & DOI:** [P23_Islam_et_al_2022_Korotoa.pdf](primary/P23_Islam_et_al_2022_Korotoa.pdf) (`23 pp`) | *Int. J. Environ. Anal. Chem.* | `10.1080/03067319.2022.2071613`
- **Core Contributions:** Agricultural-corridor physicochemical assessment (`pH, DO, EC, TDS, TSS, BOD, Temp`) across Bogura Korotoa reaches (`Dry & Wet`).
- **Methods:** Extracted Table 3 (`10` bulk WQ rows via multiparameter meters) while PDF also plots Agilent 7800 ICP-MS trace metals in Fig. 2; `STD TMDA-70.2` CRM + MDL Table 1; `10` DB station rows pinned to `1` district centroid (`Tier 2`).
- **RQ:** How do agricultural runoff and seasonal hydrology degrade physicochemical water quality across the Korotoa basin?
- **Research Outcomes:** `10` seasonal bulk WQ profiles extracted cleanly (`pH, DO, EC, TDS, TSS, BOD, Temp` non-null).
- **Limitations:** Metal data locked only in figures (`Fig. 2`), so DB holds bulk WQ only (`Water_Phase_Class = Bulk_WQ_Only`); was erroneously swapped with `P22` before our repair.
- **What We Are Solving:** Fixed `P22`/`P23` swap cleanly in `studies.csv`, `study_extraction_evidence.csv`, and Paper 3 Table 1.
- **What We Used From It:** Physicochemical corpus metadata in **Papers 2, 3, and 4**; excluded from trace-metal targets.

### P24 — Kubra et al. (2022) · Rupsa River (`Sediment`, `N=4`)
- **PDF & DOI:** [P24_Kubra_et_al_2022_Rupsa.pdf](primary/P24_Kubra_et_al_2022_Rupsa.pdf) (`17 pp`) | *Frontiers in Environ. Sci.* | `10.3389/fenvs.2022.778544`
- **Core Contributions:** Ecological & human health risk screening of four priority sediment trace elements (`As, Pb, Cr, Cd`) in Rupsa River using GF-AAS/HG-AAS + `DORM-4`.
- **Methods:** `Analytik Jena ZEEnit 700P` (`GF-AAS / HG-AAS`), `<106 um` sieving, `DORM-4` (`89–99%` recovery), `N=4` single-grab core sites reported as identical summary mean (`Pb 29.21, Cr 43.20, Cd 1.80, As 5.18 mg/kg dw`), `GeoStns=0`.
- **RQ:** What sediment ecological and dermal/ingestion human health risks characterize Rupsa River coastal sediments?
- **Research Outcomes:** Mean sediment enrichment (`Pb 29.21, Cr 43.20, Cd 1.80, As 5.18` mg/kg dw) flagging moderate-to-high Cd risk (`PLI/RI`).
- **Limitations:** Study-mean replication across `4` station rows (`zero variance across rows`), `GeoStns=0`, unstated numerical LOD table.
- **What We Are Solving:** Explicitly scores `Assay_Granularity` in Paper 3 CEE appraisal to distinguish station-resolved rows from study-mean replicates.
- **What We Used From It:** `4` sediment rows in **Paper 3** & **Paper 4**; excluded from Paper 2 and Paper 5 ML (`GeoStns=0`).

### P25 — Islam et al. (2017) · Korotoa River (`Sediment`, `N=10`)
- **PDF & DOI:** [P25_Islam_et_al_2017_Korotoa.pdf](primary/P25_Islam_et_al_2017_Korotoa.pdf) (`43 pp` author MS) | *Arch. Environ. Occup. Health* | `10.1080/19338244.2016.1152946`
- **Core Contributions:** Urban sediment-to-fish (`11` species) bioaccumulation & carcinogenic risk study in northern Bangladesh (Korotoa River).
- **Methods:** `PerkinElmer AAnalyst 300` AAS, `<2 mm` nylon sieving, `NMIJ CRM 7303` & `DORM-2`, rainy-season survey (`10` stations on `1` Bogura district centroid, `Tier 2`).
- **RQ:** How strongly do urban Korotoa sediments transfer `Cr, Ni, Cu, As, Cd, Pb` into 11 local food-fish species?
- **Research Outcomes:** High urban sediment loads (`Pb 44–83` [med `60`], `Cr 57–183` [med `104`], `Cd 0.53–2.8`, `As 5.4–52` [med `22.5`], `Ni 45–163`, `Cu 49–118` mg/kg dw).
- **Limitations:** Shares overlapping numerical min/max station distribution with `P28` (`Islam et al., 2015`, Korotoa); `1` Bogura centroid (`Tier 2`); unstated LOD table.
- **What We Are Solving:** Coordinate-grouped CV (`Paper 5`) prevents centroid leakage across `10` co-located rows, and Paper 3 documents potential campaign overlap with `P28`.
- **What We Used From It:** All `10` sediment records in **Papers 3, 4, and 5**.

### P26 — Haque et al. (2018/2019) · Padma River (`Bulk WQ`, `N=12`)
- **PDF & DOI:** [P26_Haque_et_al_2018_Padma.pdf](primary/P26_Haque_et_al_2018_Padma.pdf) (`8 pp`) | *Applied Water Science* | `10.1007/s13201-018-0885-5`
- **Core Contributions:** Three-season (`Summer, Monsoon, Winter`) physicochemical & bacteriological baseline along `4` GPS-pinned Rajshahi stations on the transboundary Padma mainstem.
- **Methods:** Field meters (`Jenway 3020`, `HACH FF2/DR-2020`, `Adwa AD31`; `Bulk_WQ_Only`), `4` stations (`12` obs), Table 1 DMS GPS coordinates (`S1`–`S4`).
- **RQ:** How do seasonal flood pulses regulate physicochemical parameters and bacterial loads along the Padma River at Rajshahi?
- **Research Outcomes:** Captures Padma transboundary physicochemical dynamics (`pH, DO, EC, TDS, BOD, Temp`, all `N=12`) with `S1`–`S4` coordinates snapping `151.0–609.1 m` to Padma mainstem reaches (`41008978`/`41008979`).
- **Limitations:** No trace metals measured; `P26` `S1`–`S4` GPS coordinates from Table 1 were previously missing (`NaN`) in the repository DB!
- **What We Are Solving:** Extracted and converted all `4` DMS GPS pairs from `P26.pdf` Table 1 into `stations.csv`, improving Rajshahi Padma spatial coverage (`85 -> 89` matched sites across `Papers 2, 3, 4`).
- **What We Used From It:** Spatial hydrographic coverage (`Tier 1`, `4` unique coordinates) & bulk WQ metadata in **Papers 2, 3, and 4**.

### P27 — Mortuza (2024) · Padma River (`Sediment & Water`, `N=6`)
- **PDF & DOI:** [P27_Mortuza_2024_Padma.pdf](primary/P27_Mortuza_2024_Padma.pdf) (`10 pp`) | *Fish. Aquat. Sci.* (`27(2):66-75`) | `10.47853/FAS.2024.e8`
- **Core Contributions:** Recent 2024 three-matrix (`water, sediment, 5 fish species`) survey at Paksey on the Padma mainstem showing unpolluted transboundary baseline relative to Dhaka/Chattogram.
- **Methods:** Flame-AAS (`Merck` standards, acid blanks; no matrix CRM), Whatman No. 42 coarse pre-filtration (`~2.5 um` -> `Unfiltered_or_Coarse`), `3` stations (`2` unique `REACH_BOUNDING_BOX` points; `P27_Padma_S1` snaps `1,026.6 m` to wide braided Padma channel).
- **RQ:** Do water, surface sediments, and fishes along the Padma River at Paksey remain below WHO/FAO/USEPA safety limits?
- **Research Outcomes:** Among the cleanest observed Padma sites (`Water`: `Pb 0.00445–0.00538`, `Cr 0.00475–0.00611`, `Cd 0.00087–0.00175` mg/L; `Sediment`: `Pb 4.79–5.13`, `Cr 4.74–6.29`, `Cd 1.28–2.84`, `Ni 2.16–3.52` mg/kg dw).
- **Limitations:** PDF prints malformed DD-as-DMS (`24°648621'`), uses Flame-AAS without matrix CRM or numerical LOD table, only `N=3` paired points, `BibTeX` previously fabricated `pages = {e8}` and `and others`.
- **What We Are Solving:** Fixed `BibTeX` (`66--75`, single author `Mortuza, M. Golam`), reclassified phase (`Unfiltered_or_Coarse`) and precision (`REACH_BOUNDING_BOX`), and included clean Padma contrast in Paper 5 ML (`ForwardTime >= 2016`).
- **What We Used From It:** `3` water + `3` sediment rows across **Papers 2, 3, 4, and 5**.

### P28 — Islam et al. (2015) · Korotoa River (`Sediment & Water`, `N=40`)
- **PDF & DOI:** [P28_Islam_et_al_2015_Korotoa.pdf](primary/P28_Islam_et_al_2015_Korotoa.pdf) (`10 pp`) | *Ecological Indicators* (`48:282-291`) | `10.1016/j.ecolind.2014.08.016`
- **Core Contributions:** Widely cited urban river contamination baseline (`20` water + `20` sediment assays across `10` Bogura Korotoa sites and `2`/`4` seasons) via ICP-MS.
- **Methods:** ICP-MS, whole water acidified & microwave digested prior to `0.45 um` filtration (`Post_Digest_Total`), `<106 um` sediment sieving, `NMIJ CRM 7303`, `10` DB stations sharing `1` Bogura `DISTRICT_CENTROID_APPROX` (`Tier 2`).
- **RQ:** How strongly do urban and municipal effluents elevate ICP-MS metal concentrations, enrichment factors, and ecological risks in Korotoa water and sediments?
- **Research Outcomes:** High urban signal (`Water`: `Pb 0.008–0.064` [med `0.0305`], `Cr 0.033–0.126` [med `0.0745`], `As 0.010–0.092` [med `0.0335`] mg/L; `Sediment`: `Pb 36–83` [med `57.5`], `Cr 55–183` [med `99`], `As 2.6–52` [med `19`], `Ni 37–163` [med `99.5`] mg/kg dw).
- **Limitations:** **Water fraction is post-digestion total (`Post_Digest_Total`), NOT dissolved**; all `10` stations resolve only to `1` district centroid (`Tier 2`, previously mis-rated Tier 1 in evidence CSV); unstated numerical LOD table.
- **What We Are Solving:** Fixed `Water_Phase_Class` (`Post_Digest_Total`), corrected evidence matrix to `District_Centroid` (`Tier 2`), and applied centroid-grouped CV (`Paper 5`).
- **What We Used From It:** All `20` water + `20` sediment records across **Papers 2, 3, 4, and 5**.

---

## Part II — Downloaded Related & Comparative Papers (`7` Open-Access / Source PDFs in `literature/comparative/`)

### C01 — Islam et al. (2018) · Critical Multi-Matrix Review of Bangladesh
- **PDF & DOI:** [Islam_2018_IJERPH_Bangladesh_HM_Review.pdf](comparative/Islam_2018_IJERPH_Bangladesh_HM_Review.pdf) (`16 pp`) | *IJERPH* `15(12):2825` | `10.3390/ijerph15122825`
- **Core Contributions:** Foundational national narrative synthesis identifying industrial/geological hotspots (`Buriganga, Turag, Shitalakhya, Karnaphuli`; groundwater `As`) across soil, water, and foods.
- **Methods:** Literature narrative review aggregating concentration ranges across Bangladeshi cities, rivers, soils, and foods against safety benchmarks.
- **RQ:** What are the primary geographic hotspots and multi-matrix exposure pathways of heavy metals and metalloids across Bangladesh?
- **Research Outcomes:** Identified textile, leather, electroplating, traffic, sewage irrigation, and geogenic As as primary sources, naming Buriganga, Turag, Shitalakhya, and Karnaphuli as premier aquatic hotspots.
- **Limitations:** Lacks PRISMA/ROSES systematic screening logs, quantitative meta-regression, instrumental LOD/filtration stratification, ECR 2023 statutory update, or spatial hydrographic modeling.
- **What We Are Solving:** Modernizes the 2010–2025 evidence base with PRISMA 2020 + 8-domain CEE appraisal (`Paper 3`), analytical truncation & ECR 2023 audits (`Paper 2`), SQLite/GeoPackage curation (`Paper 4`), and spatial ML (`Paper 5`).
- **What We Used From It:** Baseline national background citation (`Papers 2, 3, 4`).

### C02 — Pandit et al. (2025) · 20-Year Bangladesh River Water PRISMA Review (*Full 18-Page Audit Verified*)
- **PDF & DOI:** [Pandit_2025_ESPR_Bangladesh_Rivers_Review.pdf](comparative/Pandit_2025_ESPR_Bangladesh_Rivers_Review.pdf) (`18 pp`) | *Environ. Sci. Pollut. Res.* `32(16):10240–10257` | `10.1007/s11356-024-34225-6` *(source copy in `literature/comparative/Pandit_2025_ESPR_Bangladesh_Rivers_Review.pdf`)*
- **Core Contributions:** PRISMA-guided 20-year (`2001–2020`) systematic synthesis of **55** surface-water articles across **18 Bangladeshi rivers** (`14` districts, `8` divisions) evaluating **10 metals** (`As, Pb, Cd, Cr, Fe, Mn, Cu, Co, Ni, Zn`) across decades (`2001–2010` vs. `2011–2020`), `3` prominent seasons (`Winter, Summer, Monsoon`), divisions, and multivariate source apportionment.
- **Methods:** Scopus/WoS + Google Scholar/ScienceDirect/SpringerLink search (**87 initial records -> 68 deduplicated -> 60 topic-relevant -> 58 full text -> 55 included**, Table 1); `HNO3`-digested AAS/ICP-MS concentrations standardized to `ug/L`; comparison against WHO, USEPA, and older Bangladesh **DoE (ECR 1997)** limits (`As 50, Pb 50, Cd 5, Cr 50, Ni 100 ug/L`); **PCA + MLR** in SPSS v20 (`eigenvalue > 1`) & **PRIMER v6** hierarchical Cluster Analysis (`CA`) + `nMDS` (Tables 7–8, Figs. 4–6).
- **RQ:** How did concentrations, regulatory exceedances, decadal/seasonal trends, and PCA-MLR contamination sources of 10 surface-water metals evolve across Bangladesh's rivers between 2001 and 2020?
- **Research Outcomes:** Pooled ranges & means (`Table 2`): `As 0.29–2,520` (`109.06 ± 440.20`, `SN=33`), `Pb 1–898` (`82.60 ± 171.59`, `SN=62`), `Cd 0.56–690` (`43.92 ± 124.43`, `SN=59`), `Cr 3–3,198` (`289.16 ± 635.97`, `SN=58`), `Fe 40–9,238` (`1,465.99 ± 1,929.60`, `SN=29`), `Mn 7–1,552`, `Cu 2–2,890`, `Co 3–200`, `Ni 3–1,260`, `Zn 2–3,680 ug/L`. Identifies Buriganga as top hotspot, `2011–2020` higher than `2001–2010` (`Table 5`, `4 -> 6` metals exceeding standards), summer peaks (`Table 6`: `As 160.85, Pb 104.33, Cr 379.41 ug/L`), and two PCA factors explaining `98.405%` variance (`PC1 = 83.737%` / MLR contribution `73.561%` industrial/agrochemical/weathering vs. `PC2 = 14.668%` / `26.439%` coal/batteries/paint, `Table 8`).
- **Limitations Verified Page-by-Page:**
  1. Small PRISMA pool (`87` identified -> `55` included, `2001–2020`, missing `2021–2025` post-relocation & recent ICP-MS papers) and `Fig. 1` mislabels screening as *"gray literatures"*.
  2. Pools Flame-AAS and ICP-MS/GF-AAS without detection-limit stratification (`High-Sens` vs. `Flame-AAS`) and pools `0.45 um` filtered dissolved records with unfiltered acid-digested water (`Water_Phase_Class`).
  3. Uses older **DoE ECR 1997** potable thresholds (`Pb 50 ug/L`, `Cd 5 ug/L`, `Ni 100 ug/L`) instead of **Bangladesh ECR 2023** (`Pb 10 ug/L`, `Cd 3 ug/L`, `Ni 20 ug/L`).
  4. Table/prose inconsistencies: Table 8 rotated component column alignment mixes PC1 vs. PC2 text attribution; Table 4 omits Chattogram As/Pb/Cd despite Karnaphuli/Halda rows in Table 3; seasonal averages are un-paired pooled means rather than within-study paired HKSJ contrasts; zero HydroRIVERS spatial coverage or AOA analysis.
- **What We Are Solving:** Directly anchors the distinct novelty of **Paper 2** (`ECR 1997 -> ECR 2023` statutory surge `57.5% -> 85.6%`, `HPI 1/S_i^2` quadratic Cd/Pb damping proof, within-study paired HKSJ seasonal ratios, and HydroRIVERS coverage null model) and **Paper 3** (`1,420`-record screening, 8-domain CEE audit, `Water_Phase_Class`, Flame-AAS vs. High-Sens `1.7x`–`7.9x` bias, and HKSJ sediment meta-regression) rather than repeating saturated concentration summaries.
- **What We Used From It:** Primary recent systematic-review competitor (`Paper 3`, `brutal_repository_audit_and_roadmap.md`) and repaired the previously fabricated `Pandit2025` BibTeX citation (`manuscripts/systematic_evidence_map/references.bib`) directly from this verified PDF.

### C03 — Hasi et al. (2025) · Bangladesh Soil, Water, Plants & River Sediments Synthesis (*Full 19-Page Audit Verified*)
- **PDF & DOI:** [Hasi_2025_Waste_Mgmt_Bull_Bangladesh_HM.pdf](comparative/Hasi_2025_Waste_Mgmt_Bull_Bangladesh_HM.pdf) (`19 pp`) | *Waste Management Bulletin* `3(4):100266` | `10.1016/j.wmb.2025.100266` *(source copy in `literature/comparative/Hasi_2025_Waste_Mgmt_Bull_Bangladesh_HM.pdf`)*
- **Core Contributions:** Multi-compartment literature synthesis (`2010–2024`) assembling national concentration tables across **agricultural/dumpsite soils (Table 1)**, **water (Table 2)**, **edible plants/crops (Table 3)**, and **river sediments (Table 4)** alongside food-chain transfer pathways (`soil-plant-human`) and Bangladesh remediation options (biochar/vermicompost immobilization, *Brassica juncea*/Napier grass phytoremediation, *Bacillus*/*Pseudomonas*/*Proteus* bioremediation, and open-dump landfilling deficits).
- **Methods:** Multi-database keyword synthesis (`WoS, Scopus, CNKI, Google Scholar, PubMed, ScienceDirect, ResearchGate`; `2010–2024`); figure digitization via `WebPlotDigitizer`; Excel summary averaging grouped by 6 divisions (`Dhaka, Chattogram, Khulna, Rajshahi, Sylhet, Rangpur`) against `WHO (2001)`, `FAO`, and Dutch soil guidelines.
- **RQ:** (i) What are heavy metal burdens across Bangladesh's soils, waters, food crops, and river sediments? (ii) Where are geographic industrial hotspots and hyperaccumulating crop species? (iii) Which in-situ and ex-situ remediation strategies are effective in Bangladesh?
- **Research Outcomes:** Tabulates `45` soil (`Table 1`, e.g., Hemayetpur Cr `10,573.02 mg/kg`, Hazaribagh `4,321 mg/kg`, mean soil `Cr 539.94`, `Ni 83.71`, `Pb 67`, `Cd 2.38` mg/kg), `43` water (`Table 2`, e.g., mean `Pb 0.35`, `Cr 0.26`, `Ni 1.16`, `As 0.14`, `Cu 9.61`, `Zn 1.21` mg/L), `94` crop/plant entries (`Table 3`, identifying `Oryza sativa` rice highest overall, `Mn > Zn > Cu > Pb > Ni > Cr > Cd > As`), and river sediment ranking (`Table 4`: `Mn > Zn > Cr > Cu > Ni > Pb > As > Cd`), plus remediation review (e.g., `1–2%` vermicompost/organic amendments reducing Cd mobility).
- **Critical Limitations Verified Page-by-Page (Why Augmentation Failed Forensically):**
  1. **Severe Unit-Magnitude Artifact in `Table 2` (`p. 7–8`):** Lists `Dey et al. (2021)` Madarikhal (Halda River) **`Cu = 294.08 mg/L`** (`294.07` in prose — a `1,000x` `ug/L -> mg/L` transcription artifact inflating Bangladesh's reported river water Cu mean to `9.61 mg/L`!) and cites `Cd` WHO water guideline on p. 7 as **`0.03 mg/L`** (10x above WHO `0.003 mg/L`).
  2. **Conflation of Water Matrices in `Table 2`:** Combines river water, **irrigation water** (`Ahmed et al., 2018`, `Zn 13.70 mg/L`), **groundwater** (`Uddin et al., 2018` Rooppur **`Ni = 31.85 mg/L`**), and **pond water** (`Flowra et al., 2012`, `Pb 4.12 mg/L, Mn 76.57 mg/L`) inside a table titled *"water in the major river over the Bangladesh"*.
  3. **Duplicate Rows & Outliers in Tables 1, 3, and 4:** `Table 4` prints **identical numeric rows** for `Savar (Rahman et al., 2022)` and `Dhaleshwari (Rahman et al., 2019)` (`Pb 8.78, Cr 186, Mn 3.12, Cu 1.76`); `Table 3` lists Dhaka market vegetable `Cd = 143 mg/kg` (`Ahmed et al., 2018`) and prints editorial errors (`Pd` for Pb, `Paotato`, `Cupper`, `Buriganaga`, `Sytalokka`, and *"Cd in the soils of Bangladesh is 2.12"* inside the Vegetables paragraph on p. 10).
  4. **Zero PRISMA Log & Zero Station Coordinates:** Shows a site map (`Fig. 1`) without a PRISMA screening flowchart, provides zero station-level GPS coordinates (only division labels), omits sample sizes/seasons/digestion/LOD metadata, and does not perform statistical heterogeneity or ML validation.
- **What We Are Solving:** Audited every table of `Hasi_2025` against primary PDFs, **completely purged** its corrupted `24`-row water augmentation from `Paper 5` (`cv_benchmark_water_augmented` / `Hasi2025`), **retired** the derivative `Paper 6` (`75.5%` division-median soil imputation & `soil_match_exact` leakage), and restricted our active pipeline strictly to station-resolved primary PDFs (`P01`–`P28`).
- **What We Used From It:** Retained strictly as a comparative benchmark and documented cautionary audit in `docs/audits/brutal_repository_audit_and_roadmap.md`; **zero `Hasi_2025` rows remain in Papers 2, 3, 4, or 5**.

### C04 — Proshad et al. (2025) · Bangladesh River Water Meta-Analysis, PMF & Monte Carlo
- **PDF & DOI:** [Proshad_2025_Water_Bangladesh_River_PMF_MC.pdf](comparative/Proshad_2025_Water_Bangladesh_River_PMF_MC.pdf) (`37 pp`) | *Water* `17(5):630` | `10.3390/w17050630`
- **Core Contributions:** Meta-analysis (`2007–2022`) combining multi-metal indices (`HPI, HEI, MI, NPI`), Positive Matrix Factorization (`PMF`), PCA/CA, and probabilistic Monte Carlo adult/child health risk on Bangladeshi river water.
- **Methods:** Pooled literature compilation (`2007–2022`), PMF & PCA (`85.47%` variance), Spearman/cluster analysis, HPI/HEI/MI/NPI calculations, and Monte Carlo THQ/HI/CR simulation.
- **RQ:** What are the pooled metal(oid) pollution levels, PMF source shares, and Monte Carlo probabilistic health risks across Bangladesh surface river water (`2007–2022`)?
- **Research Outcomes:** Reported mean WHO exceedance factors of `4.64x` (Cr), `2.25x` (Ni), `22.51x` (As), `45.60x` (Cd), and `10.13x` (Pb), plus `MI = 84.06` and `NPI = 10.55`.
- **Limitations:** Acknowledges omitting sediment sinks, food-web/synergistic interactions, Water filtration/LOD confounding, ECR 2023 statutory shift, and `1/S_i^2` arithmetic distortion inside `HPI`; pools study means without river-network spatial clustering adjustment or AOA masking.
- **What We Are Solving:** **Paper 2** directly resolves every blind spot left by `Proshad 2025`: proves `HPI`'s Cd/Pb $1/S_i^2$ weight collapse analytically, evaluates ECR 1997 -> 2023 statutory tightening, separates `Pre_Acid_045um_Dissolved` & `High-Sens`, applies HKSJ paired seasonal contrasts, and maps HydroRIVERS clustering; **Paper 5** refuses water MC risk projection (`Water_MC_Risk_Suppressed = 1`) after proving `0.23%` AOA coverage and `LOSO < 0`.
- **What We Used From It:** Direct state-of-the-art comparator motivating **Paper 2** and **Paper 5** (`brutal_repository_audit_and_roadmap.md`).

### C05 — Das et al. (2025) · Heavy Metals & Microplastics in Urban Corridors
- **PDF & DOI:** [Das_2025_Toxics_Buriganga_Dhaleshwari.pdf](comparative/Das_2025_Toxics_Buriganga_Dhaleshwari.pdf) (`41 pp`) | *Toxics* `13(9):803` | `10.3390/toxics13090803`
- **Core Contributions:** Comprehensive `2005–2024` co-pollutant review examining heavy metals alongside microplastics (`PE, PP, PET`) across Dhaka's Buriganga and post-relocation Savar Dhaleshwari river corridors.
- **Methods:** Critical multi-matrix review (`2005–2024`) synthesizing water, sediment, plant, and fish HM & MP studies across leather (Hazaribagh/Savar CETP failure), textile dye, and e-waste effluents.
- **RQ:** How has leather/textile industrialization shifted combined heavy-metal and microplastic contamination between Buriganga and Dhaleshwari (`2005–2024`)?
- **Research Outcomes:** Documents extreme historical extremes (Buriganga water `Cr` up to `167,160 ug/L`, `Pb 3,830 ug/L`, sediment `Pb 3,312 ug/g`; Dhaleshwari water `Cr` up to `3,350 ug/L`, sediment `Cr 282 ug/g`), highlighting Savar CETP operational failure.
- **Limitations:** Restricted to two Dhaka-belt corridors without national hydrographic weighting, systematic CEE scoring, or quantitative ML validation.
- **What We Are Solving:** Contextualizes why our `min_dist_industrial_km` & `dist_hazaribagh_savar_km` predictors (`Paper 5`) dominate TreeSHAP sediment drivers while reinforcing that Dhaka/Savar extremes cannot be naively extrapolated nationwide (`Paper 3` `76.2%` unmonitored corridors).
- **What We Used From It:** Recent 2025 comparative industrial context (`brutal_repository_audit_and_roadmap.md`).

### C06 — Meyer & Pebesma (2021) · Area of Applicability (`AOA`) for Spatial ML
- **PDF & DOI:** [Meyer_Pebesma_2021_MEE_Area_of_Applicability.pdf](methodology/Meyer_Pebesma_2021_MEE_Area_of_Applicability.pdf) (`16 pp` preprint) | *Methods Ecol. Evol.* `12(9):1620–1633` | `10.1111/2041-210X.13650`
- **Core Contributions:** Defines the **Dissimilarity Index (`DI`)** (predictor-importance-weighted nearest Euclidean distance to training data in normalized feature space) and CV-calibrated **Area of Applicability (`AOA`)** threshold to prevent silent spatial ML extrapolation.
- **Methods:** Standardization + feature-importance weighting + CV-fold minimum-distance thresholding (`DI > threshold` -> outside AOA, mask predictions).
- **RQ:** How can spatial prediction models mathematically delineate regions where cross-validation error remains valid versus unseen feature-space regimes where predictions must be suppressed?
- **Research Outcomes:** Demonstrates via spatial simulations and ecological mapping that standard ML extrapolation outside `AOA` produces severe unquantified error spikes.
- **Limitations:** Assumes training CV folds properly capture target correlation structure and meaningful importance weights (`models with near-zero skill yield uninformative weightings`).
- **What We Are Solving:** Applies `DI`/`AOA` nationwide across **55,668 HydroRIVERS reaches** (`Paper 5`), revealing only `31.15%` joint AOA coverage for bed sediment (`17,343` reaches) and just `0.23%` (`127` reaches) for primary water — justifying total suppression of unvalidated nationwide water risk maps.
- **What We Used From It:** Implemented `compute_aoa_dissimilarity` directly inside `src/features/metrics.py` & `src/studies/sediment_spatial_ml/train_and_benchmark.py` (`Paper 5`).

### C07 — Page et al. (2021) · The PRISMA 2020 Statement
- **PDF & DOI:** [Page_2021_BMJ_PRISMA_2020.pdf](methodology/Page_2021_BMJ_PRISMA_2020.pdf) (`36 pp` preprint) | *BMJ* `372:n71` | `10.1136/bmj.n71`
- **Core Contributions:** Updated 27-item reporting checklist, expanded flow-diagram architecture, and explicit evidence-synthesis provenance standards replacing PRISMA 2009.
- **Methods:** Consensus Delphi review of `60` synthesis guidance documents + survey of `110` methodologists/editors + 21-member meeting.
- **RQ:** What minimum transparent reporting items ensure reproducibility and bias detection in modern systematic reviews and evidence syntheses?
- **Research Outcomes:** Standardized `Identification -> Screening -> Full-Text Eligibility -> Included` exclusion accounting and explicit synthesis bias/limitation disclosures.
- **Limitations:** Reporting standard rather than an environmental risk-of-bias scoring rubric (complemented by CEE/ROSES).
- **What We Are Solving:** Audited and fixed `Paper 3` & `Paper 4` screening records (`prisma_screening_records.csv`, `1,420 -> 838 -> 74 -> 28`) so PRISMA diagram boxes render dynamically from verified CSV counts with zero hardcoded lies.
- **What We Used From It:** Reporting architecture for **Papers 2, 3, and 4**.

### C08 — Haddaway et al. (2018) · ROSES Reporting Standards for Systematic Evidence Syntheses
- **Publication & DOI:** *Environmental Evidence* `7:7` (`8 pp`, published 19 March 2018, CC-BY 4.0 OA) | `10.1186/s13750-018-0121-7` *(All 8 pages inspected directly from user-supplied PDF in session; SpringerLink direct HTTP fetch serves a JS `Client Challenge` gate, so place manual download at `literature/methodology/Haddaway_2018_Env_Evid_ROSES.pdf` if binary archival is desired)*
- **Core Contributions:** Introduces **ROSES** (*RepOrting standards for Systematic Evidence Syntheses* — separate `pro forma` checklists for systematic reviews and systematic maps, flow-diagram template, and 1-page collated conduct metadata summary), resolving **12 documented PRISMA shortfalls** (Table 1) via **9 systematic structural upgrades** (Table 2).
- **Methods:** Critical review (`NRH & BM`) of PRISMA 2009 checklists/protocols against CEE v4.2 guidelines and *Environmental Evidence* editorial rules; iterative 4-author design; external road-testing with 6 environmental evidence synthesis experts via semi-structured questionnaires and 30-min interviews (`Additional file 5`).
- **RQ:** Why does healthcare-oriented PRISMA fail conservation and environmental syntheses, and how can a standardized checklist + collated metadata pro forma improve transparency across quantitative, qualitative, narrative, and systematic map studies?
- **Research Outcomes:** Specifies four essential reforms (handling qualitative/narrative/mixed methods alongside quantitative tools like meta-regression; first-class systematic mapping support; CEE alignment; granular conduct metadata extraction separate from checklists), corrects conflation between internal bias and external validity (Problem 6), enforces critical-appraisal exclusions in flow diagrams (Problem 10), and accelerates editorial/peer-review quality screening via a 1-page conduct overview.
- **Limitations:** Substantially longer than PRISMA ("a matter of several hours" to complete), intentionally omits detailed statistical synthesis rules (deferring future synthesis-specific add-ons), and serves as a reporting standard + primer rather than a standalone substitute for CEE methodology guidelines.
- **What We Are Solving:** Addresses ROSES Problems 2, 3, 5, 6, 10, and 12 directly in `systematic_evidence_map` (`Paper 3`) by coupling repeatable multi-database PRISMA/ROSES screening trails (`prisma_screening_records.csv`), explicit external-validity testing (`21.8%` river network surveillance coverage deficit), and an 8-domain CEE appraisal matrix (`study_extraction_evidence.csv`) flagging single-curator audit scope honestly.
- **What We Used From It:** Cited as `\citep{Haddaway2018ROSES}` in [`manuscripts/systematic_evidence_map/main.tex`](../manuscripts/systematic_evidence_map/main.tex) and used as the environmental synthesis framing alongside PRISMA 2020 and CEE v5.0.

---

## Part III — Closed-Access / Unavailable Comparative & Methodological Works (`5` Works Audited via Crossref Metadata)

> [!NOTE]
> Per strict compliance policy (no paywall/CAPTCHA bypass), closed-access publisher PDFs returned `NOT_OA` or failed official OA delivery checks and were **not** downloaded. Each entry below is documented strictly from verified Crossref metadata, abstracts, and open indexing records.

1. **Bilal et al. (2023)** — *ESPR* `30(40):91710–91728` | `10.1007/s11356-023-28879-x` *(Closed access via Unpaywall)*
   - **Contribution / Methods / RQ / Outcomes:** 20-year PRISMA systematic review & meta-analysis of surface water quality, public health, and ecological risks in Bangladesh.
   - **Limitations / What We Solve / Usage:** Lacks ECR 2023 comparison, HPI $1/S_i^2$ damping proof, 3-tier `Water_Phase_Class` separation, and HydroRIVERS spatial null modeling; motivates **Paper 2 & Paper 3** differentiation (`brutal_repository_audit_and_roadmap.md`).
2. **Kumar et al. (2024)** — *ESPR* `31(28):40958–40975` | `10.1007/s11356-024-33836-3` *(Green SSRN preprint link returned `HTTP 403`; Crossref + PMC metadata verified)*
   - **Contribution / Methods / RQ / Outcomes:** Comprehensive synthesis of `143` articles across urban, industrial, rural, and coastal Bangladeshi landscapes assessing metal(loid) contamination and ecological/health risk.
   - **Limitations / What We Solve / Usage:** Broad multi-landscape overview without GF-AAS/ICP-MS vs. Flame-AAS detection truncation audit, metric HydroRIVERS coverage calculation, or cross-river LORO ML stress-testing; benchmarks **Paper 3 & Paper 5** positioning.
3. **Shammi et al. (2024)** — *Soil and Sediment Contamination* `33(8):1269–1295` | `10.1080/15320383.2023.2301499` *(Closed access via Unpaywall)*
   - **Contribution / Methods / RQ / Outcomes:** Meta-analysis (`1998–2021`) evaluating `Cr, Ni, Cu, Cd, Pb, As` concentrations and ecological risk indices in Bangladesh river sediments, identifying `Cd` and `Pb` as top drivers.
   - **Limitations / What We Solve / Usage:** Does not evaluate river-network machine learning, SHAP feature attribution, cross-basin (`LORO`/`LOSO`) transferability, or AOA coverage; directly motivates **Paper 5**'s sediment ML benchmark + AOA contribution.
4. **Proshad et al. (2024)** — *Science of The Total Environment* `951:175746` | `10.1016/j.scitotenv.2024.175746` *(Closed access; Crossref/PubMed verified)*
   - **Contribution / Methods / RQ / Outcomes:** Single-region spatial machine learning (`Sundarbans` mangrove forest sediments) predicting heavy metal pollution using tree-based ML.
   - **Limitations / What We Solve / Usage:** Confined to a single local survey without multi-study/multi-basin `LORO`/`LOSO` validation across the national Bengal Delta or Meyer–Pebesma `AOA` masking (and published in STOTEN, subsequently delisted from WoS); sharpens **Paper 5**'s multi-basin transferability narrative.
5. **Lehner & Grill (2013)** — *Hydrological Processes* `27(15):2171–2186` | `10.1002/hyp.9740` *(Closed access article; HydroSHEDS v1.0 dataset openly distributed & already in `data/raw/hydrorivers_bangladesh.gpkg`)*
   - **Contribution / Methods / RQ / Outcomes:** Introduced global **HydroSHEDS / HydroRIVERS** vector stream topology with flow accumulation (`UPLAND_SKM`), mean annual discharge (`DIS_AV_CMS`), Strahler stream order (`ORD_STRA`), and network routing (`NEXT_DOWN`, `DIST_DN_KM`, `DIST_UP_KM`).
   - **Limitations / What We Solve / Usage:** 15-arc-second DEM river centerlines can deviate up to `~1–1.9 km` on dynamic 4-km-wide braided Bengal channels (`P08_Padma_S1`, `P20_Rupsa_S1`). **Directly used** in `normalize_database_and_spatial_identities.py`, `Paper 2` Dijkstra/MC null model, `Paper 3` `23.8%` coverage audit, `Paper 4` snapping tables (`460.5 m` mean), and `Paper 5` `55,668`-reach predictor matrix.

---

## Remaining Follow-Up Action Flagged by Deep-PDF Inspection
- In a targeted follow-up edit (not part of the already-pushed commit), `sediment_data.csv` rows `P10_Karnaphuli_S1`–`S15` (`Cd_mg_kg_dw`, currently holding duplicated `Cr` values `33.91–65.47 mg/kg`) should be corrected to the actual `P10.pdf` (p. 8) `Cd` station values (`0.77–1.17 mg/kg`, mean `0.94`), followed by regenerating Paper 3 & Paper 4 summary tables (`Cd Max` in sediment).
