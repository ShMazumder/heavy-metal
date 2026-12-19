# Phase 1 Task Guide — Human Verification Before Release

**Repo:** `ShMazumder/heavy-metal`  
**Status:** Hold all journal submissions and Zenodo upload until every checkbox below is complete.  
**Why this step matters:** Automated tests check code and math, not whether a PDF table was misread, whether a Bangladesh Gazette rule says Total Cr vs. Cr(VI), or whether we legally own the right to share publisher PDFs. Only the four authors can sign off on these three gates (**GitHub Issues #2, #3, and #4**).

> **Important blind rule:** For extraction checks (Issue #2), **do NOT open `data/processed/*.csv` or `source_crosswalk.csv` first.** Read the original PDF table, write down what you see, and compare afterward. Otherwise it is not an independent check.

---

## Quick Overview: Who Does What

| Author | Main Role in Phase 1 | Issue(s) | Exact Deliverable |
|---|---|---|---|
| **Author 1** *(Lead / Adjudicator)* | Legal/rights inventory of all 37 PDFs + GIS layers; collect author metadata & `.zenodo.json` details; break ties on any extraction disagreement | **#4**, tie-break **#2** | `rights_inventory.csv`, completed author table below, adjudication log |
| **Author 2** *(Blind Extractor A — Water Priority)* | Independently re-read **`P02, P04, P08` FIRST** (they drive 42 of 117 Pb exceedances), then **`P06`**, **`P22`**, and spot-check remaining water papers | **#2** | `blind_check_author2.csv` (PDF page, table, raw value, raw unit, `<LOD`/ND, fraction) |
| **Author 3** *(Benchmarks & Regulations Lead)* | Transcribe official **Bangladesh ECR 2023 Gazette (`S.R.O. 53-Law/2023`)** Schedule 2 directly from the PDF + verify WHO 2022, FAO 1985, ECR 1997, MacDonald 2000 source pages | **#3** | `gazette_schedule2_check.csv` (page, row, Bengali/English label, Cr species, use class, mg/L) |
| **Author 4** *(Blind Extractor B — Sediment Priority)* | Independently re-read **`P13/P14`** (is P14 a duplicate?), **`P17`** (supplement Tables S1 & S3), **`P19`**, **`P27`** (unit & coordinate ambiguity), then spot-check remaining sediment papers | **#2** | `blind_check_author4.csv` + short decision note on **P14** and **P27** |

---

## Step-by-Step Tasks

### 1. Blind Second Extraction — Issue #2 (Authors 2 & 4; Author 1 adjudicates)

Create a simple spreadsheet with these 10 columns for every value you check:  
`Study_ID | PDF_Page | Table_No | Station_Label | Season_Year | Metal | Raw_Value | Raw_Unit | Fraction_or_Digestion | LOD_or_Censoring`

- **Batch 1 — Do FIRST (Author 2):**
  - **`P02`** (*Bhuiyan et al., 2015*): Check Tables 2 & 3 — especially the 8 water and 2 sediment below-limit (`<`) values. Confirm limits are recorded, not zeros.
  - **`P04`** (*Hossain et al., 2021*): Check water & sediment tables (`Ni` median is near `1 mg/L` — confirm unit is really `mg/L`, not `ug/L`!).
  - **`P08`** (*Hasan et al., 2024*): Check Table 2 (p. 684) for all 5 rivers × 3 seasons (`Cd, Cr, Cu, Fe, Mn, Pb, Zn, Ni`). Confirm `S1` values and units.
- **Batch 2 — High-Priority Corrections (Author 2):**
  - **`P06`** (*Baki et al., 2019*): Check Table 2 — confirm March Zn is `<8 ug/L` (and NOT the adjacent potassium numbers `16.51 / 16.55`).
  - **`P22`** (*Islam, 2021*): Check Table 4 surface-water portion (`St-1` to `St-10`, Winter & Rainy) for decimal-shift fixes (`As, Cd, Zn`).
- **Batch 3 — High-Priority Sediment & Overlap (Author 4):**
  - **`P13` & `P14`** (*Islam et al., 2015 / 2017 Paira*): Compare sampling dates, stations (`P1–P8`), and seasonal means vs. pooled means. Write a 3–5 line verdict: **keep P14 excluded** or **restore P14**?
  - **`P17`** (*Acharjee et al., 2022 Surma*): Check `literature/supplements/P17_S1.pdf` Tables `S1` (coordinates) & `S3` (concentrations). Confirm `Cu, Zn, Fe, Mn` are **DTPA** and `Pb, Cd, Ni` are **acid digest**. Do **not** use Table 6 (those are risk factors).
  - **`P19`** (*Proshad et al., 2019 Rupsa*): Check all 21 stations (`R1–R21`) across both seasons (45 cells changed during audit).
  - **`P27`** (*Mortuza, 2024 Padma*): Check Table 1 units (is sediment really `mg/kg`?), endpoints, and coordinate order.
- **Adjudication (Author 1 + Extractor):**
  - Compare your blind sheets against `data/processed/water_data.csv` and `sediment_data.csv`.
  - Log **every** mismatch (do not overwrite silently) with PDF page, reason, final value, and date.

---

### 2. Official Benchmark Verification — Issue #3 (Author 3)

Download and inspect the official Gazette PDF for **Bangladesh Environment Conservation Rules, 2023 (`S.R.O. 53-Law/2023`, 5 March 2023)**:
- **BG Press listing:** https://www.dpp.gov.bd/bgpress/index.php/document/get_extraordinary/47999
- **Schedule 2 PDF copy (linked in Issue #3):** https://file-chittagong.portal.gov.bd/uploads/c2caafaa-e471-422d-9344-8bbc195d1a74/641/180/9a8/6411809a82e0b221760915.pdf

Record:
1. **Schedule 2 — Inland Surface Water:** Every metal row (`Pb`, `Cr`, `Hg`, and check if `As/Cd/Ni/Cu/Zn` exist), exact **use classes** (`a`, `b`, `c`, `d`, `e`, `f`), exact **units**, and **CRITICAL:** does it say **Total Chromium** or **Hexavalent Chromium (`Cr6+`)**?
2. **Schedule 2 — Drinking / Potable Water:** Exact limits for `As, Cd, Cr, Cu, Ni, Pb, Zn` and page number.
3. **Other references:** Confirm exact threshold + page for `WHO (2022)` (noting Pb `0.010` is provisional & Zn `3.0` is aesthetic), `FAO (1985)` irrigation, `ECR (1997)` historical, and `MacDonald et al. (2000)` `TEC/PEC`.
4. **Rule:** Never label raw river water exceeding a *drinking-water* standard as a statutory river *violation*, and note that most dataset samples were collected **before** ECR 2023 took effect (2010–2022).

---

### 3. Rights, PDFs & Author Metadata — Issue #4 (Author 1 + all authors)

1. **All 37 tracked PDFs (`96.7 MB` under `literature/`):** List each PDF (`primary`: 28, `comparative`: 5, `methodology`: 3, `supplements`: 1), publisher, DOI, and whether its license allows **public redistribution** (`CC BY` OA vs. copyrighted). Any non-redistributable PDF must be removed from public release/Zenodo and replaced with a DOI link.
2. **GIS layers:** Check redistribution/attribution terms for `HydroSHEDS HydroRIVERS v1.0` (`data/raw/hydrorivers_bangladesh.gpkg`) and `bangladesh_boundary.geojson`.
3. **License split:** Author 1 confirms updating `LICENSE` so `MIT` covers original code, `CC BY 4.0` covers **original curated outputs only**, and third-party files are excluded or separately noticed.
4. **Paper 4 template:** Confirm `Data in Brief` scope ("What data are suitable") and Research4Life Group A waiver eligibility (all 4 authors Bangladeshi affiliations) before pasting our content into Elsevier's official Word template.
5. **All 4 authors sign off the table below** (needed for `.zenodo.json`, all 3 manuscripts, and cover letters).

---

## 4. Author Sign-Off Table (Fill Before Final Submission)

| Slot | Full Name | Bangladeshi Affiliation (Dept, Univ, City, Postcode) | Institutional Email | ORCID iD | CRediT Roles | COI / Funding | Blind Check / Task Done |
|---|---|---|---|---|---|---|---|
| **Author 1** | | | | | | | `[ ]` Rights + Metadata + Adjudication |
| **Author 2** | | | | | | | `[ ]` `P02, P04, P08, P06, P22` |
| **Author 3** | | | | | | | `[ ]` ECR 2023 Gazette + Benchmarks |
| **Author 4** | | | | | | | `[ ]` `P13/P14, P17, P19, P27` |

- **Author order confirmed** (Flagship / Paper 4 / Paper 5): `[ ]`
- **All 4 authors reviewed AI-assisted edits and approved the final disclosure text:** `[ ]`
- **No non-redistributable PDFs remain in public release / Zenodo zip:** `[ ]`
- **Target completion rule:** Send your CSV / note back to Author 1 via PR or issue comment on GitHub (`#2`, `#3`, `#4`). Do **not** edit numbers directly in LaTeX — Author 1 will update the data/overrides once, rerun the pipeline, and regenerate every PDF automatically.
