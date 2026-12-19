# Author 2 Task Instructions: Blind Second Verification of Surface-Water Papers

## Purpose of Your Work
Your job is to act as an independent second reader for the most important surface-water papers in our project (GitHub Issue 2). Earlier, one person copied the metal measurements from these research papers into our database. Even careful readers can misread a decimal point, shift one column to the left or right, confuse a unit (micrograms per liter compared to milligrams per liter), or drop a less-than symbol.

By reading the original research papers yourself and writing down exactly what you see, we can catch any real error before publishing our papers.

## The Most Important Rule: Stay Blind
Do **not** open `data/processed/water_data.csv`, `data/processed/sediment_data.csv`, `data/processed/master_harmonized.csv`, or `docs/audits/source_crosswalk.csv` anywhere in the main repository until you finish your spreadsheet and send it to Author 1.

If you look at the previous spreadsheet first, your eyes will naturally agree with it and you may miss genuine mistakes. Read only the Portable Document Format files inside your own `files/` folder.

## What Is Inside Your Folder
1. `files/priority-batch-1/` — start with these three papers first:
   - `P02_Bhuiyan_et_al_2015_Buriganga.pdf`
   - `P04_Hossain_et_al_2021_Buriganga.pdf`
   - `P08_Hasan_et_al_2024_Buriganga.pdf`
2. `files/priority-batch-2/` — do these two papers second:
   - `P06_Baki_et_al_2019_Buriganga.pdf`
   - `P22_Islam_2021_Korotoa.pdf`
3. `files/optional-spot-checks/` — five extra papers for quick checking if you have time after completing Batches 1 and 2:
   - `P09_Ali_et_al_2016_Karnaphuli.pdf`
   - `P11_Khatun_et_al_2021_Karnaphuli.pdf`
   - `P18_Ali_et_al_2021_Kirtankhola.pdf`
   - `P20_Proshad_et_al_2021_Rupsa.pdf`
   - `P28_Islam_et_al_2015_Korotoa.pdf`
4. `templates/blind_check_author2.csv` — the spreadsheet template where you type every number you read.
5. `templates/paper_notes_author2.md` — a structured notes sheet for recording methods, units, filtration timing, and unclear entries for each paper.

## How to Fill `templates/blind_check_author2.csv`
Open `templates/blind_check_author2.csv` in Microsoft Excel, LibreOffice Calc, or Google Sheets. Delete the fake `EXAMPLE_P99` row before you submit your final file.

Put **one metal measurement from one station and one season** on each row. Fill every column carefully:
- `Study_Identifier`: write the paper code (`P02`, `P04`, `P08`, `P06`, `P22`, and so on).
- `PDF_Viewer_Page`: write the page number shown at the top or bottom of your Portable Document Format viewer (starting from 1 on the cover page), not the journal's printed page number.
- `Table_Name`: write the exact table name (for example `Table 2` or `Table 3`).
- `Matrix`: write `Water` or `Sediment`.
- `River_Name`: write the river name exactly as printed (for example `Buriganga`, `Turag`, `Karnaphuli`, `Meghna`, `Padma`, `Shitalakhya`, or `Korotoa`).
- `Station_Label`: write the exact station code printed in the table (for example `BW12`, `BS1`, `TS3`, `St-4`).
- `Season_Label`: write the exact season label printed in the paper (for example `Winter`, `Summer`, `Rainy`, `Pre-monsoon`, or `March`). Do not rename a season yourself.
- `Sampling_Year`: write the four-digit year when samples were collected if printed in the table or Methods section (otherwise write `Not stated`).
- `Metal`: write the full name or standard chemical symbol consistently (use `Lead`, `Chromium`, `Cadmium`, `Arsenic`, `Nickel`, `Copper`, `Zinc`, `Iron`, `Manganese`, or `Cobalt`, or `Pb`, `Cr`, `Cd`, `As`, `Ni`, `Cu`, `Zn`, `Fe`, `Mn`, `Co` — pick one style and keep it consistent).
- `Raw_Printed_Value`: copy the **exact text printed in the table**. Do **not** multiply or divide by 1,000. Do **not** round numbers. If the table prints `<0.02`, write `<0.02`. If it prints `BDL`, write `BDL`. If it prints `ND`, write `ND`. If it prints `0.00`, write `0.00`. If it prints a mean plus or minus a standard deviation (for example `0.15 ± 0.02`), write the mean (`0.15`) here and mention that it is a mean with standard deviation in the notes column.
- `Raw_Printed_Unit`: write the exact unit printed in the table header or footnote (for example `milligrams per liter`, `micrograms per liter`, `mg/L`, `ug/L`, `mg/kg`, or `ppm`).
- `Sample_Filtration_or_Digestion`: read the Materials and Methods section and write exactly how the water sample was prepared — specifically whether it was filtered through a 0.45 micrometer filter **before** acid was added, **after** acid was added, unfiltered, or digested with acid first. If the paper does not say, write `Not stated`.
- `Instrument_Reported`: write the exact instrument type and model printed in Methods (for example `Flame Atomic Absorption Spectrophotometer`, `Graphite Furnace Atomic Absorption Spectrophotometer`, or `Inductively Coupled Plasma Mass Spectrometer`, plus brand and model name).
- `Numeric_Detection_Limit_Printed`: if the paper prints a numeric Limit of Detection or Limit of Quantification table, copy the limit for that metal with its unit. If none is printed, write `Not stated`.
- `Notes_on_Ambiguity`: record anything confusing — missing units, numbers close to a neighboring column, possible typos printed by the authors, or whether a zero means "rounded" or "below detection".

