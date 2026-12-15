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
    fig1_prisma.png fig2_quality_heatmap.png fig3_evidence_map.png \
    fig_meta_regression_forest_plot.png cover_letter_env_res.md
)
echo "Updated systematic_evidence_map_submission.zip"

# 2. Geospatial Data Descriptor (Data in Brief - Gold OA / Research4Life Group A waiver)
(
  cd manuscripts/geospatial_data_descriptor
  zip -q -r ../submissions/geospatial_data_descriptor_submission.zip \
    main.pdf main.tex references.bib \
    fig1_spatial_coverage.png cover_letter_data_in_brief.md
)
echo "Updated geospatial_data_descriptor_submission.zip"

# 3. Spatial ML Generalization Limits (Journal of Hazardous Materials)
(
  cd manuscripts/sediment_spatial_ml
  zip -q -r ../submissions/sediment_spatial_ml_submission.zip \
    main.pdf main.tex references.bib results_macros.tex \
    elsarticle.cls elsarticle-harv.bst \
    fig_cv_transferability.png fig_shap_drivers.png fig_aoa_coverage.png \
    cover_letter_jhm.md
)
echo "Updated sediment_spatial_ml_submission.zip"

# 4. Zenodo dataset bundle
./scripts/package_zenodo_deposit.sh

echo "All active submission archives successfully packaged!"
