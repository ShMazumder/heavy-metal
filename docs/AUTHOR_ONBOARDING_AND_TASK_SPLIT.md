# Author onboarding guide and task split

Repo: `ShMazumder/heavy-metal` (branch `main`, commit `3f8eccb`)

Welcome to the project. All of the heavy coding, data cleaning, map matching, model training, and LaTeX builds are already done and verified (`14/14` automated checks pass). Before we can click "Submit" on any journal website, all four of us need to check the data by hand, proofread the papers, add our real author details, and mint the public dataset link.

This guide explains what is in the repo, what happens next, and who is responsible for what.

---

## 1. What is in this project (the 4 papers and the dataset)

Instead of putting everything into one giant paper, we have four separate manuscripts and one dataset bundle. Please **do not** open or edit anything inside `archive/manuscripts/` (`paper_1_stoten`, `paper_6_soil_crop_bioaccumulation`, `conference_1_igarss`, `conference_2_water`). Those older drafts had data issues or targeted journals that lost their indexing, so we retired them.

Focus only on these four active papers (listed in the order we plan to submit them). Each breakdown below tells you what the paper is trying to answer, how we built it, and what the numbers say.

### 1.1 Paper 3: Systematic Evidence Map (submit #1)
- **Title:** Can Published Evidence Support National-Scale Inference on Metal Contamination in Bangladesh's Rivers? A Critical Systematic Review of Analytical Comparability, Spatial Representativeness, and Ecological Risk Assessment
- **Target journal:** *Environmental Research* (Elsevier)
- **Files:** [manuscripts/systematic_evidence_map/main.tex](../manuscripts/systematic_evidence_map/main.tex) (`main.pdf`, 24 pages) | [Cover letter](../manuscripts/systematic_evidence_map/cover_letter_env_res.md)
- **Abstract (in short):** Dozens of papers report toxic metals in Bangladesh's rivers, and earlier reviews simply pooled those numbers together. We tested whether those published papers are actually comparable and evenly spread out enough to speak for the whole country. Auditing `28` papers (`2010–2025`, giving `26` unique campaigns and `503` cleaned lab rows after removing duplicates) shows three big blind spots in lab methods, map coverage, and risk indexes.
- **Research Questions (RQs):**
  - `RQ1`: Where and when were Bangladesh river studies done, and which rivers get ignored?
  - `RQ2`: Can we compare metal numbers from different lab machines (Flame-AAS vs. GF-AAS/ICP-MS), filter rules (`0.45 µm` vs. unfiltered), and detection limits (LODs)?
  - `RQ3`: How accurate are the sampling coordinates, and how much of Bangladesh's major river length is actually covered by published sites?
  - `RQ4`: Are popular pollution indexes (`HPI` for water, Hakanson `RI` for sediment) giving real risk warnings, or are they distorted by math?
  - `RQ5`: What concrete monitoring plan does Bangladesh need next under the updated ECR 2023 water rules?
