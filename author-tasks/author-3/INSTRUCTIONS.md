# Author 3 Task Instructions: Official Bangladesh Law and Water/Sediment Standard Verification

## Purpose of Your Work
Our evidence synthesis compares published river-water and bed-sediment measurements against several national and international reference values (GitHub Issue 3). Before we publish those tables, we must verify every single number, unit, water-use class, and chemical form directly from the **official original documents** — not from blogs, review articles, or artificial intelligence summaries.

Three specific questions matter most:
1. In the official **Bangladesh Environment Conservation Rules, 2023 (Schedule 2, Inland Surface Water)**, does the Chromium (`Cr`) limit apply to **Total Chromium** or only to **Hexavalent Chromium (`Cr6+`)**? If the law regulates only hexavalent chromium, we cannot legally compare generic total-chromium measurements against that limit.
2. What are **all** the water-use classes (`a`, `b`, `c`, `d`, `e`, `f`) and **all** heavy metals (including Mercury) in Schedule 2 Inland Surface Water? Right now our Python code only checks Class `a` for Lead and Chromium.
3. Which tables are **drinking-water** standards compared to **river surface-water** standards? Raw river water exceeding a drinking-water standard is only a screening comparison, never proof that the river violated statutory law. Also, most samples in our database were collected from 2010 to 2022, before the 2023 rules came into force on 5 March 2023.

## What Is Inside Your Folder
1. `files/benchmarks.py` — a copy of the exact Python file holding every threshold currently used in our project.
2. `files/who_ecr_exceedance_summary.csv` — the current water screening results generated from `benchmarks.py`.
3. `files/sediment_enrichment_summary.csv` — the current sediment screening results generated from `benchmarks.py`.
4. `files/main.pdf` and `files/supplement.pdf` — current review copies of the evidence synthesis paper so you can flag any sentence that misstates legal compliance or compares raw river water to drinking-water standards incorrectly.
5. `templates/reference_links.md` — official links to the Bangladesh Government Press Gazette, the Schedule 2 document copy, and the World Health Organization Lead Fact Sheet, plus exact bibliographic citations for every other reference.
6. `templates/gazette_schedule2_check.csv` — pre-structured spreadsheet for verifying Bangladesh Environment Conservation Rules, 2023 directly from the official Gazette.
7. `templates/other_benchmarks_check.csv` — pre-structured spreadsheet for verifying all remaining international and historical benchmarks.

## Ground Rules
- Do **not** edit `files/benchmarks.py` or any manuscript file directly. Record everything inside the two spreadsheets in `templates/`.
- Do **not** trust secondary blog posts or copied tables without checking the official original document.
- If a web link does not open or asks for verification, search the official website directly (for example `dpp.gov.bd` or `doe.gov.bd` for Bangladesh rules, `who.int` for World Health Organization, `fao.org` for Food and Agriculture Organization). If a document is unavailable, write `Could not access official original` in the notes column rather than guessing.
- Keep **screenshots** of the key official Gazette pages (especially the Chromium row and table headers) and attach them alongside your spreadsheet if you can.

## Step-by-Step Tasks

### Task 1: Verify Bangladesh Environment Conservation Rules, 2023 (`templates/gazette_schedule2_check.csv`)
Open the official links listed in `templates/reference_links.md` for **Statutory Regulatory Order 53-Law/2023 (5 March 2023)**:
- Official Bangladesh Government Press listing: `https://www.dpp.gov.bd/bgpress/index.php/document/get_extraordinary/47999`
- Schedule 2 Portable Document Format copy: `https://file-chittagong.portal.gov.bd/uploads/c2caafaa-e471-422d-9344-8bbc195d1a74/641/180/9a8/6411809a82e0b221760915.pdf`

Fill in `templates/gazette_schedule2_check.csv` (delete the fake `Example_Section` row before submitting):

