# Author onboarding guide and pre-submission workflow

> [!IMPORTANT]
> **SUPERSEDED BY [PHASE_1_AUTHOR_TASKS.md](PHASE_1_AUTHOR_TASKS.md) for current tasks.** Sample counts and ML numbers below (`503`, `211`, `88`, `26` campaigns, `Ni 0.3865–0.4283`) reflect pre-audit commit `6975e38` before source verification at `3664121` (`495` rows, `25` contributing reports, `203` station IDs, `92` matched / `73` coords; `Ni` collapsed to `-0.679` RF / `-0.095` CatBoost; composite risk suppressed). Use [PHASE_1_AUTHOR_TASKS.md](PHASE_1_AUTHOR_TASKS.md) for all author assignments.

Repo: `ShMazumder/heavy-metal` (work branch for review: tag `v0.9-pre-audit` before edits)

Welcome to the project. Before we finalize numbers or proofread text, we need to fix two things at once:
1. You (Authors 2, 3, and 4) run an **independent upstream check** on the original papers, excluded records, and local Bangladesh reports right now.
2. Author 1 updates the statistics and spatial-ML code using a locked analysis plan.

Once your data audit finishes, we freeze the raw tables, re-run the scripts **once** so every manuscript macro updates automatically, and **only then** start line-by-line proofreading. Doing it in that order stops us from proofreading numbers that are about to change.

---

## 1. What is in this project (3 active papers + dataset)

After reviewing overlap risk, we consolidated the old 4-paper setup into **3 non-overlapping submissions** plus the public Zenodo dataset. Please **do not** open or edit anything inside `archive/manuscripts/` (`surface_water_synthesis`, `paper_1_stoten`, `paper_6_soil_crop_bioaccumulation`, `conference_1_igarss`, `conference_2_water`). None of those archived drafts were ever submitted or posted as preprints, and they stay retired.

1. **Flagship Paper (Merged Review & Statutory Synthesis)**
   - **Target journal:** *Environmental Research* (Elsevier, Subscription `$0` APC option). Sequential fallback if desk-rejected: *Environmental Pollution*.
   - **Files:** [systematic_evidence_map/main.tex](../manuscripts/systematic_evidence_map/main.tex) (`main.pdf`, 19 pages) + [supplement.tex](../manuscripts/systematic_evidence_map/supplement.tex) (`supplement.pdf`, 1 page) + [Cover letter](../manuscripts/systematic_evidence_map/cover_letter_env_res.md)
   - **Core question:** What can the published 2010–2025 river metal record actually support? Covers our PRISMA 2020 / ROSES 8-domain audit (`28` studies -> `26` unique campaigns, `503` assays), descriptive Flame-AAS vs. high-sensitivity lab limits, filtered `0.45 µm` water compliance (`90.7%` WHO Pb exceedance) under **both** ECR 2023 Drinking Water and ECR 2023 Inland Surface Water (`Schedule 2 Ka-1`: `90.2%` Cr, `51.9%` Pb), `Tier 1 (49)` vs. `Tier 2 (39)` snapping offsets, unrounded HydroRIVERS coverage sensitivity (`5, 10, 25, 50 km`: `16.9%` water / `23.8%` combined at `25 km`), MacDonald consensus `TEC/PEC` sediment guidelines (with `Fe` normalization on `n = 35` as sensitivity only and `Al = 0/250` flagged as a gap), and the `HPI` `1/S_i^2` math check moved to Supplement.

