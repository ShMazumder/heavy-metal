# **Heavy-metal repository audit**

I was able to access the public repository through GitHub, despite the earlier cloning failure. I’m auditing the **current&#x20;**`main`**&#x20;branch**, not just the README.

**Initial finding:** this is a substantial scientific data and reproducibility project about heavy metals in Bangladeshi rivers—not a conventional software application. It contains a harmonized research database, source-paper extraction and correction workflows, geospatial processing, statistical synthesis, machine-learning validation, manuscripts, and publication/release tooling.

The README itself warns that this is a *local review edition*, that the original screening exports were unavailable, and that the release conditions must be checked before using or depositing the data. Those caveats are central to the audit. [Repository](https://github.com/ShMazumder/heavy-metal?utm_source=chatgpt.com) · [README](https://github.com/ShMazumder/heavy-metal/blob/main/README.md?utm_source=chatgpt.com)

## **1. Overall verdict**

**Repository condition**

Not release-ready

**Scientific value:** Promising, with substantial source reconciliation and methodological improvements.

**Data integrity:** Significantly improved, but independent source verification remains incomplete.

**Statistical reliability:** Several good safeguards are present; one important prediction-calibration issue needs attention.

**Reproducibility:** Documented and partially validated, but environment inconsistencies and missing independent build verification remain.

**Publication readiness:** Author review only. Journal submission and public data release should remain on hold.

The most important distinction is that the repository appears to have made a serious effort to correct earlier scientific problems. However, its own latest release documentation explicitly says that independent source adjudication, benchmark verification, author details, redistribution permissions, and an archival identifier remain outstanding.

I agree with that conservative release decision.

**Revision examined:** `main`, commit `3664121ec741b136e1fdbf7f6274eeb266712a69`, dated December 18, 2026. The commit is unsigned. [Commit details](https://github.com/ShMazumder/heavy-metal/commit/3664121ec741b136e1fdbf7f6274eeb266712a69?utm_source=chatgpt.com).

## **2. What the repository actually contains**

The project is organized around three active research outputs.

| Component                  | Purpose                                                                                                | Main assessment                                                    |
| -------------------------- | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------ |
| Evidence synthesis         | Compare published water and sediment measurements, preparation methods, weighting and spatial coverage | Valuable, but cannot claim exhaustive systematic-review coverage   |
| Geospatial data descriptor | Reconcile reported concentrations, study metadata and station locations                                | Strongest foundation for a reusable research asset                 |
| Spatial ML validation      | Test how well models transfer across coordinates, rivers, studies and years                            | Interesting methodological contribution, but limited training data |

### **Architecture**

**Raw evidence**

Excel workbook, 28 primary research PDFs, supplementary material, audited station coordinates, study metadata and HydroRIVERS.

**Normalization and ETL**

`src/database/normalize_database_and_spatial_identities.py`

**Processed research database**

SQLite, CSV and Parquet; harmonized measurements, station identities, censoring and geospatial relationships.

**Synthesis**

Statistical and evidence analysis

**Geospatial**

Station matching and network coverage

**ML validation**

Spatial transfer and applicability

**Research outputs**

Manuscripts, supplementary materials, figures, submission archives and proposed dataset deposit.

This separation is sensible. The project has moved beyond a collection of disconnected notebooks into a more coherent research pipeline.

### **Main technologies**

- Python, NumPy, pandas and SciPy
- GeoPandas, Shapely and PyProj
- SQLite and Parquet
- CatBoost, XGBoost, LightGBM and scikit-learn
- SHAP and spatial statistical methods
- LaTeX, BibTeX and Pandoc
- Bash packaging and validation scripts

## **3. Data integrity and scientific provenance**

Substantial improvement

This is one of the project's strongest areas.

### **Current dataset reconciliation**

According to the current README and release notes:

| Metric                                      | Current value |
| ------------------------------------------- | ------------- |
| Original workbook records                   | 557           |
| Retained records                            | 495           |
| Water records                               | 253           |
| Sediment records                            | 242           |
| Articles in the corpus                      | 28            |
| Contributing reports                        | 25            |
| Station identifiers                         | 203           |
| Coordinate-bearing identifiers              | 92            |
| Distinct coordinate pairs                   | 73            |
| Unresolved station identifiers              | 111           |
| Quantified metal fields in source crosswalk | 2,370         |

The 495 retained records result from removing 42 within-report repeats and 20 cross-report overlaps.

An important distinction: a station identifier, a coordinate pair, a physical sampling site and an independent observation are not necessarily the same thing. The current documentation generally recognizes this, which is good scientific practice.

### **Corrections worth recognizing**

The current normalization code contains explicit corrections for several problematic source records:

| Study              | Correction                                                                                  |
| ------------------ | ------------------------------------------------------------------------------------------- |
| P02                | Below-detection-limit values represented as censored, rather than ordinary concentrations   |
| P06                | Corrected water-table unit and column interpretation                                        |
| P10                | Repaired cadmium values that had been confused with chromium                                |
| P17                | Separated DTPA-extractable metals from acid-digested concentrations                         |
| P27                | Withheld questionable coordinates and retained uncertainty about the reported sediment unit |
| P14, P18, P20, P24 | Removed suspected repeated or cloned records                                                |

These corrections are documented in the current [release notes](https://github.com/ShMazumder/heavy-metal/blob/main/docs/audits/RELEASE_NOTES.md?utm_source=chatgpt.com) and implemented in the ETL.

### **Remaining data concerns**

**Finding 1 — Independent extraction is still required.**

The repository reports 2,370 quantified fields in its source crosswalk. This is useful, but its documentation acknowledges that some transcriptions also feed the ETL itself.

That creates a circular-verification risk: agreement between a processed dataset and a transcription does not independently establish that the transcription accurately represents the original paper.

The solution is a second extractor who independently records:

- Source page, table and row.
- Original concentration and unit.
- Converted concentration and unit.
- Analytical fraction and digestion method.
- Detection limit and censoring status.
- Station coordinates and precision.
- Disagreement and adjudication decisions.

I would prioritize P02, P06, P08, P13/P14, P17, P19, P22 and P27, consistent with the current review status.

**Finding 2 — P14 exclusion remains provisional.**

The eight P14 sediment means are excluded because they appear to overlap with P13 surveys. The project retains the exclusion records, which is good.

However, matching sampling periods, sites and seasonal averages do not conclusively establish duplicate observations. This decision needs independent examination of the original papers.

The dataset should retain a sensitivity analysis showing results both with and without those eight observations.

**Finding 3 — Some scientific fields remain uncertain.**

The release notes explicitly identify uncertainty concerning:

- P27's sediment unit.
- P27's station coordinates.
- Reported zeros that may represent rounding.
- Ancillary physicochemical measurements.
- Some analytical methods and source metadata.
- Non-detect interpretation.

These should not be presented as equally verified to the 2,370 reconciled numerical fields.

**My assessment:** The dataset is much more defensible than an ordinary manually assembled spreadsheet, but it is not yet independently validated.

## **4. Database and ETL audit**

Good architecture

The normalization script is a major improvement.

The earlier architecture apparently suffered from circular reads of processed files. The current version describes a raw-to-processed workflow that uses immutable raw inputs rather than relying on previously generated outputs.

Its responsibilities include:

1. Reading the original workbook and audited metadata.
2. Normalizing study and station identifiers.
3. Harmonizing numerical fields.
4. Preserving censored observations and detection limits.
5. Applying documented PDF-based corrections.
6. Removing within-study duplicates.
7. Quarantining suspected cross-study duplicates.
8. Projecting coordinates into UTM Zone 45N.
9. Matching stations to HydroRIVERS.
10. Exporting CSV, SQLite and Parquet representations.

The release validator also checks:

- SHA-256 hashes of raw inputs.
- SQLite integrity.
- Foreign-key consistency.
- Agreement between CSV, Parquet and SQLite.
- Source crosswalk consistency.
- Held-out prediction membership.

This is a good foundation for a research-grade data pipeline.

### **Improvements still needed**

I would introduce a formal data dictionary containing, for every field:

- Definition.
- Data type.
- Unit.
- Source.
- Transformation.
- Missing-value semantics.
- Censoring semantics.
- Whether the field is measured, derived or inferred.

I would also make each correction a structured record containing the original value, corrected value, source citation, reason, author and reviewer.

That would make future corrections much easier to audit.

## **5. Geospatial analysis**

Promising implementation

The project uses HydroSHEDS HydroRIVERS and metric coordinate processing rather than relying exclusively on simple latitude/longitude distance calculations.

The use of EPSG:32645 for spatial snapping is appropriate for much of Bangladesh.

The repository also distinguishes reported coordinates from proxy coordinates, which is essential.

### **Important limitations**

**Coordinate precision is not physical-location certainty.**

A coordinate can be mathematically precise while still representing a river reach midpoint, a district centroid or a generalized location.

The distinction between 64 reported GPS positions and 28 proxy positions must remain visible in every spatial analysis.

**Euclidean snapping is not hydrological connectivity.**

A nearby river segment is not necessarily the correct river channel. In a braided delta, an observation can be closer to the wrong channel.

The project should validate:

- Cross-channel snapping.
- River reach direction.
- Tributary versus mainstem assignment.
- Distance to the intended sampling location.
- Ambiguous stations with multiple plausible reaches.

**HydroRIVERS is not a chemical transport model.**

Network topology can help characterize monitoring coverage. It does not establish contaminant transport, dilution, source attribution or exposure.

The manuscripts should continue to distinguish geographical coverage from environmental risk.

## **6. Machine-learning audit**

Important methodological work remains

The ML component is technically ambitious.

It includes:

- Coordinate-grouped cross-validation.
- Spatial-distance block validation.
- Leave-one-river-out validation.
- Leave-one-study-out validation.
- Disjoint forward-time validation.
- CatBoost and other model families.
- Ordinary and regression kriging.
- TreeSHAP.
- Area of Applicability calculations.
- A guard against unsupported national risk projections.

These are much more appropriate than ordinary random train/test splitting for spatial environmental data.

### **Positive findings**

**A. Spatial validation is taken seriously.**

The code uses DBSCAN-derived spatial groups and tests several separation distances. It also includes river- and study-level holdouts.

**B. Forward-time validation attempts to prevent leakage.**

The helper `filter_disjoint_forward_time_indices()` excludes test observations that share station, coordinate or study identities with training observations.

This is an important safeguard.

**C. AOA implementation is substantially improved.**

`src/features/metrics.py` implements:

- Standardized predictors.
- Linear feature-importance weighting.
- All-pairwise training-distance normalization.
- Cross-validation-fold exclusion.
- An upper-whisker applicability threshold.

This is a much more defensible approach than treating every prediction across the country as equally reliable.

**D. The risk-projection guard is appropriate.**

The model requires positive held-river performance across the six component metals before allowing the composite sediment-risk calculation.

The current results do not satisfy that requirement. The national composite risk projection is therefore suppressed.

That is the correct scientific decision.

### **Important finding 1 — Duan smearing uses in-sample residuals**

High priority

In `src/studies/sediment_spatial_ml/train_and_benchmark.py`, the code fits each estimator on the training fold and then calculates its smearing factor using:

```
model.fit(X_tr, y_tr_log)tr_hat = model.predict(X_tr)
```

The smearing factor is therefore calculated from predictions on the same observations used to fit the model.

This is problematic because fitted residuals are generally smaller than genuinely out-of-sample residuals.

Consequences include:

- Underestimation of residual variability.
- Biased back-transformation from log to native concentrations.
- Potential distortion of native-scale MAE, RMSE, bias and R².
- Unreliable comparison of models whose in-sample fitting behavior differs.

**Recommended fix:** Calculate smearing using inner cross-validated predictions generated entirely within the outer training fold. Alternatively, reserve a calibration subset inside that training fold.

Apply the same principle to the `FoldMean` and `RiverMean` baselines.

The current approach is not necessarily invalid for log-scale evaluation, but it weakens the native-scale performance claims.

### **Important finding 2 — Small sample sizes limit transferability claims**

The current model analysis has limited observations and coordinate diversity.

A model that performs well under coordinate-grouped validation may perform poorly when asked to predict an entirely different river.

The project's own review status reports that only chromium passed the positive held-river CatBoost criterion among the relevant sediment metals.

This is a useful negative finding, but it means the work should be framed as a transferability diagnostic, not a validated national prediction system.

### **Important finding 3 — Repeated spatial partitions are not independent experiments**

The 10 km, 25 km and 50 km partitions are alternative ways of separating the same underlying dataset.

They are useful sensitivity tests, but should not be treated as three independent confirmations of model performance.

### **Important finding 4 — Feature importance is not causality**

TreeSHAP can help describe the fitted model's behavior.

It does not demonstrate that a feature causes higher metal concentrations or identifies the actual pollution source.

The manuscripts should avoid causal interpretations unless independently supported by environmental evidence.

## **7. Statistical synthesis and research design**

This is where I would concentrate the next major scientific review.

### **The systematic-review limitation**

The project currently has 28 articles, but its original database search logs and record-level screening decisions were unavailable.

Its own README explicitly says the project now uses a fixed corpus.

That means it can support a carefully described evidence synthesis of selected literature, but cannot establish that it exhaustively identified all eligible research.

**Recommendation:** Either rerun the systematic search with archived queries, dates, exports, deduplication and independent screening, or consistently describe the work as a fixed-corpus evidence assessment.

Do not present reconstructed PRISMA flow estimates as verified screening records.

### **Benchmark interpretation**

The repository compares river-water measurements with WHO and Bangladesh standards.

This can be useful as a screening exercise, but a drinking-water guideline is not automatically an environmental surface-water compliance standard.

The authors must establish:

- Intended water use.
- Applicable regulatory schedule.
- Relevant chemical species.
- Analytical fraction.
- Units.
- Sampling and digestion methods.

The current review status correctly identifies benchmark source-page verification as outstanding.

### **Statistical dependence**

The same research reports may contribute multiple stations, metals, seasons and measurements.

Treating all these observations as independent can exaggerate the apparent amount of evidence.

Study-level weighting, clustered uncertainty estimates and sensitivity analysis are therefore essential.

The current finding that the record-weighted lead exceedance percentage changes from 88.0% to 74.4% under equal report weighting illustrates why this matters.

The manuscript must emphasize that neither estimate establishes national prevalence.

## **8. Code quality, dependencies and reproducibility**

Needs engineering cleanup

The repository has a sensible source layout, automated checks and a Makefile.

However, I found several practical reproducibility issues.

### **Finding 1 — Conflicting Python environments**

The README instructs users to use Python 3.12.

The `environment.yml` specifies Python 3.10.

The two dependency approaches also differ substantially.

The Conda environment omits several packages needed by the current pipeline, including packages used for Parquet processing, PDF extraction, statistical analysis and model tuning.

This means that simply following `conda env create -f environment.yml` is not a reliable way to reproduce the complete project.

### **Finding 2 — Dependency minimums are too permissive**

`requirements.txt` specifies:

```
scikit-learn>=1.3.0
```

But the current metrics module imports `root_mean_squared_error`, which requires scikit-learn 1.4 or newer.

A user installing the minimum allowed version could encounter an import failure.

The dependency declarations need to reflect the actual minimum supported versions.

### **Finding 3 — No complete setup instructions**

The README explains the execution order but does not provide a complete, tested environment-creation procedure.

It should include:

- Supported operating systems.
- Exact Python version.
- Virtual-environment creation.
- Dependency installation.
- LaTeX installation.
- Pandoc installation.
- Initial data checks.
- Expected output files.
- Typical runtime and memory requirements.

### **Finding 4 — Makefile portability**

The Makefile assumes a Unix-style `.venv/bin/python` executable and adds a macOS-specific TeX path.

This is manageable for the author's environment but less portable for Linux and Windows users.

A platform-independent configuration would improve usability.

### **Finding 5 — Automated test claims are not independent verification**

The latest `REVIEW_STATUS.md` reports 18 passing tests and successful build and archive checks.

Those are useful reported results.

However, I did not independently execute the full pipeline in this environment. The earlier attempt to clone the repository failed because the execution environment could not resolve GitHub, so this is a source-level audit rather than an independently reproduced build.

I also did not find a current GitHub Actions workflow in the inspected repository structure.

I recommend a clean automated build on a fresh runner before treating the project as independently reproducible.

## **9. Security, licensing and publication risks**

Release blocker

There is no obvious conventional web-application attack surface: this is principally a scientific Python repository.

The more important risks concern research provenance, third-party material and distribution.

### **Third-party source documents**

The repository includes primary research PDFs and supplementary documents.

Those documents may be copyrighted by publishers. Their presence in a public GitHub repository does not establish permission to redistribute them.

The same applies to third-party GIS data.

The release notes explicitly say redistribution terms still require review.

### **Licensing inconsistency**

The repository's `LICENSE` describes code as MIT and compiled data/documentation as CC BY 4.0.

That is a reasonable distinction for original work, but it cannot automatically grant rights over third-party content incorporated into the project.

The licensing should distinguish:

1. Original code.
2. Original curated datasets.
3. Source-derived measurements.
4. Third-party GIS layers.
5. Publisher PDFs and supplements.

### **Zenodo metadata**

The current `.zenodo.json` contains:

```
"creators": [],
"license": "cc-by-4.0"
```

The empty creator list is a publication-metadata problem. Actual contributors and affiliations must be supplied before deposit.

The repository also needs a clear statement of which materials may legally be distributed under the selected license.

### **Commit provenance**

The latest commit is unsigned. This is not evidence of malicious activity, but signed release tags and automated checksums would improve the integrity of research releases.

## **10. Documentation and manuscript consistency**

This is another significant weakness.

The current README and release notes describe the revised 495-record dataset.

However, some historical audit documents still contain previous sample counts, model results and publication recommendations.

For example, the older [brutal repository audit](https://github.com/ShMazumder/heavy-metal/blob/main/docs/audits/brutal_repository_audit_and_roadmap.md?utm_source=chatgpt.com) describes earlier 503-record analyses and older coordinate counts.

The [manuscript inconsistency audit](https://github.com/ShMazumder/heavy-metal/blob/main/docs/audits/manuscript_inconsistency_audit.md?utm_source=chatgpt.com) explicitly identifies itself as a historical November 2026 snapshot.

These documents are useful as historical records, but they can mislead someone trying to establish the current state.

I recommend a clear documentation policy:

- `CURRENT` — authoritative documents for the present release.
- `HISTORICAL` — previous analyses and audit reports.
- `RETIRED` — superseded manuscripts and pipelines.
- `REPRODUCTION` — exact instructions for rebuilding the current outputs.

Every historical report should prominently identify the commit and dataset version it describes.

## **11. Prioritized findings register**

Here is the remediation order I would use.

| Priority | Finding                                                | Severity | Required action                              |
| -------- | ------------------------------------------------------ | -------- | -------------------------------------------- |
| 1        | Independent PDF extraction and adjudication incomplete | Critical | Conduct independent second extraction        |
| 2        | Redistribution rights not confirmed                    | Critical | Review source PDFs and GIS licenses          |
| 3        | Benchmark source verification incomplete               | High     | Verify official standards and intended uses  |
| 4        | In-sample Duan smearing                                | High     | Use inner cross-fitted residuals             |
| 5        | Systematic search provenance missing                   | High     | Rerun search or narrow review claims         |
| 6        | P14 duplicate decision provisional                     | High     | Independent inclusion/exclusion sensitivity  |
| 7        | Python environment mismatch                            | Medium   | Consolidate environment definitions          |
| 8        | Historical documents contain stale metrics             | Medium   | Mark and reorganize historical reports       |
| 9        | Missing automated CI build                             | Medium   | Add clean-runner build and test workflow     |
| 10       | Incomplete Zenodo creator metadata                     | Medium   | Complete contributor and license information |
| 11       | Geospatial snapping uncertainty                        | Medium   | Map-based manual validation                  |
| 12       | Limited ML sample size                                 | Medium   | Keep transferability claims conservative     |

## **12. Recommended remediation roadmap**

I would not start by adding new models or new manuscripts. The best next step is to make the current scientific evidence independently defensible.

1. **Phase 1 — Freeze and independently validate the data**
   - Freeze the current `main` commit.
   - Independently transcribe the prioritized source papers.
   - Resolve discrepancies in units, detection limits, station identity and analytical fraction.
   - Review the P14 exclusion.
   - Publish a machine-readable correction ledger.
2. **Phase 2 — Repair statistical methodology**
   - Replace in-sample smearing with cross-fitted calibration.
   - Recalculate native-scale prediction metrics.
   - Verify benchmark schedules against official sources.
   - Recheck clustered uncertainty estimates.
   - Preserve the national composite-risk suppression rule.
3. **Phase 3 — Rebuild reproducibility infrastructure**
   - Consolidate the Python environment.
   - Add a fresh-environment installation guide.
   - Add continuous integration.
   - Run the complete pipeline from raw inputs.
   - Compare all regenerated outputs against expected invariants.
4. **Phase 4 — Resolve publication and licensing**
   - Check publisher PDF redistribution permissions.
   - Verify HydroRIVERS licensing.
   - Complete Zenodo metadata.
   - Finalize authorship, contributions and declarations.
   - Resolve manuscript overlap and target-journal requirements.
5. **Phase 5 — Release**
   - Create a signed version tag.
   - Generate checksums.
   - Produce the final database and manuscripts.
   - Obtain independent approval.
   - Deposit the approved dataset and archive its DOI.

## **13. Final assessment**

My overall assessment is that this repository has a credible and potentially valuable research foundation, but it should not yet be represented as a fully independently verified scientific release.

Its strongest contribution is arguably not a national contamination map or a national ML prediction system. It is the careful reconciliation of heterogeneous published measurements, explicit recognition of spatial uncertainty, and demonstration of how model performance deteriorates when predictions must transfer to genuinely different rivers.

That is a defensible research direction.

The biggest remaining risks are not a lack of sophisticated algorithms. They are independent source verification, the interpretation of environmental benchmarks, calibration methodology, reproducibility and third-party distribution rights.

**My recommendation:** Preserve the current dataset and research direction, fix the high-priority findings, and only then proceed to journal submission and public data release.

### **Key repository documents**

- [Current README](https://github.com/ShMazumder/heavy-metal/blob/main/README.md?utm_source=chatgpt.com)
- [Release notes](https://github.com/ShMazumder/heavy-metal/blob/main/docs/audits/RELEASE_NOTES.md?utm_source=chatgpt.com)
- [Current review status](https://github.com/ShMazumder/heavy-metal/blob/main/docs/audits/REVIEW_STATUS.md?utm_source=chatgpt.com)
- [Database normalization code](https://github.com/ShMazumder/heavy-metal/blob/main/src/database/normalize_database_and_spatial_identities.py?utm_source=chatgpt.com)
- [ML training and benchmarking](https://github.com/ShMazumder/heavy-metal/blob/main/src/studies/sediment_spatial_ml/train_and_benchmark.py?utm_source=chatgpt.com)
- [Statistical metrics](https://github.com/ShMazumder/heavy-metal/blob/main/src/features/metrics.py?utm_source=chatgpt.com)
- [Automated tests](https://github.com/ShMazumder/heavy-metal/tree/main/tests?utm_source=chatgpt.com)

I can turn these findings into a **file-by-file remediation plan**, with exact code changes, validation criteria and proposed tests for each issue.

I’ll proceed with the remediation phase, starting with the highest-impact technical issue: the in-sample Duan smearing calculation in the sediment ML pipeline. I’ll also check the repository’s current state before proposing or making changes, so the work is based on the latest code rather than the earlier audit snapshot.

### **1. First remediation item identified and tracked**

The current code confirms the smearing problem affects more than the main model loop:

- Individual model folds use residuals from the same rows used to fit each model.
- `FoldMean` and `RiverMean` use fitted-row residuals.
- Regression kriging uses in-sample CatBoost residuals.
- The final full-data CatBoost model also estimates smearing on its own training rows.

That can understate retransformation error and distort native-concentration metrics and downstream risk estimates. The log-scale outer-fold predictions are a separate matter; this finding does not automatically invalidate them.

I’ve opened a repository issue documenting the evidence, proposed fix, and acceptance criteria:

[Issue #1 — Fix training-residual smearing bias](https://github.com/ShMazumder/heavy-metal/issues/1?utm_source=chatgpt.com).

### **2. Why I’m not applying a quick one-line patch**

A valid correction needs nested, group-aware cross-fitting. Simply replacing `model.predict(X_tr)` with a random split would still risk spatial leakage, especially in the river and station data. The full-data reach model also needs a separate calibration strategy.

I inspected the existing prediction tests. They test the smearing helper, but do not test whether calibration predictions are genuinely out of sample or whether calibration folds respect spatial groups.

### **3. Next remediation sequence**

I recommend this order:

1. Implement group-aware cross-fitted smearing for all model families and baselines.
2. Add tests for calibration isolation and group separation.
3. Correct full-data CatBoost retransformation calibration.
4. Re-run the ML benchmark and compare native-scale metrics and predictions.
5. Only then move to the independent source-extraction and data-provenance work.

**Current status:** the issue is recorded in GitHub, and the affected code and test gaps have been confirmed. I have not changed `main`, pushed a patch, or claimed the fix is tested. The repository needs a properly validated implementation rather than a cosmetic edit.

### **4. Second remediation item: independent source-data verification**

The next major release risk is data integrity.

The repository currently has a crosswalk covering 2,370 quantified analytical fields, but its own release notes acknowledge that some transcriptions are also ETL inputs. That means the crosswalk cannot independently establish that the source papers were transcribed correctly.

I’ve opened a second issue:

[Issue #2 — Independent second-extractor audit](https://github.com/ShMazumder/heavy-metal/issues/2?utm_source=chatgpt.com).

**Eight priority reports:** P02, P06, P08, P13, P14, P17, P19, P22 and P27 (P13/P14 are treated together).

The issue specifies independent extraction, source-page references, unit and censoring verification, analytical-method checks, disagreement adjudication, and sensitivity analyses.

### **5. What needs human participation**

This step cannot be honestly completed by having the same extractor re-read its own transcription. A second person should independently extract the original tables before comparing results.

I recommend assigning that task to a researcher who has not worked on the initial database extraction.

### **Current remediation tracker**

| Priority | Work item                           | Status          |
| -------- | ----------------------------------- | --------------- |
| 1        | Correct ML smearing calibration     | Issue #1 open   |
| 2        | Independent source-data audit       | Issue #2 open   |
| 3        | Verify environmental benchmarks     | Not yet tracked |
| 4        | Licensing and redistribution review | Not yet tracked |
| 5        | Reproducible environment and CI     | Not yet tracked |
| 6        | Release metadata and signed release | Not yet tracked |

**Next I recommend tackling benchmark verification**, particularly whether drinking-water thresholds are being presented appropriately when applied to river surface-water measurements.

### **6. Benchmark audit: a more serious issue than the earlier summary suggested**

I inspected the current benchmark definitions and the surface-water synthesis pipeline. The repository does contain a separate set of Bangladesh ECR 2023 inland-surface-water thresholds, which is good. However, the main exceedance pipeline also calculates ECR 2023 **potable-water** thresholds alongside WHO drinking-water thresholds.

Those are different comparisons. A raw river-water observation exceeding a drinking-water guideline is a screening signal; it is not, by itself, proof that the river violates its applicable statutory surface-water class.

I found three concrete issues worth fixing before publication:

1. **Wrong interpretation risk:** potable-water thresholds are being calculated against raw river observations. These are screening comparisons, not river-water statutory violations.
2. **Chemical-species mismatch:** the surface-water schedule specifies hexavalent chromium, while the dataset's chromium field is generic. Those cannot automatically be treated as equivalent.
3. **Incomplete classification:** the pipeline calculates only one surface-water use class, although the Gazette distinguishes several classes.



Issue created

[Issue #3 — Reconcile ECR 2023 benchmarks](https://github.com/ShMazumder/heavy-metal/issues/3?utm_source=chatgpt.com)



The issue includes the official Gazette references, required code changes, manuscript corrections, and test criteria.

### **Remediation tracker**

| Item                                | GitHub issue                                                                    |
| ----------------------------------- | ------------------------------------------------------------------------------- |
| ML retransformation calibration     | [#1](https://github.com/ShMazumder/heavy-metal/issues/1?utm_source=chatgpt.com) |
| Independent source extraction       | [#2](https://github.com/ShMazumder/heavy-metal/issues/2?utm_source=chatgpt.com) |
| Regulatory benchmark reconciliation | [#3](https://github.com/ShMazumder/heavy-metal/issues/3?utm_source=chatgpt.com) |

**Next:** I recommend the licensing and third-party data-rights audit. This is a release blocker: the repository's MIT and CC BY declarations cannot grant redistribution rights for publisher PDFs or third-party GIS datasets.

7. Licensing and redistribution audit completed
I inspected the current LICENSE, .zenodo.json, README, release notes and release-validation scripts.

I found four release concerns:
Finding	Severity
Blanket CC BY 4.0 declaration may cover material the project does not own	High
28 primary research PDFs and a publisher supplement are present	High
Third-party GIS redistribution rights remain explicitly unresolved	High
Zenodo metadata has an empty creators list despite declaring an open dataset	Medium
Important distinction: permission to read or extract research data from an article does not automatically grant permission to redistribute its PDF.
Issue created
Issue #4 — Third-party source and geospatial data rights auditThe issue includes a proposed asset inventory, PDF clearance process, geospatial attribution checks, licence separation and automated release gates.
Updated remediation tracker
#	Workstream	Status
1	ML smearing correction	Open
2	Independent source verification	Open
3	Regulatory benchmark reconciliation	Open
4	Licensing and redistribution	Open
8. Next: reproducible builds and continuous integration
The next step is to make sure another researcher can reproduce the project from a clean environment.

I would address:
- Python 3.10 versus 3.12 inconsistency.
- Missing packages in environment.yml.
- scikit-learn version constraints.
- Platform-specific Makefile paths.
- Automated tests and clean-runner builds.
- Reproducible PDF and archive generation.
I have not modified repository files or claimed any release blocker is resolved yet.

### **9. Reproducibility and CI audit completed**

I found several concrete problems in the current configuration:

| Finding                                                       | Impact                                 |
| ------------------------------------------------------------- | -------------------------------------- |
| Python 3.10 in Conda versus 3.12 in README                    | Environment inconsistency              |
| Missing dependencies in `environment.yml`                     | Clean installation may fail            |
| scikit-learn minimum 1.3, but code uses an API requiring 1.4+ | Potential runtime failure              |
| Hardcoded macOS TeX path                                      | Build portability                      |
| Hardcoded `.venv/bin/python`                                  | Windows incompatibility                |
| No GitHub Actions workflow found                              | No automatic clean-runner verification |

Issue created

[Issue #5 — Standardize Python environment and add CI](https://github.com/ShMazumder/heavy-metal/issues/5?utm_source=chatgpt.com)

### **Updated remediation tracker**

| # | Workstream               | Status |
| - | ------------------------ | ------ |
| 1 | ML calibration           | Open   |
| 2 | Independent source audit | Open   |
| 3 | Benchmark reconciliation | Open   |
| 4 | Licensing audit          | Open   |
| 5 | Reproducibility and CI   | Open   |

### **10. Next: scientific integrity and publication consistency**

The remaining major question is whether the three manuscripts, their figures, tables, abstracts and conclusions consistently reflect the same underlying dataset and defensible scientific claims.

I would audit:

- Sample counts and denominators across all manuscripts.
- Whether historical and current results are mixed.
- Whether study-level dependence is handled appropriately.
- Whether spatial ML conclusions exceed what the validation supports.
- Whether figures and supplementary tables match the latest database.
- Whether the three papers make overlapping or contradictory claims.

This is the next important step before considering a journal submission.

### **11. Scientific integrity and manuscript consistency audit**

I compared the three current manuscripts, review-status document, ML pipeline and older publication materials.

Publication-critical findings

I found several inconsistencies and risks.

**1. Conflicting ML conclusions**

The current review status says:

- Only chromium passed the positive held-river CatBoost criterion for sediment.
- Nickel's log-scale \\(R^2\\) changes from 0.381 under coordinate grouping to −0.679 under river holdout.
- National composite sediment-risk estimates should remain suppressed.

However, older author onboarding material still describes nickel as transferring across spatial blocks. That historical conclusion must not be carried into the current paper.

**2. Outdated risk-forecasting language**

The current ML script's opening description still advertises national risk forecasting across 55,668 reaches, despite the current review decision suppressing the composite risk estimate.

**3. Historical documents contain obsolete numbers**

Older reports contain different sample sizes, water concentrations and national risk estimates. They need clear historical labels to prevent accidental reuse.

**4. Fixed-corpus framing needs consistency**

The current evidence paper acknowledges missing original search exports. It should consistently describe a fixed-corpus evidence assessment rather than imply exhaustive systematic retrieval.

**5. Build provenance is incomplete**

Each manuscript and supplementary output should identify the exact source commit and dataset checksum used to generate it.

### **GitHub issue created**

[Issue #6 — Reconcile manuscript claims and generated results](https://github.com/ShMazumder/heavy-metal/issues/6?utm_source=chatgpt.com)

The issue includes a detailed reconciliation plan and acceptance criteria.

### **Overall remediation tracker**

## **Six audit workstreams**

#### **01**

**ML retransformation calibration**

Issue #1

Open

#### **02**

**Independent source extraction**

Issue #2

Open

#### **03**

**Regulatory benchmarks**

Issue #3

Open

#### **04**

**Licensing and data rights**

Issue #4

Open

#### **05**

**Reproducible environment and CI**

Issue #5

Open

#### **06**

**Manuscript consistency**

Issue #6

Open

Six issues documented. No code or manuscript changes have yet been merged.

### **12. Next recommended step**

I recommend a final release-readiness audit covering:

- Author identities, affiliations, contributions and declarations.
- AI-use disclosure and independent verification.
- Journal selection and submission requirements.
- Zenodo metadata and DOI preparation.
- Final archive integrity and release sign-off.

The objective is to produce a defensible **go/no-go publication decision**, not simply a repository that builds successfully.