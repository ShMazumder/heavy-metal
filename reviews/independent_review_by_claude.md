Cu has the same collapse (4 rivers, identical −0.249 across blocks and LORO), but the paper only discloses it for Ni. I'll look at the figures next.

One last integrity check: whether the quarantined studies (P14, P21, P25) leaked into the ML modeling tables.

# Audit of `ShMazumder/heavy-metal` at commit `3664121`

**Verdict: HOLD, agreeing with the repo's own status.** The data pipeline is internally consistent and the headline numbers reproduce. Three problems are more serious than anything the earlier comments listed. One of them is new and concerns Paper 5's "national" domain.

## What I did

- Cloned the repo and ran all 18 tests, which pass, after installing the missing dependencies.
- Recomputed the key statistics directly from `data/processed/` and `data/results/`.
- Inspected the fold manifests, the national reach tables, the shipped ZIPs and checksums, the DOCX, and two figures.
- I did not rebuild the LaTeX or rerun the CatBoost/XGBoost pipelines.
- I did not check the source PDFs against the tables, so the 2,370-value crosswalk is only as good as the extraction it compares against.

## What holds up

- The 253 water and 242 sediment rows total 495, and per-study counts match `studies.csv` exactly.
- There are no zero or negative concentrations, no duplicate observation IDs, and no orphaned station IDs.
- `_mg_L` and `_ug_L` columns agree for all 10 metals, with 0 mismatches.
- Lead exceeded 0.010 mg/L in 117 of 133 records (88.0%), and equal study weighting gives 74.4%. Both reproduce.
- The quarantined studies P14, P21 and P25 are absent from the ML modeling tables.
- The 4 ZIP checksums pass, and the held-prediction row count (53,168) matches.

## High severity

**1. Paper 5's "national" network is only 43% Bangladesh (new).**
- The 55,668 "national" reaches come from a bounding-box clip. Only 23,828 reaches (54,701 of 132,513 km) fall inside the Bangladesh boundary. The rest are in India.
- The reported AOA coverage of 23.7% is therefore computed over a mixed domain. Inside Bangladesh it is **48.3%**, and per-metal shares rise similarly (Ni 63% to 87%).
- The flagship paper correctly masks its network to Bangladesh (2,224 reaches), so the two papers define "national network" differently.
- The descriptor labels the same bounding-box clip "Clipped national HydroRIVERS".
- `data/raw/bangladesh_boundary.geojson` already exists. The fix is to mask, recompute, and redraw `fig_aoa_coverage.png` and `fig1_spatial_coverage.png`.

**2. Ni and Cu validation regimes collapse to one design.**
- For sediment Ni (5 rivers) and Cu (4 rivers), the fold partitions for 10, 25 and 50 km blocking are identical to leave-one-river-out. I verified this on `fold_manifest.csv`.
- This answers the question I raised earlier. It isn't a bug, but it is a degenerate design.
- Paper 5 discloses it for Ni ("the number of distinct partitions across three radii was 1"). It does not disclose it for Cu, whose table rows show identical values (−0.422 and −0.249) with no note.
- The predictors include distances to seven hand-picked industrial hubs. That is why the AOA map shows concentric rings around Dhaka. The rings are an artifact of the feature geometry, not a property of the rivers.

**3. The lead headline needs a range.**
- 88.0% uses detected values only. The repo's own censoring sweep gives **79.6–81.0%** when the 14 censored Pb rows stay in the denominator.
- Six of those 14 rows (P11) have no LOD, and P02's LOD (0.02) is above the guideline, so they cannot be classified.
- The Methods disclose the denominator, but the abstract gives 117/133 as a bare ratio.
- The result is robust to dropping P02, P04 and P08: 83.5–86.7%.
- Those three studies report water medians 20 to 200 times higher than P20 and P27 (for example, Ni ≈ 1 mg/L at P04). They contribute 42 of the 117 exceedances, so they should be first in line for second-extractor verification.

## Medium severity

