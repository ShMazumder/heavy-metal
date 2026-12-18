# River metals in Bangladesh

**Local review edition.** Read the [source corrections and release conditions](docs/audits/RELEASE_NOTES.md) before using the data. Earlier audits, submission guides, manuscript drafts and screening flow estimates describe historical versions. This edition uses a fixed corpus. The original screening exports were unavailable.

## Three research outputs

| Paper | Question | Main supporting records |
|---|---|---|
| [Evidence synthesis](manuscripts/systematic_evidence_map/main.pdf) and [supplement](manuscripts/systematic_evidence_map/supplement.pdf) | How do preparation, weighting and location affect interpretation? | [Water](data/results/surface_water_synthesis) and [evidence tables](data/results/systematic_evidence_map) |
| [Data descriptor](manuscripts/geospatial_data_descriptor/main.pdf) | Which reported measurements and locations can be reconciled? | [Database](data/processed) and [source comparison](docs/audits/source_crosswalk.csv) |
| [Model validation](manuscripts/sediment_spatial_ml/main.pdf) | What transfers to held-out locations, articles, rivers and years? | [Scores and predictions](data/results/sediment_spatial_ml) |

The papers share 28 articles, of which 25 contribute 253 water and 242 sediment records after exclusions. Some records are aggregates. The 203 station identifiers span 73 known coordinate pairs and 111 unresolved identifiers. Five reports contribute supporting chemistry alone. Do not treat these as independent replications or a probability sample.

## Reproduction

Use Python 3.12 in .venv and the [recorded environment](requirements-review-lock.txt). The PDF and Word builds also use pdfLaTeX, BibTeX and Pandoc. Run from the repository root with the original inputs available. Run one pipeline at a time because the studies share intermediate files.

1. Run `.venv/bin/python scripts/extract_p17.py` and `.venv/bin/python scripts/transcribe_tables.py` to regenerate the primary numerical ledgers from fixed source layouts and manual transcriptions.
2. Run `make db`, then `.venv/bin/python scripts/verify_remaining_tables.py` and `.venv/bin/python scripts/source_crosswalk.py`. Review numerical comparisons against the PDFs before accepting changed inputs. Retain the original workbook unchanged.
3. Run `make studies` for water, synthesis, geospatial summaries and model retraining, including nested tuning. The model step is computationally expensive.
4. Run `make pdfs`, `make test` and `make bundles` in sequence. The [local archives](manuscripts/submissions) are review materials. Do not submit or deposit until the release conditions are met.

[Original reviewer report](docs/audits/reviewer_2_publication_decision.md) · [Revised model protocol](docs/audits/paper5_analysis_plan.md) · [Source corrections](data/processed/station_value_corrections.csv)

[Post-reanalysis decision and remaining author checks](docs/audits/REVIEW_STATUS.md)
