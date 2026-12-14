# Author onboarding guide and task split

Repo: `ShMazumder/heavy-metal` (branch `main`, commit `3f8eccb`)

Welcome to the project. All of the heavy coding, data cleaning, map matching, model training, and LaTeX builds are already done and verified (`14/14` automated checks pass). Before we can click "Submit" on any journal website, all four of us need to check the data by hand, proofread the papers, add our real author details, and mint the public dataset link.

This guide explains what is in the repo, what happens next, and who is responsible for what.

---

## 1. What is in this project (the 4 papers and the dataset)

Instead of putting everything into one giant paper, we have four separate manuscripts and one dataset bundle. Please **do not** open or edit anything inside `archive/manuscripts/` (`paper_1_stoten`, `paper_6_soil_crop_bioaccumulation`, `conference_1_igarss`, `conference_2_water`). Those older drafts had data issues or targeted journals that lost their indexing, so we retired them.

Focus only on these four active papers (listed in the order we plan to submit them):

1. **Paper 3: Systematic Evidence Map** (target journal: *Environmental Research*)  
   File: [manuscripts/systematic_evidence_map/main.tex](../manuscripts/systematic_evidence_map/main.tex) (`main.pdf`, 24 pages)  
   Cover letter: [cover_letter_env_res.md](../manuscripts/systematic_evidence_map/cover_letter_env_res.md)  
   *What it is about:* Audits `28` published papers (`26` unique studies after removing two duplicates) to test whether existing Bangladesh river data is reliable enough to make national claims.

2. **Paper 2: Surface Water Synthesis** (target journal: *Environmental Pollution*)  
   File: [manuscripts/surface_water_synthesis/main.tex](../manuscripts/surface_water_synthesis/main.tex) (`main.pdf`, 26 pages)  
   Cover letter: [cover_letter_env_poll.md](../manuscripts/surface_water_synthesis/cover_letter_env_poll.md)  
   *What it is about:* Checks river water metal levels against WHO drinking guidelines and compares Bangladesh's old 1997 law vs. the updated 2023 law. Also explains why the HPI pollution index gets dominated by Cd and Pb.

3. **Paper 4: Geospatial Data Descriptor** (target journal: *Data in Brief*)  
   File: [manuscripts/geospatial_data_descriptor/main.tex](../manuscripts/geospatial_data_descriptor/main.tex) (`main.pdf`, 9 pages)  
   Cover letter: [cover_letter_data_in_brief.md](../manuscripts/geospatial_data_descriptor/cover_letter_data_in_brief.md)  
   Dataset zip: `manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip` (`7.7 MB`, described in [.zenodo.json](../.zenodo.json))  
   *What it is about:* A short "data paper" that simply describes our cleaned database (`503` rows, `211` sampling stations, `88` stations with river map coordinates) so other researchers can download and reuse it.