- **Our Contributions:** Unlike earlier narrative reviews that just averaged raw tables, we audited every source PDF by hand across 8 quality rules (PRISMA 2020 and ROSES standards), quarantined two duplicate papers (`P21` and `P25`), split studies by lab sensitivity and filtration type, and mapped every site onto Bangladesh's actual HydroRIVERS stream network.
- **Methodology:** We screened `28` studies (`26` primary campaigns, `503` deduplicated assays across `12` river systems), scored all `28` across 8 quality domains, compared Flame-AAS against high-sensitivity GF-AAS/ICP-MS using Mann-Whitney tests, snapped `88` georeferenced stations (`62` unique coordinates out of `211` stations) onto `2,224` HydroRIVERS reaches (`4,599.1 km`) in UTM Zone 45N, and ran cluster-robust GEE regressions for exceedances.
- **Results:**
  - `60.7%` of studies leave out numerical detection-limit (`LOD`/`LOQ`) tables. Because Flame-AAS machines cannot see very low concentrations cleanly, their reported medians end up `1.4x` to `15.9x` higher than GF-AAS/ICP-MS (`p <= 0.0029` across Pb, Cr, Cd, As, Ni). Only `51.0%` (`75/147` water metal rows, `4` studies) confirmed `0.45 µm` filtration before acid digestion.
  - `58.3%` (`123/211`) of stations have no GPS coordinates at all, and another `18.5%` (`39/211`) are only rough boxes or city midpoints. Putting all studies together (`62` unique coordinate points) covers only `23.8%` (`1,093.2 km`) of major river length within `25 km` (leaving `76.2%` / `3,506.0 km` uncovered; `83.1%` uncovered for water metals and `83.5%` for sediment).
  - Cluster GEE models show urban-industrial corridors strongly raise exceedance odds for Cd (`OR = 47.77`, `p = 0.001`), Ni (`OR = 14.30`, `p = 0.011`), and Cr (`OR = 9.21`, `p = 0.011`), plus higher odds in pre-monsoon dry weather (`Cd OR = 33.00`, `As OR = 17.14`, `Cr OR = 7.82`).
  - In sediment (`N = 250`), Cd exceeds Earth-crust baselines in `97.4%` (`N = 230`) and As in `93.1%` (`N = 189`), while Hakanson `RI` scores get >`80%` of their total purely from Cd's high toxicity weight (`T_r = 30`).
- **Conclusion:** Published academic papers measure polluted urban-industrial hot spots with incompatible lab methods, not the national baseline. Future Department of Environment (DoE) monitoring needs standardized `0.45 µm` filtration, ICP-MS/GF-AAS limits, mandatory GPS coordinates, and sampling on unmonitored mainstems like the Padma, Jamuna, and Lower Meghna.

---

### 1.2 Paper 2: Surface Water Synthesis (submit #2)
- **Title:** Heavy Metals in Monitored River Corridors of Bangladesh: A Critical Synthesis of Published Records (2010--2025), Regulatory Benchmark Discordance, and Hydrographic Surveillance Deficits
- **Target journal:** *Environmental Pollution* (Elsevier)
- **Files:** [manuscripts/surface_water_synthesis/main.tex](../manuscripts/surface_water_synthesis/main.tex) (`main.pdf`, 26 pages) | [Cover letter](../manuscripts/surface_water_synthesis/cover_letter_env_poll.md)
- **Abstract (in short):** We checked all `147` primary surface-water metal rows (`11` campaigns, plus `106` bulk water-quality rows across `5` campaigns) from `2010–2025` against WHO drinking limits, FAO irrigation limits, and both Bangladesh's old `ECR 1997` and new `ECR 2023` laws. We also prove mathematically why the popular Heavy Metal Pollution Index (`HPI`) hides other metals behind Cd and Pb, test wet-vs-dry season dilution properly, and measure how strongly sampling sites hug cities instead of covering Bangladesh's rivers fairly.
- **Research Questions / Objectives:**
  1. How often do published river water samples break WHO, FAO, `ECR 1997`, and `ECR 2023` limits once we account for study clustering and lab sensitivity?
  2. Does adding or dropping metals change `HPI` scores, or is `HPI` mathematically locked onto Cd and Pb?
  3. Do dry and wet seasons really differ inside individual studies once small sample sizes are properly corrected?
  4. Are published sampling stations spread randomly across Bangladesh's river network, or clustered near industrial hubs?