- **Wrong Word template.** `main.docx` uses Scientific Data headings (Background & Summary, Methods, Data Records, Technical Validation…), not Data in Brief's required sections.
- **Wrong P08 claim.** `main.tex` line 71 says "P08_S1 through S5 recycled across five rivers". `stations.csv` has only `S1` for P08 across five rivers.
- **Fig. 3.**
  - Panel A's title says "Industrial Dhaka Corridor", but Karnaphuli leads.
  - It prints "1 studies".
  - Panel B's x-labels collide.
  - The red callout (78% unreported) is the all-literature figure, not the 14.1% water figure the paper headlines.
- **Stale ROSES framing.** The caption at `main.tex` line 148 and the title of `fig2` still say "CEE / ROSES".
- **Orphaned PRISMA figures.** `fig1_prisma.png`, `fig1_prisma_roses.png` and `fig_prisma_2020_flow_diagram.png` are still generated or kept.
- **Hardcoded study window.** `StudyWindowYears = '2010--2024'` is hardcoded in `reproduce.py` and propagated into `results_macros.tex`.
- **Unfiltered sediment-only count.** `run_meta_regression.py` line 95 counts sediment-only studies without filtering on `Primary_Campaign_Included`. I confirmed the code but did not open the JSON output.
- **Missing environment pins.** `environment.yml` omits statsmodels, PyKrige, optuna, openpyxl, pypdf, fastparquet, PyYAML and pillow. This is why a fresh environment fails one test module.
- **Packaging and build scripts.**
  - `package_submissions.sh` zips a nonexistent `sediment_spatial_ml/main.docx`.
  - The ML `build.sh` still uses `bibtex main || true`.
  - The flagship `build.sh` skips `supplement.tex`.
  - The descriptor `build.sh` skips the docx.
- **Legacy tables.** `sediment_features_hydro.csv` (289 rows) and `water_features_hydro.csv` (268 rows) still contain P14, P25 and P21. They are not used by the ML tables, but they are traps.

## Hygiene and risk

- **Screening table.** `prisma_screening_records.csv` holds round-number "Retrospective_Audit_Estimate" values (580, 610, 110, 120), hardcoded in the ETL script. They are labeled honestly, but the table name implies a real log, and the file ships in the Zenodo deposit.
- **Third-party PDFs.** 37 publisher PDFs (97 MB under `literature/`) sit in a public repo whose LICENSE and Zenodo record state MIT and CC-BY-4.0. Third-party PDFs and third-party-derived tables need a rights decision before release.
- **Weak test guard.** `test_no_stale_claims_*` passes while stale pre-review counts remain in 6+ docs (503, 26 campaigns, `Ni 0.3865–0.4283`, and others). The tests don't cover this.

## Corrections to the earlier comments

- **Paper 5's Ni conclusion.** It was called "stale" and contradictory. It is really vague: "the exploratory nickel pattern merits a prospective test" doesn't say which pattern. The abstract's story, that Ni performance depends on the validation unit, is consistent. I'd rewrite the sentence, but it isn't a factual error.
- **Missed by all three comments:** the unmasked national domain (finding 1), the Cu degeneracy (finding 2), and the censored-denominator range (finding 3).
- **Not re-verified by me, taken from the comments:** the RQ3 and Methods promises missing from Results, the water Cd minimum rounded to 0.0000, hardcoded `N (k)` values in `tab:exceedance`, and the Underfull hbox warnings.

## Suggested order of work

1. Mask Paper 5's reach domain to Bangladesh, recompute AOA, and redraw both maps.
2. Collapse or footnote the duplicate Ni and Cu regimes, and drop or justify the hotspot-distance features.
3. Report lead as a range (about 80–88%) in the abstract, and send P02, P04 and P08 for blind re-extraction first.
4. Fix the descriptor text and template, and the fig3 and fig2 defects.
5. Fix `environment.yml`, the packaging and build scripts, and the stale docs. Add a test that greps docs for retired counts.
6. Decide on the literature PDFs and licensing before any public release.

I can draft any of these as patches, starting with the boundary-mask fix for items 1 and 4.