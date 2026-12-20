# Publication decision after reanalysis

All three outputs are ready for author review. Hold journal submission and public dataset release. The study can be evaluated as a fixed-corpus assessment. An exhaustive systematic review would require a new documented search and screening exercise or the missing record-level exports.

## Findings that survive the audit

* **Evidence synthesis.** Among 133 quantified water lead records, 117 exceeded 0.010 mg/L. Giving each contributing report equal weight changes 88.0% to 74.4%. The [WHO lead fact sheet](https://cdn.who.int/media/docs/default-source/wash-documents/water-safety-and-quality/chemical-fact-sheets-2022/lead-fact-sheet-2022.pdf?download=true) describes a provisional drinking-water value. Application to river observations is a screening comparison. Coverage of the selected major river network falls from 14.1% to 7.9% using reported points alone. Weighting by intersected line fraction gives 14.2% and 7.8%. Neither result measures national prevalence.
* **Data descriptor.** The database reconciles 557 original records to 495 retained rows from 25 contributing reports. The [crosswalk](source_crosswalk.csv) covers 2,370 quantified analytical metal fields from 20 reports. See [release notes](RELEASE_NOTES.md) for PDF provenance, extraction boundaries and changes. The P14 and P27 sensitivity analyses changed sediment probable-effect exceedance percentages by at most 1.39 and 0.74 points respectively.
* **Prediction study.** The same 71 nickel observations give Random Forest log R² of 0.381 under coordinate grouping and −0.679 under river holdout. All three spatial radii give the same partition. Only chromium passed the positive held-river CatBoost criterion for sediment. Suppress national composite risk estimates. Predictor similarity across six sediment metals covers 11,513 of 23,828 Bangladesh-masked reaches (48.3%; 55,668 was the unclipped bounding-box source) and cannot demonstrate accuracy.

## Checks completed

All 18 repository tests passed. The release validator checked raw hashes, relational integrity, matching CSV, SQLite and Parquet contents, concentration provenance, observed values and held-fold membership. The table builder recomputed both R² scales for 680 evaluations from 53,168 predictions across 338 folds. The four PDFs compiled without unresolved references or overflow warnings. The editable Word export passed structural checks only. Four ZIP archives passed integrity, checksum and content comparisons.

## Remaining decisions in order

1. A second extractor should check the source tables, units, censoring, coordinates, analytical fractions and quality ratings, prioritizing P02, P06, P08, P13/P14, P17, P19, P22 and P27. Record independent decisions and adjudicate differences. Quantitative agreement with the working transcriptions cannot substitute for this step.
2. The research lead should verify benchmark schedules, intended water uses, cited editions and reference metadata against originals. Remove any scenario without a defensible source. Retain the fixed-corpus framing unless screening provenance is recovered. Rebuild all affected products after changes.
3. Authors should confirm order, affiliations, contributions, conflicts, funding, AI disclosure and manuscript overlap. Review the target journals' current templates and anonymous-review requirements, including Word layout, before sending. Confirm rights for source-derived data and GIS layers, set repository creators and license, and add the archival identifier after approved deposit.
4. Rebuild with the documented environment, rerun tests, then verify the archives and obtain final approval from all authors. No external submission or deposit has been made.