- **Our Contributions:** Earlier reviews missed three things: (i) they compared old `ECR 1997` rules instead of the much stricter `ECR 2023` law, (ii) they did not notice the `1/S_i^2` math artifact inside `HPI`, and (iii) they tested seasons by lumping different rivers together instead of pairing wet and dry samples from the same study. We also built a Monte Carlo null test along the real river network to prove spatial sampling bias.
- **Methodology:** We ran `5,000`-resample study-cluster bootstraps and random-effects meta-analyses on exceedance rates, checked strictly filtered (`Pre_Acid_045um_Dissolved`) and high-sensitivity subsets separately, analyzed `HPI` (`W_i ~ 1/S_i` and `Q_i ~ 1/S_i` multiplying to `M_i / S_i^2`) on fixed Core-4 (`As, Cd, Cr, Pb`), Core-5, and All-7 panels, ran Hartung-Knapp-Sidik-Jonkman (HKSJ) paired seasonal meta-analyses alongside three-season (`pre-monsoon`, `winter`, `monsoon`) checks, and measured straight-line and along-river (Dijkstra) coverage vs. random point placement on HydroRIVERS.
- **Results:**
  - Lead (Pb) breaks the WHO drinking guideline (`0.010 mg/L`) in `88.1%` of rows (`119/135`; median `0.0330 mg/L`; meta-analysis pooled `84.3%`). High-sensitivity lab machines alone confirm `86.6%` Pb exceedance (`0.0222 mg/L`), and pre-acid `0.45 µm` dissolved samples confirm `90.7%` (`0.0253 mg/L`). Other WHO exceedances: Cr `67.8%`, As `66.3%`, Ni `60.0%`, Cd `53.6%`, Cu `1.1%`, Zn `1.3%`.
  - Moving from Bangladesh's old `ECR 1997` law to `ECR 2023` pulls national Pb exceedance up sharply to match WHO (`0.050 -> 0.010 mg/L`), and tightens Cd (`0.005 -> 0.003 mg/L`) and Ni (`0.100 -> 0.050 mg/L`), showing that old claims of "compliance" relied on outdated thresholds.
  - On Core-4 `HPI` (`N = 97`, `6` studies; median `192.49`, `68.0% > 100`), Cd and Pb carry `78.3%` of linear weight and `79.3%` of realized score share because `1/S_i^2` suppresses Cu and Zn by about one million times. On identical `N = 35` subsets, Core-4 (`254.13`), Core-5 (`253.38`), and All-7 (`253.02`) stay flat only because of that math damping.
  - Inside single studies (`3` to `5` studies per metal), HKSJ `95%` confidence intervals all cross `1.0` (meaning within-study seasonal differences are too noisy with so few paired studies to claim statistical significance), while pooled data shows a pre-monsoon As spike (linked to dry-season irrigation pumping) compared to winter and wet monsoon.
  - Academic sites cover only `17.0%` (`783.3 km` of `4,599.1 km`) of major rivers within `25 km` (`83.0%` straight-line / `89.0%` or `4,094.5 km` along-river uncovered), far below the `38.3%` coverage expected by random placement (`p <= 0.001`).
- **Conclusion:** Published surface-water data shows real, high dissolved metal pressure along monitored urban-industrial corridors under `ECR 2023`, but `HPI` mostly acts as a weighted Cd+Pb alert, paired seasonal data are still too thin, and over `80%` of major river length goes unmonitored.

---

