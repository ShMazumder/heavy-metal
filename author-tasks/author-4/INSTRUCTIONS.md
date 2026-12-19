# Author 4 Task Instructions: Blind Second Verification of Sediment Papers, Supplement, and Suspected Overlaps

## Purpose of Your Work
Your job is to act as an independent second reader for the most important bed-sediment papers, the `P17` publisher supplement, the suspected `P13`/`P14` overlap, and the ambiguous `P27` table (GitHub Issue 2).

Earlier, one person extracted these values into our database. Your independent reading checks whether every concentration, unit, season label, coordinate, and duplicate-study exclusion is truly backed by the original paper.

## The Most Important Rule: Stay Blind
Do **not** open `data/processed/sediment_data.csv`, `data/processed/water_data.csv`, `data/processed/master_harmonized.csv`, or `docs/audits/source_crosswalk.csv` anywhere in the main repository until you finish your spreadsheet and verdict note and send them to Author 1.

Read only the Portable Document Format files inside your own `files/` folder.

## What Is Inside Your Folder
1. `files/priority-papers/` — do all of these carefully:
   - `P13_Islam_et_al_2015_Paira.pdf`
   - `P14_Islam_et_al_2017_Paira.pdf`
   - `P17_Acharjee_et_al_2022_Surma.pdf`
   - `P17_S1.pdf` (publisher supplement for `P17`)
   - `P19_Proshad_et_al_2019_Rupsa.pdf`
   - `P27_Mortuza_2024_Padma.pdf`
2. `files/optional-spot-checks/` — extra papers for quick checking after completing all priority papers:
   - `P01_Islam_et_al_2017_Buriganga.pdf`
   - `P03_Islam_et_al_2022_Old_Brahmaputra.pdf`
   - `P05_Nargis_et_al_2019_Buriganga.pdf`
   - `P10_Nur_E_Alam_et_al_2022_Karnaphuli.pdf`
   - `P12_Ahmed_et_al_2025_Karnaphuli.pdf`
   - `P20_Proshad_et_al_2021_Rupsa.pdf`
   - `P21_Proshad_et_al_2020_Rupsa.pdf`
   - `P24_Kubra_et_al_2022_Rupsa.pdf`
   - `P25_Islam_et_al_2017_Korotoa.pdf`
   - `P28_Islam_et_al_2015_Korotoa.pdf`
3. `templates/blind_check_author4.csv` — the spreadsheet template where you type the printed values you read.
4. `templates/decision_note_p14_and_p27.md` — a fill-in-the-blank verdict form for `P13` compared to `P14`, `P17` supplement, `P19` season order, `P27` units and coordinates, and optional spot-checks.

## How to Fill `templates/blind_check_author4.csv`
Open `templates/blind_check_author4.csv` in Microsoft Excel, LibreOffice Calc, or Google Sheets. Delete the fake `EXAMPLE_P99` row before submitting.

Put **one metal measurement from one station and one season** on each row:
- `Study_Identifier`: write the paper code (`P13`, `P14`, `P17`, `P19`, `P27`, and so on).
- `PDF_Viewer_Page`: write the page number shown by your Portable Document Format viewer (starting from 1 on the first page of the file), not the printed journal page.
- `Table_Name`: write the exact table name (for example `Table 2`, `Table S1`, or `Table S3`).
- `Matrix`: write `Sediment` or `Water`.
- `River_Name`: write the exact river name (`Paira`, `Surma`, `Rupsa`, `Padma`, and so on).
- `Station_Label`: write the exact station code printed in the table (`P1`, `S1`, `R1`, and so on).
- `Season_Label`: write the exact season label printed in the paper (do not rename seasons yourself).
- `Sampling_Year`: write the four-digit year when samples were collected if printed (otherwise write `Not stated`).
- `Metal`: write the metal name or symbol consistently across all rows.
- `Raw_Printed_Value`: copy the **exact text printed in the table**. Do **not** convert units or round numbers. If it says `<0.5`, `BDL`, `ND`, or `0.00`, copy that exact text. If a cell prints mean plus-or-minus standard deviation, copy only the mean here and mention standard deviation in `Notes_on_Ambiguity`.
- `Raw_Printed_Unit`: write the exact unit printed in the table header or footnote (for example `milligrams per kilogram dry weight`, `mg/kg`, `ug/kg`, `ppm`, or `micrograms per liter`).
- `Sample_Filtration_or_Digestion`: write the exact extraction or digestion method described in Methods — especially distinguishing **total acid digestion** from **diethylenetriaminepentaacetic acid (DTPA) bioavailable extraction**.
- `Instrument_Reported`: write the exact instrument type and model reported in Methods.
- `Numeric_Detection_Limit_Printed`: copy the printed numeric Limit of Detection if given, otherwise write `Not stated`.
- `Notes_on_Ambiguity`: note missing units, possible author typos, unclear headings, or column alignment hazards.