## Detailed Paper-by-Paper Checklist

### Priority Batch 1 — Do These Three Papers First
These three papers report much higher metal concentrations than several newer papers and contribute 42 of the 117 lead exceedances in our synthesis. Checking them carefully is our highest scientific priority.

#### 1. `P02` (`files/priority-batch-1/P02_Bhuiyan_et_al_2015_Buriganga.pdf`)
- Extract **every station and every heavy metal** from **Table 2 (water)** and **Table 3 (sediment)**.
- Look very carefully at stations `BW12` through `BW15` (water) and `RS14` through `RS15` (sediment) for every `<` (less-than) entry. Write the exact `<` number without turning it into zero.
- Check the Methods section for filtration timing (was the water filtered before or after nitric acid was added?) and the exact instrument model.
- Check whether any numeric Limit of Detection table is printed anywhere in the paper.

#### 2. `P04` (`files/priority-batch-1/P04_Hossain_et_al_2021_Buriganga.pdf`)
- Extract **both rivers** — Buriganga (`BS1` through `BS5`) and Turag (`TS1` through `TS5`) — across both seasons, for both **water** and **sediment** tables.
- **Very important unit check:** Compare the units printed in the table header against the units mentioned in the Abstract, Results text, and Discussion. Make sure water concentrations (especially nickel and lead) really are in milligrams per liter and not accidentally mislabeled micrograms per liter.
- Copy every Below Detection Limit, Not Detected, or zero entry exactly as printed, and record whether a Limit of Detection table appears anywhere.

#### 3. `P08` (`files/priority-batch-1/P08_Hasan_et_al_2024_Buriganga.pdf`)
- Extract **Table 2** completely for all **five rivers** (Buriganga, Shitalakhya, Karnaphuli, Meghna, Padma) across all **three seasons** (Winter, Summer, Rainy) and all **eight metals** (`Cd, Cr, Cu, Fe, Mn, Pb, Zn, Ni`).
- Table 2 has multi-line mean plus-or-minus standard deviation cells. Go slowly down one column at a time so values do not accidentally shift left or right into the wrong metal column.
- Check carefully for every `BDL` (Below Detection Limit) cell and every missing value.
- Check whether the paper prints exact Global Positioning System coordinates for sampling points or only names rivers/general areas.

### Priority Batch 2 — Do These Two Papers Second

#### 4. `P06` (`files/priority-batch-2/P06_Baki_et_al_2019_Buriganga.pdf`)
- Extract **Table 2** completely for Buriganga and Turag across all printed seasons/months.
- **Very important column check:** Look closely at the **Zinc (`Zn`) column** and the **Potassium (`K`) column** standing next to it, especially in March. Write down the exact printed Zinc entries AND record the adjacent Potassium numbers inside `templates/paper_notes_author2.md` so Author 1 can verify they are completely separated.
- Copy every `<` and `ND` entry verbatim and confirm the exact unit (`micrograms per liter` compared to `milligrams per liter`).

#### 5. `P22` (`files/priority-batch-2/P22_Islam_2021_Korotoa.pdf`)
- Open **Table 4** and extract **only the surface-water portion** (`St-1` through `St-10` in both Winter and Rainy seasons). Ignore any sediment or soil rows inside the same table.
- Pay extra attention to decimal places for **arsenic (`As`)**, **cadmium (`Cd`)**, and **zinc (`Zn`)**, because a single shifted digit changes a reading by 10 times or 100 times.
- Confirm the exact unit printed at the top of the table (`micrograms per liter` compared to `milligrams per liter`).

### Optional Spot-Checks (After Finishing Batches 1 and 2)
Pick 5 to 10 station rows from each paper inside `files/optional-spot-checks/`:
- **`P09`**: also verify exact sampling year(s) and exact season names.
- **`P11`**: check closely whether the paper prints **any numeric Limit of Detection** for its `BDL` (Below Detection Limit) cells, and note which metals used Graphite Furnace Atomic Absorption Spectrometry compared to Flame Atomic Absorption Spectrometry.
- **`P18`**: verify the exact sampling year(s) and season names printed for each campaign.
- **`P20`**: spot-check mean water values and units.
- **`P28`**: spot-check station water values and units.

## Common Mistakes to Avoid
1. Do **not** convert `BDL`, `ND`, or `<0.02` into `0`.
2. Do **not** convert units yourself inside `Raw_Printed_Value` — always record the raw printed number and raw printed unit separately.
3. Do **not** copy the standard deviation (the number after `±`) by mistake instead of the mean (the number before `±`).
4. Do **not** skip rows that look strange or very high — record them and write a short comment in `Notes_on_Ambiguity`.

## What to Send Back When Finished
Send both completed files from `templates/` back to Author 1 (via GitHub Issue 2 or a Pull Request):
1. `blind_check_author2.csv` (with the fake `EXAMPLE_P99` row deleted).
2. `paper_notes_author2.md` (with every section filled in, plus the sign-off confirming you stayed blind).