### 1.3 Paper 4: Geospatial Data Descriptor (submit #3, right after Zenodo DOI is live)
- **Title:** A Curated and Snapped Geospatial Database of Heavy Metal Concentrations in River Sediments and Waters Across Bangladesh (2010--2025)
- **Target journal:** *Data in Brief* (Elsevier)
- **Files:** [manuscripts/geospatial_data_descriptor/main.tex](../manuscripts/geospatial_data_descriptor/main.tex) (`main.pdf`, 9 pages) | [Cover letter](../manuscripts/geospatial_data_descriptor/cover_letter_data_in_brief.md) | Dataset zip: `manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip` (`7.7 MB`) + [.zenodo.json](../.zenodo.json)
- **Abstract (in short):** Data on metals in Bangladesh's rivers is stuck inside PDF tables, lacks consistent GPS coordinates, mixes up filtered vs. total water digests, and mixes up acid-digested sediment with weak DTPA extracts. We built an open, cleaned relational database (`503` rows, `211` stations, `88` snapped onto HydroSHEDS river lines) in SQLite, CSV, Parquet, and GeoPackage formats so anyone can reuse it cleanly without repeating those errors.
- **Goal (Data Papers do not test hypotheses):** Turn scattered, error-prone PDF tables (`2010–2025`) into a machine-readable, verified geospatial dataset with explicit duplicate tracking, detection-limit (`LOD`) censoring flags, and river-network links.
- **Our Contributions:** (1) Fixed primary-PDF data bugs via declarative audit files (like `P10` Cr values pasted into Cd, `P17` DTPA values separated from total digests, `P06` Pb recovered from ug/L tables); (2) gave every physical site a unique `Station_UID` so recycled labels like `S1–S5` across different rivers never collide; (3) tracked all `42` dropped within-study clones and `12` quarantined cross-paper duplicates (`P21/P25`); (4) flagged every `<LOD`/`BDL` cell as `NaN` + `Censored_Flag = 1` instead of fake zeros; and (5) projected coordinates in meters (`UTM Zone 45N`) before snapping to HydroRIVERS.
- **Methodology:** Starting from `1,420` screened bibliography hits down to `28` papers (`26` unique campaigns), we built a `9`-table SQLite schema (`heavy_metal.db` plus CSV/Parquet mirrors), snapped all `88` coordinate-verified stations (`62` unique coordinates) onto HydroRIVERS v1.0 reaches in `EPSG:32645`, ran Mann-Whitney tests checking instrument-tier splits, checked values against crust baselines, and locked schema/row checks in Python `unittest` (`14/14` passing).
- **Summary Numbers (Data Summary & Validation):**
  - `503` primary rows (`250` bed sediment across `16` campaigns; `253` surface water across `11` trace-metal + `5` bulk campaigns) across `12` river systems and `7` metals (`As, Cd, Cr, Cu, Ni, Pb, Zn`), plus `23` censored water rows and `2` censored sediment rows flagged cleanly.
  - `88` georeferenced stations snapped with `456.1 m` mean offset (`355.4 m` median, `67.0% <= 500 m`, `96.6% <= 1,000 m`; only 3 wide tidal/braided stations `> 1,000 m`).
  - Table 3 confirms strong Flame-AAS vs. High-Sens splits (`p <= 0.0029` across all 5 tested metals), proving why the `Detection_Method` and `Water_Phase_Class` columns are essential for users.
- **Usage & Conclusion:** Researchers and government planners can query `heavy_metal.db` directly in Python or R (working code snippets are included in Section "Usage Notes") to run spatial modeling, exposure checks, or water compliance analysis without re-scraping PDFs. *(Note: Data in Brief forbids interpretive "conclusions" or promotional claims — it sticks strictly to describing the dataset and how to validate/use it.)*

---

### 1.4 Paper 5: Sediment Spatial ML (submit #4)
- **Title:** Industrial-Proximity-Aware River-Network Machine Learning, Meyer--Pebesma Area of Applicability, and Probabilistic Bed-Sediment Risk Across the Bengal Delta
- **Target journal:** *Journal of Hazardous Materials* (Elsevier)
- **Files:** [manuscripts/sediment_spatial_ml/main.tex](../manuscripts/sediment_spatial_ml/main.tex) (`main.pdf`, 16 pages) | [Cover letter](../manuscripts/sediment_spatial_ml/cover_letter_jhm.md)
- **Abstract (in short):** Many environmental ML papers use ordinary random train/test splits on clustered river data and extrapolate risk predictions onto every river in the country without checking if the model ever saw similar rivers during training. We benchmark `11` models across `410` dataset/regime combinations (`107` sediment rows vs. `84` surface-water rows as a negative test), explain predictions with TreeSHAP, block unreliable extrapolation using Meyer–Pebesma Area of Applicability (`AOA`) bounds, and run correlated `10,000`-step Monte Carlo ecological risk simulations only inside valid AOA reaches.
- **Research Questions / Goals:**
  1. How well do ML and geostatistical models predict river sediment metals when we stop coordinate and study leakage using 4 progressively harder splits (`CoordGrouped 5-fold`, `Leave-One-River-Out [LORO]`, `Leave-One-Study-Out [LOSO]`, and `Forward-Time`)?
  2. Why does primary surface water fail cross-basin ML transfer compared to bed sediment?
  3. Which river-network and industrial distance predictors actually drive sediment contamination (via TreeSHAP)?
  4. How much of Bangladesh's `55,668` river reaches actually lie inside empirical support (`AOA`), and how much does masking outside-AOA reaches change national risk estimates?