## Detailed Priority-Paper Checklist

### 1. Overlap Check: `P13` Compared to `P14` (Paira River)
Files: `files/priority-papers/P13_Islam_et_al_2015_Paira.pdf` and `files/priority-papers/P14_Islam_et_al_2017_Paira.pdf`.
- Extract all 8 stations (`P1` through `P8`) for both seasons in `P13` and all 8 stations (`P1` through `P8`) in `P14`.
- Check the **sampling dates and months**, **author lists**, **study-area maps**, and **coordinates** in both papers.
- Calculate the simple average of the two seasons in `P13` for at least three metals (for example chromium, nickel, and lead) and compare it side by side with `P14`.
- In Section 1 of `templates/decision_note_p14_and_p27.md`, write a clear 3 to 5 sentence verdict: **Keep P14 excluded as a duplicate of P13** OR **Restore P14 as a separate field campaign**. State your exact page-number evidence.

### 2. Supplement Check: `P17` (Surma River)
Files: `files/priority-papers/P17_Acharjee_et_al_2022_Surma.pdf` and `files/priority-papers/P17_S1.pdf`.
- Read the **Methods section** of the main paper (`P17_Acharjee_et_al_2022_Surma.pdf`) and confirm exactly which metals used **diethylenetriaminepentaacetic acid (DTPA) extraction** (usually bioavailable fraction) and which metals used **total acid digestion**. These two fractions must never be mixed in the same database column.
- Check **Table 6** in the main paper and confirm whether it reports concentration numbers or **ecological risk factors** (risk factors must never be used as concentrations).
- Open `P17_S1.pdf` and extract **all 15 stations (`S1` through `S15`)** from:
  - **Table S1**: check every latitude and longitude (degrees, minutes, seconds — confirm North and East are readable and sensible inside northeastern Bangladesh).
  - **Table S3**: extract every metal value and exact unit printed.
- Note any mismatch between summary statistics printed in the main paper and the station values in Table S3 inside Section 2 of `decision_note_p14_and_p27.md`.

### 3. Season-Order Check: `P19` (Rupsa River)
File: `files/priority-papers/P19_Proshad_et_al_2019_Rupsa.pdf`.
- Earlier during automated auditing, 45 values changed in `P19`. The biggest risk in `P19` is swapping the two season columns.
- Check **all 21 stations (`R1` through `R21`)** across both seasons for all printed metals.
- Copy the exact left-to-right column headers (for example Summer first then Winter, or Winter first then Summer) into Section 3 of `decision_note_p14_and_p27.md`.

### 4. Ambiguous Unit and Coordinate Check: `P27` (Padma River)
File: `files/priority-papers/P27_Mortuza_2024_Padma.pdf`.
- Extract **both water and sediment** values from **Table 1** (all 3 sites).
- Copy the **exact Table 1 heading and unit text** verbatim into Section 4 of `decision_note_p14_and_p27.md`. Look closely at whether sediment truly says milligrams per kilogram or is ambiguous or mislabeled.
- Read the **Methods and Discussion** sections for any sentence that confirms the sediment unit.
- Compare the **order and names of the 3 sites in Table 1** against the **latitude and longitude numbers printed in Methods/text**. Note whether any coordinate is malformed, missing a digit, or listed in a different order than Table 1.
- Write a clear verdict on both questions: (a) keep sediment as provisional milligrams per kilogram, change unit, or exclude; and (b) keep coordinates withheld or safely restored.

### Optional Spot-Checks (After Finishing All Priority Papers)
In `files/optional-spot-checks/`:
- `P01`, `P03`, `P05`, `P12`, `P24`: spot-check 5 station rows each (and confirm `P12` publication year is `2025`).
- `P10`: check the **cadmium (`Cd`) column** specifically (an older spreadsheet once mistakenly copied chromium values into cadmium).
- `P21` compared to `P20`: quickly confirm whether `P21` repeats the exact same Rupsa water measurements as `P20`.
- `P25` compared to `P28`: quickly confirm whether `P25` repeats the exact same Korotoa sediment measurements as `P28`.

## Common Mistakes to Avoid
1. Do **not** mix DTPA-extracted values with total acid-digested values (`P17`).
2. Do **not** copy ecological risk factors as metal concentrations (`P17` Table 6).
3. Do **not** rename seasons or flip Summer and Winter columns (`P13`, `P19`).
4. Do **not** turn `BDL`, `ND`, or `<` entries into `0`.

## What to Send Back When Finished
Send both completed files from `templates/` back to Author 1 (via GitHub Issue 2 or a Pull Request):
1. `blind_check_author4.csv` (with the fake `EXAMPLE_P99` row deleted).
2. `decision_note_p14_and_p27.md` (with Sections 1 to 4 fully answered and the blind-check sign-off completed).
