# Author 1 Task Instructions: Rights Review, Author Information, Journal Eligibility, and Disagreement Resolution

## Purpose of Your Work
Before we can submit any of our three papers to a journal or upload the database to Zenodo, we must settle legal permissions, complete real author information, and resolve any differences found by Authors 2 and 4. Automated code checks cannot do this work because they cannot read publisher copyright pages, confirm who the real authors are, or judge legal terms.

This folder covers GitHub Issue 4 (third-party rights and metadata) and the final decision step of GitHub Issue 2 (resolving disagreements between the first extraction and the blind second extractions from Authors 2 and 4).

## What Is Inside Your Folder
1. `files/literature/primary/` — all 28 primary research paper Portable Document Format files (`P01` through `P28`).
2. `files/literature/comparative/` — all 5 comparative review paper files and 2 citation files.
3. `files/literature/methodology/` — all 3 methods reference paper files.
4. `files/literature/supplements/` — 1 publisher supplement file (`P17_S1.pdf`).
5. `files/geospatial/` — the 2 map data files (`hydrorivers_bangladesh.gpkg` and `bangladesh_boundary.geojson`).
6. `files/project-documents/` — copies of the current `LICENSE`, `.zenodo.json`, `RELEASE_NOTES.md`, and `REVIEW_STATUS.md`.
7. `templates/rights_inventory.csv` — a pre-filled spreadsheet listing the files to check.
8. `templates/author_metadata_and_signoff.csv` — a blank spreadsheet for all four authors.
9. `templates/adjudication_log.csv` — a template for recording every disagreement decision.
10. `templates/license_and_venue_decisions.md` — a structured decision sheet to fill in.

Note that the `templates/` folder holds real template files you can edit directly. Save a copy before editing if you want a backup.

## Ground Rules
- Do not edit any file inside `manuscripts/`, `src/`, or `data/processed/` yet.
- Do not assume that downloading or reading a paper gives us permission to share that file publicly. Reading a paper to extract numerical facts and re-uploading the publisher's formatted Portable Document Format file are two separate legal actions.
- Do not guess a license. Always open the article web page or the first page of the file to confirm the exact license printed by the publisher.
- If a license is unclear, mark it `Unclear` and choose `Remove_And_Link_Only` so we do not break copyright law.

## Step-by-Step Tasks

### Task 1: Complete the Sharing-Rights Table (`templates/rights_inventory.csv`)
Open `templates/rights_inventory.csv` in Microsoft Excel, LibreOffice Calc, or Google Sheets. The first five columns are already filled for every file inside `files/literature/` and `files/geospatial/` (37 Portable Document Format files, 2 citation files, and 2 map files).

Note about the 2 citation files (`10.1007_s11356-024-34225-6-citation.ris` and `S2949750725000951.bib`): those are plain bibliographic metadata files, so you can mark them as metadata records and focus your careful legal checking on the 37 Portable Document Format files and the 2 map files.

For every row, fill in these six blank columns:
1. `Publisher_Name_Verified` — write the exact publisher name printed on the paper (for example Springer Nature, Elsevier, Taylor and Francis, Multidisciplinary Digital Publishing Institute, Frontiers, AIMS Press, or Korean Society of Fisheries and Aquatic Science).
2. `Open_Access_License_Name_and_Version` — open the paper's first page or visit the Digital Object Identifier link already listed in column 5. Write the exact license text (for example `Creative Commons Attribution 4.0 International`, `Creative Commons Attribution-NonCommercial 4.0`, or `All rights reserved / subscription article`).
3. `Evidence_Page_or_Link_Checked` — write the page number inside the file or paste the exact web address where you saw the license statement.
4. `Allowed_To_Redistribute_Publicly_Yes_No_Unclear` — write `Yes` only if the license explicitly allows public redistribution with proper credit (such as Creative Commons Attribution 4.0 International). Write `No` if it is a closed subscription article or prohibits redistribution. Write `Unclear` if the terms are missing or confusing.
5. `Action_Keep_or_Remove_And_Link_Only` — write `Keep` only when column 4 is `Yes` and any required credit is easy to include. Otherwise write `Remove_And_Link_Only` (meaning we will remove the file from public GitHub and Zenodo releases and keep only its citation and Digital Object Identifier link).
6. `Required_Attribution_or_Notes` — copy any exact copyright notice or credit line required by the publisher, or write `None`.

