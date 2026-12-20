#!/usr/bin/env bash
set -e

echo "=== Packaging active submission archives ==="

rm -f \
  manuscripts/submissions/surface_water_synthesis_submission.zip \
  manuscripts/submissions/systematic_evidence_map_submission.zip \
  manuscripts/submissions/geospatial_data_descriptor_submission.zip \
  manuscripts/submissions/sediment_spatial_ml_submission.zip

# 1. Merged Flagship Review & Statutory Synthesis (Environmental Research)
(
  cd manuscripts/systematic_evidence_map
  zip -q -r ../submissions/systematic_evidence_map_submission.zip \
    main.pdf main.tex supplement.pdf supplement.tex \
    references.bib results_macros.tex \
    elsarticle.cls elsarticle-harv.bst \
    appraisal.tex coverage.tex sediment.tex campaign_sensitivity.tex reach_check.tex lead_sensitivity.tex \
    fig2_quality_heatmap.png fig2_quality_heatmap.pdf \
    fig3_evidence_map.png fig3_evidence_map.pdf \
    fig_meta_regression_forest_plot.png fig_meta_regression_forest_plot.pdf \
    cover_letter_env_res.md
)
echo "Updated systematic_evidence_map_submission.zip"

# 2. Geospatial Data Descriptor (Data in Brief - Gold OA / Research4Life Group A waiver)
(
  cd manuscripts/geospatial_data_descriptor
  zip -q -r ../submissions/geospatial_data_descriptor_submission.zip \
    main.pdf main.docx main.tex references.bib \
    concentrations.tex fig1_spatial_coverage.png fig1_spatial_coverage.pdf cover_letter_data_in_brief.md
)
echo "Updated geospatial_data_descriptor_submission.zip"

# 3. Spatial ML Generalization Limits (Journal of Hazardous Materials)
(
  cd manuscripts/sediment_spatial_ml
  zip -q -r ../submissions/sediment_spatial_ml_submission.zip \
    main.pdf main.tex references.bib results_macros.tex \
    elsarticle.cls elsarticle-harv.bst \
    headline.tex nickel.tex validation.tex \
    fig_cv_transferability.png fig_cv_transferability.pdf \
    fig_shap_drivers.png fig_shap_drivers.pdf \
    fig_aoa_coverage.png fig_aoa_coverage.pdf \
    cover_letter_jhm.md
)
echo "Updated sediment_spatial_ml_submission.zip"

zip -q manuscripts/submissions/systematic_evidence_map_submission.zip data/results/systematic_evidence_map/{lead_robustness,coverage_sensitivity,sediment_sensitivity,network_coverage_by_matrix,meta_regression_results}.csv data/results/surface_water_synthesis/{sensitivity_full_table,who_ecr_exceedance_summary,supplement_s0_study_reconciliation,supplement_s1_studies,supplement_s2_site_provenance,seasonal_within_study_contrasts,priority_future_monitoring_stations,coverage_sensitivity_5_10_25_50km,hpi_panels_sensitivity}.csv
zip -q manuscripts/submissions/sediment_spatial_ml_submission.zip data/results/sediment_spatial_ml/{held_predictions,fold_manifest,fold_diagnostics,cv_benchmark_all_models,nickel_river_losses}.csv
# 4. Zenodo dataset bundle
bash scripts/package_zenodo_deposit.sh

(cd manuscripts/submissions && for file in *.zip; do unzip -tq "$file"; done && shasum -a 256 *.zip > SHA256SUMS)
echo "All active submission archives successfully packaged!"

.venv/bin/python scripts/check_archives.py