4. **Paper 5: Sediment Spatial ML** (target journal: *Journal of Hazardous Materials*)  
   File: [manuscripts/sediment_spatial_ml/main.tex](../manuscripts/sediment_spatial_ml/main.tex) (`main.pdf`, 16 pages)  
   Cover letter: [cover_letter_jhm.md](../manuscripts/sediment_spatial_ml/cover_letter_jhm.md)  
   *What it is about:* Tests machine-learning models on river-bed sediment data and shows where predictions work across unseen rivers (using an Area of Applicability boundary, covering `26.55%` of Bangladesh's river reaches) versus where models fail (surface water).

---

## 2. Flowchart of what happens next

```mermaid
flowchart TD
    S0["1. Clone GitHub repo and read your assigned files"] --> S1A
    S0 --> S1B
    S0 --> S1C
    S0 --> S1D

    S1A["2A. Spot-check numbers in original PDFs P01-P28"] --> S2["3. Send back your corrections, notes and kappa score"]
    S1B["2B. Second-reviewer quality check for Paper 3"] --> S2
    S1C["2C. Check that tables, charts and text numbers match"] --> S2
    S1D["2D. Spell check, proofread and check references"] --> S2

    S2 --> S3["4. Fill in real names, ORCIDs, emails and author order"]
    S3 --> S4["5. Upload dataset zip to Zenodo and get live DOI link"]
    S4 --> S5["6. Paste Zenodo DOI, kappa and author details into papers"]
    S5 --> S6["7. Re-build PDFs and run make test (must pass 14/14)"]

    S6 --> J1["8A. Submit Paper 3 to Environmental Research"]
    J1 --> J2["8B. Submit Paper 2 to Environmental Pollution"]
    J2 --> J3["8C. Submit Paper 4 to Data in Brief"]
    J3 --> J4["8D. Submit Paper 5 to Journal of Hazardous Materials"]
```

---

## 3. What each step actually means

### Step 1: Set up the repo on your computer
Pull the latest `main` branch from `https://github.com/ShMazumder/heavy-metal.git`. Read [README.md](../README.md) first so you understand how the folders work. If you plan to edit files directly in Git, make your own branch (`git checkout -b review/yourname`) so nobody accidentally overwrites someone else's work. If you are not comfortable with Git, you can write your edits in comments on the PDF or in a shared doc, and Author 1 will merge them.

### Step 2A: Spot-check our database against the original PDFs (`P01` to `P28`)
Right now, only one person has checked the original source PDFs (`P01.pdf` through `P28.pdf`). Journal reviewers will trust our numbers much more if another author double-checks a portion of them by hand. Here is what you are checking:
- Did we catch typos from the original PDFs properly in [pdf_errata_overrides.json](../data/raw/pdf_errata_overrides.json)?
- Do the latitude/longitude numbers match the tables or maps in the papers ([station_coordinates_audited.csv](../data/raw/station_coordinates_audited.csv))?
- Were the removed duplicate rows actually duplicates ([within_study_clones_excluded.csv](../data/processed/within_study_clones_excluded.csv) with `42` repeated rows, and [campaign_duplicates_excluded.csv](../data/processed/campaign_duplicates_excluded.csv) where papers `P21` and `P25` repeated data from `P20` and `P28`)?

### Step 2B: Second-reviewer check for Paper 3 (Cohen's kappa)
In systematic reviews, journals usually expect **two** people to rate the quality of the included studies independently, not one. Right now Paper 3 states honestly that a single curator scored all `28` papers across 8 quality questions (CEE domains: things like whether the paper reported detection limits, blanks/CRMs, filtration, and GPS coordinates).  
One co-author needs to pick `10` to `12` PDFs, score those same 8 questions without peeking at our answers first, and compare with [study_extraction_evidence.csv](../data/processed/study_extraction_evidence.csv). From that comparison, we compute **Cohen's kappa** (a simple score from `-1` to `1` measuring how often two reviewers agree by more than chance) and put the real score into Paper 3.

### Step 2C: Check that text, tables, and charts agree
Sometimes a script gets updated and a number in a paragraph or table caption is missed. Open the compiled PDF for your assigned paper and check that the sample counts, medians, percentages, and model scores written in the Abstract, Results, and Highlights match the tables and figures (`fig1`, `fig2`, `fig3`). Also zoom in on every `.png` figure to make sure labels do not overlap or get cut off.

### Step 2D: Proofreading, spelling, references, and journal rules
Go through your assigned `.tex` file (or `.pdf`) line by line:
- **Spelling & English:** All four papers are going to Elsevier journals, so stick to **American English** everywhere (`analyze`, `modeling`, `color`, `aluminum`, `liter` — do not mix British and American spelling inside the same paper). Keep sentences clear and direct.
- **Units and math symbols:** Make sure units stay consistent (`mg/L` for water, `mg/kg` for sediment, `0.45 µm` for filters, `km` for river distance) and acronyms are written out in full the first time they appear.
- **Highlights:** Every Elsevier paper needs `3` to `5` short bullet points at the top called "Highlights". Elsevier's submission portal rejects any bullet longer than `85` characters (including spaces!). Check the character count.
- **References (`.bib` files):** Open the `references.bib` file in your paper's folder. Check a handful of DOIs in a browser and make sure author names, years, journal names, and page numbers do not look garbled.
- **Data in Brief rules (Paper 4 only):** *Data in Brief* strictly bans interpretive or marketing words ("novel", "significant impact", "research gap", "demonstrates", etc.) because data papers are only allowed to describe what the data is and how it was collected. Check that Paper 4 stays 100% factual.

### Step 3: Fill in real author details (replacing placeholders)
Right now, all four `.tex` files and [.zenodo.json](../.zenodo.json) say `Author One`, `Author Two`, `Author Three` at `University Name` — and notice there are only 3 placeholder slots right now! We need all **4** of our real details filled into Section 5 below:
- Full name, department, university/institute, city, postcode, country, email
- **ORCID iD** (free 16-digit researcher ID from `orcid.org` — Elsevier requires this for co-authors)
- **Author order** for each paper (does not have to be identical on all four papers)
- **CRediT roles** (Elsevier's standard checklist of what each person did, such as `Conceptualization`, `Data curation`, `Formal analysis`, `Software`, `Validation`, `Visualization`, `Writing - original draft`, `Writing - review & editing`)
- Any grant/funding number (or confirm "no specific grant") and conflict-of-interest check.

### Step 4: Upload dataset to Zenodo and mint a DOI
A **DOI** (Digital Object Identifier) is a permanent link (`10.5281/zenodo.XXXXXXX`) that never breaks. We cannot put a fake or made-up DOI in Paper 4. Once Steps 2A–3 are finished so the database will not change again, Author 1 will upload `manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip` to Zenodo with all 4 authors listed, get the real DOI, and paste it into all four papers and cover letters.

### Step 5 & 6: Final rebuild and test check
After putting in the real names, Zenodo DOI, and kappa score, Author 1 recompiles all four PDFs (`pdflatex` + `bibtex`, making sure there are zero `[?]` citations or missing figure errors) and runs:
```bash
make bundles && make test
```
All `14` automated integrity tests must say `OK`, and the fresh `.zip` upload bundles get built in `manuscripts/submissions/`.

### Step 7: Submit one by one (always pick the $0 Subscription option)
Unless we have grant money to pay Open Access article fees (often `$2,500–$4,000+` per paper), on Elsevier's submission portal always select **Subscription / Green Open Access ($0 APC)**. We submit in order (**Paper 3 -> Paper 2 -> Paper 4 -> Paper 5**) so earlier papers and the Zenodo DOI are cleanly cross-referenced.

---

## 4. Who is doing what (4-author split)

| Author | Main ownership | Proofreading & spell-check | Data & validation checks | What to send back |
|---|---|---|---|---|
| **Author 1** *(Repo lead & corresponding author)* | GitHub repo, Zenodo upload, final builds, and submitting on the journal portals | Final check on cover letters ([env_res](../manuscripts/systematic_evidence_map/cover_letter_env_res.md), [env_poll](../manuscripts/surface_water_synthesis/cover_letter_env_poll.md), [data_in_brief](../manuscripts/geospatial_data_descriptor/cover_letter_data_in_brief.md), [jhm](../manuscripts/sediment_spatial_ml/cover_letter_jhm.md)) and Highlights `<= 85` char limit | Merge everyone's edits, add 4-author info + Zenodo DOI + kappa, run `make bundles && make test` (`14/14`), check `$0` Subscription option at upload | Updated [.zenodo.json](../.zenodo.json), live Zenodo DOI, passing `make test`, 4 submitted portals |
| **Author 2** *(Review & methods co-lead)* | **Paper 3** (*Environmental Research*: [main.tex](../manuscripts/systematic_evidence_map/main.tex)) | Spell-check, American English check, and clarity review on Paper 3 + [references.bib](../manuscripts/systematic_evidence_map/references.bib) | **Second-reviewer check:** score `10–12` PDFs across the 8 quality domains, compare with [study_extraction_evidence.csv](../data/processed/study_extraction_evidence.csv) to compute Cohen's kappa; verify PRISMA flow counts and odds ratio tables against [meta_regression_results.csv](../data/results/systematic_evidence_map/meta_regression_results.csv) | Scoring sheet + kappa number, Paper 3 edits, BibTeX & Highlights check |
| **Author 3** *(Water chemistry & stats checker)* | **Paper 2** (*Environmental Pollution*: [main.tex](../manuscripts/surface_water_synthesis/main.tex)) | Spell-check, math formulas (`HPI`, `S_i`, `1/S_i^2`), and units (`mg/L`, `0.45 µm`) on Paper 2 + [references.bib](../manuscripts/surface_water_synthesis/references.bib) | **Spot-check PDFs `P01`–`P15`:** verify overrides in [pdf_errata_overrides.json](../data/raw/pdf_errata_overrides.json), check WHO and Bangladesh ECR 1997 / ECR 2023 limit numbers, check dissolved vs. unfiltered water tags, and match Paper 2 tables/figures against [results.json](../data/results/surface_water_synthesis/results.json) | `P01`–`P15` check notes, regulatory table sign-off, Paper 2 prose & BibTeX edits |
| **Author 4** *(Maps, ML & data paper checker)* | **Paper 5** (*JHM*: [main.tex](../manuscripts/sediment_spatial_ml/main.tex)) and **Paper 4** (*Data in Brief*: [main.tex](../manuscripts/geospatial_data_descriptor/main.tex)) | Spell-check, acronym expansion, figure readability, and checking that Paper 4 has zero banned/interpretive words + both `references.bib` files | **Spot-check PDFs `P16`–`P28`:** verify GPS coordinates ([station_coordinates_audited.csv](../data/raw/station_coordinates_audited.csv)), `P21/P25` duplicate removal ([campaign_duplicates_excluded.csv](../data/processed/campaign_duplicates_excluded.csv)), and match Paper 5 numbers against [cv_benchmark_all_models.csv](../data/results/sediment_spatial_ml/cv_benchmark_all_models.csv), [aoa_coverage_summary.csv](../data/results/sediment_spatial_ml/aoa_coverage_summary.csv), and [sediment_mc_aoa_summary.csv](../data/results/sediment_spatial_ml/sediment_mc_aoa_summary.csv) | `P16`–`P28` check notes, Paper 4 & 5 line/figure edits, Data in Brief spec check |

---

## 5. Author sign-off sheet (fill this in together)

Copy and fill in your row once you finish your assigned checks:

| Slot | Full name | Affiliation (Dept, University, City, Postcode, Country) | Institutional email | ORCID iD | CRediT roles | Funding / COI note | Checks done (`[ ]`) |
|---|---|---|---|---|---|---|---|
| **Author 1** | | | | | | | `[ ]` |
| **Author 2** | | | | | | | `[ ]` |
| **Author 3** | | | | | | | `[ ]` |
| **Author 4** | | | | | | | `[ ]` |

### Final author order per paper
- **Paper 3 (*Environmental Research*):** `1. _______, 2. _______, 3. _______, 4. _______` (Corresponding: `_______`)
- **Paper 2 (*Environmental Pollution*):** `1. _______, 2. _______, 3. _______, 4. _______` (Corresponding: `_______`)
- **Paper 4 (*Data in Brief*):** `1. _______, 2. _______, 3. _______, 4. _______` (Corresponding: `_______`)
- **Paper 5 (*Journal of Hazardous Materials*):** `1. _______, 2. _______, 3. _______, 4. _______` (Corresponding: `_______`)