1. **Inland Surface Water section (Schedule 2, Part Ka-1):**
   - Check every class (`a`, `b`, `c`, `d`, `e`, `f`) for **Lead (`Pb`)** and **Chromium (`Cr`)**. Write the exact printed limit value, unit, and official Gazette page number.
   - Copy **both** the exact English label (if present) and the exact Bengali label for Chromium.
   - **Critical check:** Clearly write in `Chemical_Species_Stated` whether the row specifies **Total Chromium**, **Hexavalent Chromium (`Cr6+`)**, or leaves the species unspecified. Check footnotes at the bottom of the table too.
   - Check whether **Mercury (`Hg`)** is listed and add one row per class if present.
   - Confirm whether **Arsenic (`As`)**, **Cadmium (`Cd`)**, **Nickel (`Ni`)**, **Copper (`Cu`)**, or **Zinc (`Zn`)** appear anywhere in the Inland Surface Water table. (If they do not appear, write `Not listed in Schedule 2 Ka-1` in `Limit_Value` and cite the table page range you inspected.)
   - Also record whether the water-use classes match the descriptions currently pre-filled in column 3; correct any wording that differs from the Gazette.

2. **Potable / Drinking Water section (Schedule 2, Part Kha):**
   - Record the exact printed limit, unit, chemical species (if stated), and Gazette page number for **all seven metals**: `Arsenic`, `Cadmium`, `Chromium`, `Copper`, `Nickel`, `Lead`, and `Zinc`.
   - Record the exact effective date printed in the Gazette (`2023-03-05` or whichever date applies to Schedule 2).

### Task 2: Verify Every Other Reference Value (`templates/other_benchmarks_check.csv`)
Compare every value currently written in `files/benchmarks.py` against the original published source document. Delete the fake `Example_Source` row before submitting.

1. **World Health Organization Guidelines for Drinking-water Quality (4th edition incorporating first and second addenda, 2022):**
   - Verify all seven metals (`Arsenic`, `Cadmium`, `Chromium`, `Copper`, `Nickel`, `Lead`, `Zinc`).
   - Confirm the Lead guideline (`0.010` milligrams per liter) is labeled **provisional** (check the 2022 Lead Chemical Fact Sheet link in `reference_links.md`).
   - Confirm the Zinc value (`3.0` milligrams per liter) is an **acceptability / aesthetic threshold**, not a health-based guideline value.
   - Confirm whether Chromium specifies Total Chromium or something else.
2. **Food and Agriculture Organization Irrigation and Drainage Paper 29 (1985):**
   - Verify the recommended maximum concentrations for irrigation water for all seven metals.
3. **Bangladesh Environment Conservation Rules, 1997 (Schedule 3 — Historical, Repealed):**
   - Verify all seven drinking-water limits from the historical 1997 rules so our historical comparison is accurate and clearly labeled as repealed law.
4. **MacDonald, Ingersoll, and Berger (2000) Freshwater Sediment Quality Guidelines:**
   - Verify both the **Threshold Effect Concentration** and the **Probable Effect Concentration** for all seven metals (`Arsenic`, `Cadmium`, `Chromium`, `Copper`, `Nickel`, `Lead`, `Zinc`) in milligrams per kilogram dry weight.
5. **Wedepohl (1995) Upper Continental Crust baselines and Hakanson (1980) toxic biological response factors:**
   - Confirm every value listed at the bottom of `files/benchmarks.py` (for iron, chromium, lead, cadmium, copper, nickel, and arsenic).

### Task 3: Check Manuscript Wording (`files/main.pdf` and `files/supplement.pdf`)
Read through `files/main.pdf` and `files/supplement.pdf` and write a short list of page numbers and sentences if you spot **any** wording that:
- Calls a raw river-water comparison against a drinking-water standard a legal "violation" or "non-compliance".
- Calls a threshold change between 1997 and 2023 an environmental "jump", "surge", or "worsening pollution".
- Applies Bangladesh 2023 rules as if they were legally active during 2010–2022 sampling years.
- Compares generic chromium against a hexavalent-chromium-only standard (if your Gazette check shows it is hexavalent only).

Save those wording notes at the bottom of a short file called `wording_and_gazette_notes_author3.md` (or add them to the Notes column).

## What to Send Back When Finished
Send these items back to Author 1 (via GitHub Issue 3 or a Pull Request):
1. `gazette_schedule2_check.csv` (all rows completed, fake example row removed).
2. `other_benchmarks_check.csv` (all rows completed, fake example row removed).
3. Screenshots of the key Bangladesh Gazette Schedule 2 pages (especially the Chromium row and headers).
4. A short note listing any wording problems you found in `files/main.pdf` or `files/supplement.pdf`, plus your full name and completion date.