2. **Paper 4: Geospatial Data Descriptor**
   - **Target journal:** *Data in Brief* (Elsevier). Note: *Data in Brief* is a **100% Open Access** journal, **not** a `$0` subscription journal. Because **all four authors hold Bangladeshi affiliations**, Bangladesh qualifies under Elsevier's **Research4Life Group A** full APC waiver policy (verified on Elsevier's post-acceptance waiver terms and journal scope page before upload).
   - **Files:** [geospatial_data_descriptor/main.tex](../manuscripts/geospatial_data_descriptor/main.tex) (`main.pdf`, 9 pages — ready to copy into Elsevier's mandatory *Data in Brief* Word template with `Specifications Table`, `Value of the Data`, `Data Description`, `Experimental Design`, and `Limitations`) + [Cover letter](../manuscripts/geospatial_data_descriptor/cover_letter_data_in_brief.md)
   - **Dataset zip:** `manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip` ([.zenodo.json](../.zenodo.json)).

3. **Paper 5: Spatial ML Generalization Limits**
   - **Target journal:** *Journal of Hazardous Materials* (Elsevier, Subscription `$0` APC option). Sequential fallback: *Journal of Environmental Management*.
   - **Files:** [sediment_spatial_ml/main.tex](../manuscripts/sediment_spatial_ml/main.tex) (`main.pdf`, 13 pages) + [Cover letter](../manuscripts/sediment_spatial_ml/cover_letter_jhm.md) (rules locked in [paper5_analysis_plan.md](audits/paper5_analysis_plan.md)).
   - **Core question:** What can `107` published sediment rows (`37` coordinates) and `84` surface-water rows (`23` coordinates) generalize across Bangladesh's `55,668` HydroRIVERS reaches under strict **spatial-distance block CV (`10, 25, 50 km`)**, `LORO`, `LOSO`, and disjoint-only temporal tests? Shows only sediment `Ni` transfers across all blocks (`0.3865`–`0.4283`), while As/Pb/Cd collapse below zero and 6-metal `Hakanson RI` Monte Carlo extrapolation is suppressed (`1/6` LORO-positive metals).

---

## 2. Flowchart (Audit first, rerun once, proofread last)

```mermaid
flowchart TD
    S0["1. Upstream Data Audit (NOW) + Code & Test Fixes in Parallel"] --> S1A
    S0 --> S1B
    S0 --> S1C
    S0 --> S1D

    S1A["2A. 20% stratified PDF spot-check (P01-P28) + log"] --> S2["3. Freeze raw tables & exclusions"]
    S1B["2B. Dual screening kappa (1,420 slice) + dual 8-domain CEE kappa (all 28)"] --> S2
    S1C["2C. Targeted BanglaJOL / DoE / BWDB local search pass"] --> S2
    S1D["2D. Author 1 merges statistical & ML pipeline fixes + tests"] --> S2

    S2 --> S3["4. Re-run all scripts ONCE + auto-generate LaTeX macros + merge Flagship"]
    S3 --> S4["5. Author 3 or 4 clean-room clone rerun + full proofreading & BibTeX check"]
    S4 --> S5["6. Fill 4 real author blocks, ICMJE/CRediT, AI disclosure & Zenodo Sandbox test"]
    S5 --> S6["7. Mint reserved Zenodo DOI (v1.0.0) -> make bundles & make test"]

    S6 --> J1["8A. Flagship -> Env. Research ($0 Sub)"]
    J1 --> J2["8B. Paper 4 -> Data in Brief Word (Group A waiver)"]
    J2 --> J3["8C. Paper 5 -> J. Hazardous Materials ($0 Sub)"]
```

---

## 3. Step-by-step guide

### Step 1 & 2A: 20% stratified PDF spot-check (starts immediately)
Right now only one person extracted numbers from `P01.pdf` through `P28.pdf`. Before freezing the data:
- Draw a **stratified 20% sample of rows (~100 rows across `water_data.csv` and `sediment_data.csv`)** covering both matrices, early (`<=2015`) and recent (`>=2016`) papers, plus all `P10`, `P17`, `P06`, `P21`, and `P25` override/duplicate cases.
- Log every checked value in a shared discrepancy table (`Row_ID`, `Field`, `PDF_Value`, `DB_Value`, `Match?`).
- **Rule:** Tolerance for silent numerical mismatches is `0%`. Any transcription error found triggers fixing `data/raw/` and auditing that entire source paper; final verified extraction accuracy will be reported in Paper 4 and the Flagship Supplement.

### Step 2B: Dual-reviewer PRISMA screening and quality kappa (starts immediately)
Both systematic review steps need a documented second reviewer, not just quality scoring:
- **Screening kappa:** Author 2 independently screens a stratified random slice (e.g., `150` of the `1,420` bibliographic candidates + all `74` full-text eligibility papers) blinded to Author 1's labels.
- **CEE 8-domain kappa:** Author 2 independently scores **all `28` included studies** across the 8 CEE quality domains without looking at [study_extraction_evidence.csv](../data/processed/study_extraction_evidence.csv) first.
- **Adjudication rule:** Compute Cohen's $\kappa$ with 95% CI for both screening and appraisal. For any domain or study with disagreement (or if overall $\kappa < 0.70$), hold a consensus meeting with Author 3 as tie-breaker, re-calibrate rules, and re-score before freezing.

### Step 2C: Local / BanglaJOL / government report pass (starts immediately)
Because our search targeted WoS, Scopus, PubMed, and Google Scholar, calling unrepresented river reaches "unmonitored nationally" is misleading if local reports exist. Run a quick targeted check of **BanglaJOL journals**, **Department of Environment (DoE)** river water quality reports, and **BWDB** bulletins so we either log what those sources contain or write truthfully: *"unreported in indexed English-language peer-reviewed studies (and unavailable in public disaggregated DoE/BWDB datasets)"*.

### Step 2D: Code, statistical, and test fixes (in parallel by Author 1)
- Add regression tests first, then fix unrounded `5/10/25/50 km` coverage, split `49` Tier 1 GPS vs. `39` Tier 2 coarse proxy offsets inside the `88` snapped sites, add **ECR 2023 Inland Surface Water (`Schedule 2 Ka-1`)** classes, drop inferential `p`-values on `K_Exposed = 3` GEE rows, switch Paper 5 to pre-specified spatial-distance blocks (`10, 25, 50 km`), remove overlapping stations/`P05` from `ForwardTime`, and suppress 6-metal `Hakanson RI` unless all component metals transfer out-of-basin.

### Step 3 & 4: Freeze data, re-run scripts once, merge Flagship, and clean-room check
- Freeze `data/raw/` under a tagged review release (e.g. `v0.9-audit-frozen`). All edits go through pull requests or a single issue checklist instead of email fragments.
- Author 1 runs the pipelines **once** to refresh CSVs, figures, and auto-generated LaTeX macros for **all** manuscripts.
- **Independent clean-room reproduction:** Author 3 or Author 4 clones the tagged release onto a separate computer (or clean virtualenv from `requirements.txt`), runs the reproduction scripts from scratch, and confirms identical hashes/results (because `make test` checks schema invariants, not scientific logic).

### Step 5: Proofreading, references, and journal rules (only after Step 4 locks numbers)
- Check consistent spelling throughout each manuscript (Elsevier allows consistent American or British English, not a mix).
- Verify units (`mg/L`, `mg/kg`, `0.45 µm`), Elsevier Highlights (`3–5` bullets, strictly `<= 85` characters including spaces), all `.bib` entries/DOIs, and *Data in Brief* mandatory Word template + neutral wording rules.

### Step 6: Governance, AI-assistance disclosure, and Zenodo Sandbox
Fill in Section 5 with verified details for all **4** Bangladeshi co-authors:
- Exact ICMJE qualification confirmation (who meets all 4 ICMJE authorship criteria vs. Acknowledgments), CRediT roles, ORCID iDs, and author order.
- **Elsevier Generative AI & AI-Assisted Technologies Statement:** Every manuscript needs the accurate disclosure describing how AI tools were used for coding checks, proofreading, or editing and confirming full human author verification and responsibility.
- Test the dataset upload first on **`sandbox.zenodo.org`** using [.zenodo.json](../.zenodo.json), reserve a real DOI on live Zenodo before clicking publish, and prepare for versioned updates (`v1.0.0` -> `v1.1.0`) if peer reviewers request dataset revisions.

### Step 7: Submit sequentially with fallback ladder
1. **Flagship Merged Paper:** *Environmental Research* (`$0` Subscription) -> fallback: *Environmental Pollution* -> *Journal of Environmental Management*.
2. **Paper 4:** *Data in Brief* (mandatory Word template + Research4Life Group A `$0` waiver check, *only after checking the "What data are suitable" & waiver terms with all 4 Bangladeshi affiliations*).
3. **Paper 5:** *Journal of Hazardous Materials* (`$0` Subscription) -> fallback: *Journal of Environmental Management* -> *Ecological Indicators*.

---

## 4. Balanced 4-author task split

| Author | Stage A (Upstream — starts NOW) | Stage B (After data freeze & rerun) | Deliverables back via PR / Checklist |
|---|---|---|---|
| **Author 1** *(Code & Pipeline Lead / Corresponding Author)* | Lock [paper5_analysis_plan.md](audits/paper5_analysis_plan.md); implement regression tests + statistical/ML pipeline fixes; prepare Flagship merge & *Data in Brief* Word conversion | Re-run pipelines once; auto-generate macros; run Zenodo Sandbox test -> reserve & mint live DOI; upload to Elsevier portals (`$0` Sub / Group A waiver) | Atomic commits + passing tests; merged `.tex`; final PDFs; live Zenodo DOI |
| **Author 2** *(Systematic Review Co-Lead)* | **Dual PRISMA screening kappa** (`150/1,420` + `74` full-texts) **& dual 8-domain CEE kappa** across all `28` papers (`P01`–`P28`), blinded before comparing to [study_extraction_evidence.csv](../data/processed/study_extraction_evidence.csv) | Proofread merged Flagship paper (screening/methods/CEE sections, PRISMA counts, BibTeX & Highlights `<= 85` chars) | Screening & CEE scoring sheet; calculated $\kappa$ + 95% CI; Flagship prose/BibTeX PR |
| **Author 3** *(Water, Regulation & Reproducibility Checker)* | **20% stratified PDF spot-check (water subset + `P01`–`P15`)** + **BanglaJOL / DoE / BWDB local literature pass** | **Clean-room reproduction** on fresh clone; verify Flagship water compliance tables (WHO, FAO, ECR 1997, ECR 2023 Drinking + Inland Surface Water) & proofread Results/Discussion | Spot-check discrepancy log; local-literature summary sheet; clean-room verification note; Flagship water check |
| **Author 4** *(Sediment, Spatial ML & Data Paper Checker)* | **20% stratified PDF spot-check (sediment subset + `P16`–`P28`, GPS coordinates & `P21/P25` duplicates)** | Proofread & validate **Paper 5** (*JHM*: `SpatialBlock`, `LORO/LOSO`, AOA & reframed conclusions) + check **Paper 4** (*Data in Brief* Word template Specifications Table, Value of the Data, neutrality) | `P16`–`P28` discrepancy log; Paper 5 & Paper 4 proofreading PR |

---

## 5. Author governance & sign-off sheet

| Slot | Full name | Bangladeshi affiliation (Dept, University, City, Postcode) | Institutional email | ORCID iD | ICMJE met? | CRediT roles | COI / Funding | Upstream done (`[ ]`) | Proofread done (`[ ]`) |
|---|---|---|---|---|---|---|---|---|---|
| **Author 1** | | | | | `[ ]` | | | `[ ]` | `[ ]` |
| **Author 2** | | | | | `[ ]` | | | `[ ]` | `[ ]` |
| **Author 3** | | | | | `[ ]` | | | `[ ]` | `[ ]` |
| **Author 4** | | | | | `[ ]` | | | `[ ]` | `[ ]` |

### Required Declarations Before Portal Upload
- **Confirmed author order:**
  - Flagship (*Environmental Research*): `1. _____, 2. _____, 3. _____, 4. _____` (Corresponding: `_____`)
  - Paper 4 (*Data in Brief*): `1. _____, 2. _____, 3. _____, 4. _____` (Corresponding: `_____`)
  - Paper 5 (*J. Hazardous Materials*): `1. _____, 2. _____, 3. _____, 4. _____` (Corresponding: `_____`)
- **Elsevier Generative AI disclosure wording approved by all 4 authors:** `[ ]`
- **Prior archive submission check:** Confirmed `archive/manuscripts/` (`paper_1_stoten`, `paper_6`, `conference_1`, `conference_2`) were **never submitted, rejected, presented, or posted as preprints**: `[x]`