### Task 2: Check Both Geospatial Map Files (`templates/license_and_venue_decisions.md`, Section 2)
1. **`files/geospatial/hydrorivers_bangladesh.gpkg`**: Visit the official HydroSHEDS website (https://www.hydrosheds.org/products/hydrorivers) and read the License and Terms of Use section. Confirm whether we are allowed to publicly share a clipped or Bangladesh-masked subset of HydroRIVERS version 1.0 on GitHub and Zenodo, and copy the exact citation and disclaimer they require.
2. **`files/geospatial/bangladesh_boundary.geojson`**: Record where this boundary polygon came from (for example Humanitarian Data Exchange, Database of Global Administrative Areas, or Natural Earth), its exact license, whether public redistribution is allowed, and the exact credit text. If the original source cannot be verified, mark it for replacement with an openly licensed boundary file before public release.

### Task 3: Decide Our Repository License Split (`templates/license_and_venue_decisions.md`, Section 1)
Look at `files/project-documents/LICENSE`. Right now it applies a single Creative Commons Attribution 4.0 International license to all compiled datasets, tables, and documentation in the repository. That wording is too broad because third-party files and copyrighted papers are sitting in the same repository.

Write down our clean license separation plan:
- Original software code written by our team: MIT License.
- Original curated tables and project documentation written by our team (only where we hold legal rights): Creative Commons Attribution 4.0 International.
- Third-party papers, supplements, and map layers: excluded from our license and listed separately with their own copyright notices (or removed where redistribution is not allowed).

### Task 4: Confirm Data in Brief Journal Fit and Fee Waiver (`templates/license_and_venue_decisions.md`, Section 3)
Open the official Elsevier *Data in Brief* Guide for Authors and "What data are suitable" web page.
1. Confirm whether *Data in Brief* accepts datasets compiled from already-published scientific tables. Write down the exact wording or summary from the journal page and save the web address and date.
2. Confirm with all four authors that every single institutional affiliation listed on the paper is in Bangladesh (with zero foreign dual affiliations). Under Elsevier's Research4Life Group A policy, even one affiliation outside Group A removes the full open-access fee waiver. Every listed affiliation must be completely truthful.
3. Also read the *Data in Brief* template instructions and save a link to Elsevier's mandatory Microsoft Word template so we can copy Paper 4 into it once all numbers are finalized.

### Task 5: Collect Real Author Information (`templates/author_metadata_and_signoff.csv`)
Send `templates/author_metadata_and_signoff.csv` to Authors 2, 3, and 4 (or fill it with their confirmed replies) so every row has:
- Full legal name as it should appear on the published papers.
- Exact department, university or institution, city, postcode, and country (`Bangladesh`).
- Institutional email address.
- Open Researcher and Contributor Identifier (if the author has one; optional but strongly recommended).
- Contributor Roles Taxonomy roles (for example Conceptualization, Methodology, Software, Validation, Data curation, Formal analysis, Writing - original draft, Writing - review and editing).
- Competing financial interests statement and funding statement (for example `None declared` and exact grant numbers if any).
- Confirmed author order for each of the three papers (Environmental Research, Data in Brief, Journal of Hazardous Materials).
- Explicit approval (`Yes`) of the artificial intelligence assistance disclosure statement after checking our edits.

Record the final author order in both `author_metadata_and_signoff.csv` and Section 4 of `license_and_venue_decisions.md`.

### Task 6: Resolve Extraction Disagreements After Authors 2 and 4 Finish (`templates/adjudication_log.csv`)
Wait until Author 2 submits `blind_check_author2.csv` and Author 4 submits `blind_check_author4.csv`.
1. Compare their blind spreadsheets row by row against our current database files in the main repository (`data/processed/water_data.csv` and `data/processed/sediment_data.csv`).
2. Do not erase or overwrite any difference silently.
3. Write every single mismatch into `templates/adjudication_log.csv` (delete the fake `EXAMPLE_P99` row before finishing).
4. For each mismatch, open the exact Portable Document Format page yourself and write down: the previous value, the second extractor's value, the final agreed value, the unit, the exact page and table name, the clear reason, your name, and the date.
5. If you and the checker still disagree on a number, ask the other checker (Author 2 checks Author 4's item, or Author 4 checks Author 2's item) to read that single page and break the tie. Write their name in `Tie_Breaker_Name_If_Used`.

## What to Send Back When Finished
Submit these four completed files from `templates/` (either as a pull request on GitHub or attached to GitHub Issues 2 and 4):
1. `rights_inventory.csv` (all rows completed, especially all 37 Portable Document Format files and both map files).
2. `author_metadata_and_signoff.csv` (all four real author rows completed).
3. `license_and_venue_decisions.md` (all five sections completed).
4. `adjudication_log.csv` (completed after Authors 2 and 4 send back their blind spreadsheets).
