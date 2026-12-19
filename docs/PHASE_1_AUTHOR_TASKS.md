# Phase 1 Author Task Guide (Simple Step-by-Step Version)

**Repository:** `ShMazumder/heavy-metal`  
**Branch with latest fixes:** `fix/phases-2-4-remediation` (base audit: `3664121`)  
**Current status:** **HOLD.** Do **not** submit any paper to a journal or upload the dataset to Zenodo until all tasks in this guide are finished and signed off by all four authors.

---

## Why Are We Doing This?

Our Python scripts and automated tests already check the math, file formats, row counts, and charts. **They pass.**  
However, software **cannot** verify three things that only real human eyes and judgment can confirm:

1. **Were the numbers copied correctly from the original PDFs?** Right now, one person did the extraction. Even a careful person can misread a decimal point, pick the wrong column, or miss a `<` symbol. A second person must check the original PDFs without copying the first person's sheet (**GitHub Issue #2**).
2. **Are our Bangladesh legal/water limits right?** We compare river water against Bangladesh **ECR 2023** rules, WHO guidelines, FAO irrigation criteria, ECR 1997 (old law), and MacDonald (2000) sediment guidelines. Someone must open the official Bangladesh Gazette PDF and check every number, water-use class, and chemical form — especially whether chromium means **Total Cr** or **Cr(VI)** (**GitHub Issue #3**).
3. **Are we legally allowed to share everything, and who are the authors?** We currently have **37 PDFs (`96.7 MB`)** and map files inside a public GitHub repo. Many journal PDFs cannot be re-uploaded publicly even when we are allowed to cite numbers from them. We also need real names, universities, emails, ORCIDs, and sign-offs before publishing (**GitHub Issue #4**).

---

## Quick Rule Before You Start

- **Do NOT edit any `.tex` file, CSV in `data/processed/`, or Python script.**
- Put your answers in **your own new CSV or short note** and send it back to Author 1 (via a GitHub Issue comment or Pull Request).
- After everyone finishes, Author 1 will update the master data once, re-run the pipeline, and regenerate every table, chart, and PDF automatically. That way, nothing goes out of sync.

---

## Who Does What (At a Glance)

| Author | What You Own | GitHub Issue | Files You Send Back |
|---|---|---|---|
| **Author 1** *(Lead & Adjudicator)* | Check copyright/license for all 37 PDFs + map files; collect real author details & `.zenodo.json` info; update `LICENSE` wording; decide any disagreement between old sheet and blind check | **#4** (and tie-break **#2**) | `rights_inventory.csv`, updated `LICENSE` decision, completed Sign-Off Table, `adjudication_log.csv` |
| **Author 2** *(Blind Checker — Water)* | Re-read **water** tables straight from the PDFs **without opening our CSVs first**. Start with **`P02, P04, P08`**, then **`P06, P22`**, then spot-check the other water papers | **#2** | `blind_check_author2.csv` (+ short note on anything unclear in the PDFs) |
| **Author 3** *(Standards & Gazette Checker)* | Read the official **Bangladesh ECR 2023 Gazette PDF** (`S.R.O. 53-Law/2023`) and verify every limit, use class, and Cr species. Also check WHO 2022, FAO 1985, ECR 1997, and MacDonald 2000 | **#3** | `gazette_schedule2_check.csv` + `other_benchmarks_check.csv` |
| **Author 4** *(Blind Checker — Sediment & Overlaps)* | Re-read **sediment** tables straight from the PDFs **without opening our CSVs first**. Check **`P13` vs. `P14`** (same data?), **`P17`** (supplement), **`P19`**, **`P27`** (unclear unit/locations), then spot-check the other sediment papers | **#2** | `blind_check_author4.csv` + short verdict note on **`P14`** and **`P27`** |

*(Rough time estimate: ~1–2 evenings per person for the priority checks.)*

---

## Part 1: Blind Re-Extraction — Issue #2 (Authors 2 & 4)

### What "blind" means
Do **not** open `data/processed/water_data.csv`, `data/processed/sediment_data.csv`, `data/processed/master_harmonized.csv`, or `docs/audits/source_crosswalk.csv` while reading the PDFs.  
Why? Because if you look at our answer first, your brain naturally agrees with it and misses real typos. Read the PDF first, type what **you** see, and compare afterward.

### How to set up your spreadsheet
Make a CSV or Excel sheet named `blind_check_author2.csv` (or `author4`) with these **12 exact columns**:

`Study_ID | PDF_Page | Table_No | Matrix | River | Station_Label | Season_or_Year | Metal | Raw_Value | Raw_Unit | Fraction_or_Digestion | LOD_or_Note`

Here is what each column means (using a **fake example** so nothing spoils your blind check):

| Column | What to type | Fake example |
|---|---|---|
| `Study_ID` | Paper code (`P02`, `P04`, etc.) | `P99` |
| `PDF_Page` | Page number shown in your **PDF viewer** (1, 2, 3...), not just the journal page | `6` |
| `Table_No` | Exact table name | `Table 2` |
| `Matrix` | `Water` or `Sediment` | `Water` |
| `River` | River name | `Example River` |
| `Station_Label` | Exact site code in the table (`S1`, `BW14`, `R3`, `P2`, etc.) | `BW14` |
| `Season_or_Year` | Season label and year if printed | `Winter 2018` |
| `Metal` | `Pb`, `Cr`, `Cd`, `As`, `Ni`, `Cu`, `Zn`, `Fe`, `Mn`, or `Co` | `Zn` |
| `Raw_Value` | **Copy exactly** what is printed (`<8`, `BDL`, `ND`, `0.00`, `14.5`, etc.) — do **not** convert units yet! | `<8` |
| `Raw_Unit` | Exact unit printed (`mg/L`, `ug/L`, `ppb`, `mg/kg`, `ppm`, `μg/g`) | `ug/L` |
| `Fraction_or_Digestion` | From Methods: e.g., `0.45 um filtered before acid`, `unfiltered acid digest`, `DTPA`, `total acid digest`, or `not stated` | `0.45 um filtered before acid` |
| `LOD_or_Note` | Detection limit if printed, or any weird thing (missing unit, typo, mean ± SD, adjacent column easy to misread) | `Adjacent column is K; do not confuse` |

> **Important tip on zeros & non-detects:** Never turn `BDL`, `ND`, or `<0.02` into `0`. Copy the exact text (`BDL`, `ND`, `<0.02`). If the table prints `0.00` or `0.000`, copy that and mention in `LOD_or_Note` whether the paper says it means "below detection" or "rounded".

---

### Author 2's Exact Paper List (Water Priority)

#### First batch — Do these 3 FIRST (highest impact!)
Why? `P02`, `P04`, and `P08` report much higher concentrations than several other papers and account for **42 of the 117** lead exceedances in our synthesis. Checking them first protects our biggest headline finding.

1. **`P02`** — [P02_Bhuiyan_et_al_2015_Buriganga.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P02_Bhuiyan_et_al_2015_Buriganga.pdf)
   - Check **Table 2 (water)** and **Table 3 (sediment)** carefully.
   - Look closely at every `<` (less-than) value in stations `BW12–BW15` and `RS14–RS15`. Confirm the exact metal, exact `<` limit, and exact unit.
   - Check Methods for **filtration timing** (filtered before or after adding acid?) and **instrument** (Flame-AAS, GF-AAS, or ICP-MS?).
2. **`P04`** — [P04_Hossain_et_al_2021_Buriganga.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P04_Hossain_et_al_2021_Buriganga.pdf)
   - Check **both rivers (Buriganga `BS1–BS5` and Turag `TS1–TS5`)** in both seasons, for water and sediment.
   - **Double-check units!** Are water values really `mg/L` or `ug/L`? (In particular, check `Ni` and `Pb` units in the table header **and** in the text/abstract to make sure the table header doesn't have a typo.)
   - Check whether any `BDL`/`ND` cells exist and whether a numeric LOD table is printed.
3. **`P08`** — [P08_Hasan_et_al_2024_Buriganga.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P08_Hasan_et_al_2024_Buriganga.pdf)
   - Check **Table 2** (5 rivers: Buriganga, Shitalakhya, Karnaphuli, Meghna, Padma × 3 seasons: Winter, Summer, Rainy).
   - Every cell in Table 2 has mean ± SD across multiple lines — be extra careful not to shift a column left or right (`Cd, Cr, Cu, Fe, Mn, Pb, Zn, Ni`).
   - Confirm units (`mg/L` vs `ug/L`), `BDL` cells, and whether the paper gives coordinates or only river names.

#### Second batch — Important past-error water papers
4. **`P06`** — [P06_Baki_et_al_2019_Buriganga.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P06_Baki_et_al_2019_Buriganga.pdf)
   - Check **Table 2** (Buriganga & Turag, all seasons).
   - Look closely at the **Zn column** vs. the **potassium (K) column** next to it — especially in March/Summer! Copy every `<` and `ND` value and confirm the unit (`ug/L` vs. `mg/L`).
5. **`P22`** — [P22_Islam_2021_Korotoa.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P22_Islam_2021_Korotoa.pdf)
   - Check **Table 4 — surface-water part only** (`St-1` through `St-10`, both Winter and Rainy; ignore sediment/other matrices in the same table).
   - Pay close attention to decimal places (`0.001` vs. `0.1`, especially `As, Cd, Zn`) and units (`ug/L` vs. `mg/L`).

#### Quick spot-check (if time permits — pick 5–10 rows each)
- `P09` ([P09_Ali_et_al_2016_Karnaphuli.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P09_Ali_et_al_2016_Karnaphuli.pdf)), `P11` ([P11_Khatun_et_al_2021_Karnaphuli.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P11_Khatun_et_al_2021_Karnaphuli.pdf)), `P18` ([P18_Ali_et_al_2021_Kirtankhola.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P18_Ali_et_al_2021_Kirtankhola.pdf)), `P20` ([P20_Proshad_et_al_2021_Rupsa.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P20_Proshad_et_al_2021_Rupsa.pdf)), `P28` ([P28_Islam_et_al_2015_Korotoa.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P28_Islam_et_al_2015_Korotoa.pdf)).
- On `P11`: check whether any **numeric LOD** is printed for the `BDL` cells (we currently have `NaN` LODs for `P11`!).
- On `P09` and `P18`: confirm the exact sampling year(s) and season names printed in the paper.

---

### Author 4's Exact Paper List (Sediment, Supplement & Duplicate Checks)

1. **`P13` vs. `P14` (Overlap Decision!)**
   - [P13_Islam_et_al_2015_Paira.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P13_Islam_et_al_2015_Paira.pdf)
   - [P14_Islam_et_al_2017_Paira.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P14_Islam_et_al_2017_Paira.pdf)
   - Extract `P13` (`P1–P8`, both seasons) and `P14` (`P1–P8`). Also check both papers' **sampling dates/months, author lists, site maps, and coordinates**.
   - **Write a short 4–5 line verdict:** Are `P14`'s numbers really just pooled/rounded averages from the exact same `P13` 2012 survey? Answer: **Keep P14 excluded** OR **Restore P14 (different campaign)**, and state your evidence (page + date + numbers).
2. **`P17` (Supplement Verification)**
   - Main paper: [P17_Acharjee_et_al_2022_Surma.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P17_Acharjee_et_al_2022_Surma.pdf)
   - Supplement: [P17_S1.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/supplements/P17_S1.pdf)
   - Confirm in main paper **Methods** which metals used **DTPA extraction** vs. **total acid digestion**.
   - Confirm **Table 6** in the main paper is ecological risk factors (not concentrations).
   - Check all 15 stations (`S1–S15`) in supplement **Table S1** (coordinates — check N/E degrees/minutes/seconds) and **Table S3** (metal values and units).
3. **`P19`** — [P19_Proshad_et_al_2019_Rupsa.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P19_Proshad_et_al_2019_Rupsa.pdf)
   - Check all 21 stations (`R1–R21`) across both seasons (45 cells changed during our earlier audit — check **season column order** carefully so Summer and Winter aren't swapped!).
4. **`P27`** — [P27_Mortuza_2024_Padma.pdf](file:///Users/rohansmac/Documents/projects/heavy-metal/literature/primary/P27_Mortuza_2024_Padma.pdf)
   - Check **Table 1** headings carefully: does it clearly label **sediment units** (`mg/kg` vs `ug/kg` or `mg/L`), and do the **site names in Table 1** match the **GPS coordinates in Methods/text**?
   - Write a short 3–4 line verdict: **Keep coordinates withheld?** **Keep sediment interpreted as `mg/kg`?**
5. **Quick spot-check (if time permits — 5 rows each):**
   - `P01`, `P03`, `P05`, `P10` (check `Cd` column specifically — earlier spreadsheet copied `Cr` into `Cd`!), `P12`, `P24`, and confirm `P21` repeats `P20` and `P25` repeats `P28`.

---

### How Disagreements Get Resolved (Author 1 + Author 2 or 4)
1. Author 1 runs a simple diff comparing your blind CSV against `data/processed/water_data.csv` and `sediment_data.csv`.
2. **Every mismatch** is written into `adjudication_log.csv` with:  
   `Study_ID | Obs_ID_or_Station | Metal | First_Value | Blind_Value | Final_Value | PDF_Page_Evidence | Reason | Adjudicator | Date`
3. If Author 1 and the blind checker disagree on a number, the **other blind checker** looks at that PDF page as a tie-breaker.
4. No number is ever overwritten silently.

---

## Part 2: Official Bangladesh ECR 2023 & Benchmark Check — Issue #3 (Author 3)

### Why this matters
In Bangladesh, **drinking-water standards** and **inland surface-water (river) standards** are different tables. Saying "raw river water *violated* the drinking-water law" is scientifically and legally wrong — it is only a **screening comparison**. Also, most samples in our papers were collected between **2010 and 2022**, *before* ECR 2023 took effect (5 March 2023).

### Step-by-step instructions
1. Open the official **Environment Conservation Rules, 2023 (`S.R.O. 53-Law/2023`, 5 March 2023)**:
   - BG Press listing: https://www.dpp.gov.bd/bgpress/index.php/document/get_extraordinary/47999
   - Schedule 2 PDF copy (linked in GitHub Issue #3): https://file-chittagong.portal.gov.bd/uploads/c2caafaa-e471-422d-9344-8bbc195d1a74/641/180/9a8/6411809a82e0b221760915.pdf
2. Fill `gazette_schedule2_check.csv` with these columns:  
   `Section | Use_Class | PDF_Page | Metal_Label_Exact | Chemical_Species | Limit_Value | Unit | Notes`
   - **Check Inland Surface Water (Schedule 2, Ka-1):**
     - Record **all** heavy metals listed (`Pb`, `Cr`, `Hg`, and check whether `As, Cd, Ni, Cu, Zn` appear anywhere).
     - Record **all** use classes (`a`, `b`, `c`, `d`, `e`, `f` — not just Class `a`!).
     - **CRITICAL CHECK:** Read the exact Bengali and English label for Chromium (`Cr`). Does it say **Total Chromium** or **Hexavalent Chromium (`Cr6+`)**? (Do not guess from blogs or AI summaries — take a screenshot or quote the exact text!)
   - **Check Potable / Drinking Water (Schedule 2, Kha):**
     - Record exact limits and page numbers for `As, Cd, Cr, Cu, Ni, Pb, Zn`.
3. Fill `other_benchmarks_check.csv` with:  
   `Source | Year_Edition | Page_or_Table | Metal | Limit_Value | Unit | Intended_Use_or_Note`
   - **WHO Drinking-water Guidelines (4th ed. + 2022 addendum):** Confirm `As, Cd, Cr, Cu, Ni, Pb, Zn` (note that `Pb 0.010` is *provisional* and `Zn 3.0` is an *acceptability/aesthetic* value, not a health limit).
   - **FAO Irrigation Water (Paper 29, 1985):** Confirm `As, Cd, Cr, Cu, Ni, Pb, Zn`.
   - **ECR 1997 (Schedule 3, historical — repealed):** Confirm `As, Cd, Cr, Cu, Ni, Pb, Zn`.
   - **MacDonald et al. (2000) Sediment SQGs:** Confirm `TEC` and `PEC` for `As, Cd, Cr, Cu, Ni, Pb, Zn` (in `mg/kg dw`).
   - **Wedepohl (1995) UCC baselines & Hakanson (1980) `Tr`:** Confirm values if still cited in tables.

---

## Part 3: Rights, 37 PDFs, GIS Licenses & Author Details — Issue #4 (Author 1 + All)

### Step-by-step instructions (Author 1)
1. **Check all 37 PDFs tracked under `literature/` (`96.7 MB` total):**
   - `literature/primary/` — **28 PDFs** (`55.5 MB`)
   - `literature/comparative/` — **5 PDFs** (`38.2 MB`)
   - `literature/methodology/` — **3 PDFs** (`2.6 MB`)
   - `literature/supplements/` — **1 PDF** (`0.5 MB`: `P17_S1.pdf`)
   - Make `rights_inventory.csv` with:  
     `File_Path | Publisher | DOI | Open_Access_License | Can_Redistribute_PDF_Publicly? | Action (Keep_or_Remove_Link_Only) | Notes`
   - **Simple rule:** Reading a PDF to extract facts/numbers is fine. Re-uploading a publisher's copyrighted PDF to GitHub or Zenodo is **only** allowed if the PDF carries an open redistribution license (such as `CC BY`) or we have written permission. When unsure, **mark `Remove_Link_Only`** (keep only the citation & DOI link in public releases).
2. **Check the 2 GIS files:**
   - `data/raw/hydrorivers_bangladesh.gpkg` (HydroSHEDS HydroRIVERS v1.0): record exact license terms and required attribution text from the HydroSHEDS website.
   - `data/raw/bangladesh_boundary.geojson`: record where the polygon came from and its license/attribution terms.
3. **Update license plan (`LICENSE`):**
   - Write a short note confirming: **MIT** applies to our original Python/LaTeX code, **CC BY 4.0** applies **only** to our original curated tables/docs (where legally allowed), and **third-party PDFs/maps** are excluded or separately credited.
4. **Confirm *Data in Brief* fit (Paper 4):**
   - Check Elsevier's *Data in Brief* "What data are suitable" page to confirm literature-curated datasets are accepted, and verify Research4Life Group A eligibility (all 4 authors have strictly Bangladeshi affiliations — no foreign dual affiliations).
5. **Collect real details for all 4 authors** in the table below (needed for `.zenodo.json`, all 3 manuscripts, and all 3 cover letters).

---

## Sign-Off Checklist (Fill Before Final Release)

### A. Real Author Metadata (For `.zenodo.json` & All 3 Papers)

| Slot | Full Name | Bangladeshi Affiliation (Dept, University, City, Postcode) | Institutional Email | ORCID iD (optional) | CRediT Roles | Conflicts of Interest / Funding | Phase 1 Task Done? |
|---|---|---|---|---|---|---|---|
| **Author 1** | | | | | | | `[ ]` |
| **Author 2** | | | | | | | `[ ]` |
| **Author 3** | | | | | | | `[ ]` |
| **Author 4** | | | | | | | `[ ]` |

### B. Author Order (Write Names in Final Order)
- **Paper 1 — Flagship (*Environmental Research*):** `1. _____, 2. _____, 3. _____, 4. _____` (Corresponding: `_____`)
- **Paper 2 — Data Descriptor (*Data in Brief*):** `1. _____, 2. _____, 3. _____, 4. _____` (Corresponding: `_____`)
- **Paper 3 — Spatial ML (*J. Hazardous Materials*):** `1. _____, 2. _____, 3. _____, 4. _____` (Corresponding: `_____`)

### C. Final "Ready to Rebuild" Gates
- `[ ]` Author 2 sent `blind_check_author2.csv` (`P02, P04, P08` first, then `P06, P22`).
- `[ ]` Author 4 sent `blind_check_author4.csv` + written verdicts on **`P14`** and **`P27`**.
- `[ ]` Author 1 completed `adjudication_log.csv` — zero unresolved major mismatches.
- `[ ]` Author 3 sent `gazette_schedule2_check.csv` (with **Cr species** verified from official PDF) + `other_benchmarks_check.csv`.
- `[ ]` Author 1 sent `rights_inventory.csv` covering all **37 PDFs** and both GIS files, and cleared which files may stay in public GitHub / Zenodo.
- `[ ]` **Paper 4 Word template:** Content pasted into Elsevier's official *Data in Brief* Word template (`Specifications Table`, `Value of the Data`, `Data Description`, `Experimental Design`, `Limitations`).
- `[ ]` All 4 authors checked and approved the **Generative AI disclosure**, **Data Availability**, **COI/Funding**, and **Companion Manuscript Disclosure** statements.
- `[ ]` Zenodo deposit tested on `sandbox.zenodo.org`, real DOI reserved, and inserted into manuscripts before final submission.

---

## What Happens After You Send These Files Back?
Once the checklist above is done, Author 1 (or this assistant with your files) will:
1. Update raw overrides and benchmark registry once.
2. Re-run the full pipeline (`make all`), verify `release_checks.py`, all unit tests, PDFs, Word file, and ZIP checksums.
3. Update `LICENSE`, `THIRD_PARTY_NOTICES.md`, `.zenodo.json`, author blocks, and cover letters.
4. Close GitHub Issues **`#2`, `#3`, `#4`** (plus `#1`, `#5`, `#6` after merging `fix/phases-2-4-remediation`), tag the release, and prepare final submission uploads.