- **Our Contributions:** We avoid the fake high `R^2` caused by leaky random `k-fold` splits and show head-to-head why sediment supports limited spatial modeling while surface water breaks down across unseen basins. We implement canonical Meyer–Pebesma AOA properly (with cross-validation fold exclusion, linear TreeSHAP feature weights, and pairwise distance scaling) and use correlated (not independent) residual covariance in our `10,000`-run Monte Carlo risk simulation.
- **Methodology:** We projected all `55,668` HydroRIVERS reaches in Bangladesh into UTM Zone 45N (`EPSG:32645`), engineered `18` hydrological and distance-to-industrial-hub features (plus `3` season flags for water), tested `11` estimators (baselines, ElasticNet, SVR-RBF, Random Forest, XGBoost, LightGBM, default & Optuna-tuned CatBoost, ordinary kriging, CatBoost regression-kriging) across `6` sediment metals (`N = 107`, `37` unique coordinates) and `4` qualifying Core-4 water metals (`N = 84`, `23` coordinates; water Cu/Ni dropped for low sample count), computed TreeSHAP + Meyer–Pebesma `AOA` masks, and ran correlated `10,000`-draw Hakanson Risk Index (`RI`) simulations with an explicit `LORO` guardrail.
- **Results:**
  - **Bed sediment:** Under coordinate-grouped validation, Random Forest predicts Ni (`R^2_log = 0.6834`, `CCC = 0.8023`) and As (`0.6241`, `CCC = 0.7791`) well, with positive skill for Pb (`0.4348`, LightGBM), Cd (`0.3590`, CatBoost), and Cr (`0.0101`, RiverMean). Most importantly, sediment Ni still works on unseen rivers (`LORO = 0.3930`) and unseen papers (`LOSO = 0.4283`), and forward-time prediction (`>= 2016`) works on all six metals (`Ni 0.9171`, `As 0.8567`, `Cu 0.7509`, `Pb 0.4495`, `Cd 0.1704`, `Cr 0.1279`).
  - **Surface water fails cross-basin transfer:** Water grouped skill stays weak (`R^2_log <= 0.1804`), and tree models turn negative (`< 0`) across unseen rivers (`LORO`) and unseen papers (`LOSO`), proving national water ML risk maps are invalid with current academic data.
  - **Drivers & AOA Masking:** TreeSHAP points to UTM distances from industrial corridors (`dist_narayanganj_km`, `dist_dhaka_core_km`, `min_dist_industrial_km`) plus river discharge (`log_dis_av_cms`) as top sediment predictors. Canonical AOA shows `6`-metal sediment inference only holds on `14,781` of `55,668` reaches (`26.55%`), leaving `73.45%` out of domain (while water ML forecasting is suppressed completely despite `46.35%` predictor support because `LORO/LOSO` generalization fails).
  - **Monte Carlo Risk:** Inside valid sediment AOA bounds, correlated `10,000`-run simulation gives mean `RI = 465.52` (median `479.76`, `Pr(RI >= 600) = 0.3642`), whereas predicting blindly across the unmasked country inflates mean `RI` to `552.04` (`Pr(RI >= 600) = 0.4509`).
- **Conclusion:** Using leak-free validation, industrial corridor distances, and strict Meyer–Pebesma `AOA` bounds gives trustworthy bed-sediment hazard screening on `26.55%` of river reaches, blocks false national extrapolation across the remaining `73.45%`, and clearly shows why dissolved surface water needs wider DoE/BWDB monitoring before ML forecasting can work.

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
