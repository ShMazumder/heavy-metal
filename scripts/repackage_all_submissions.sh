#!/usr/bin/env bash
set -e

echo "=== Repackaging active submission archives (Papers 2, 3, 4, 5 + Zenodo) ==="

# Clean obsolete/retired submission bundles if present
rm -f \
  manuscripts/submissions/stoten_paper_1_submission.zip \
  manuscripts/submissions/stoten_paper_6_submission.zip \
  manuscripts/submissions/env_intl_paper_3_submission.zip \
  manuscripts/submissions/scientific_data_paper_4_submission.zip

# 1. Paper 2 (Environmental Pollution)
(
  cd manuscripts/paper_2_environmental_pollution
  zip -q -r ../submissions/env_poll_paper_2_submission.zip \
    main.pdf main.tex references.bib results_macros.tex \
    elsarticle.cls elsarticle-harv.bst \
    fig1_exceedance.png fig2_dilution.png fig3_spatial_coverage_map.png graphical_abstract.png \
    cover_letter_env_poll.md
)
echo "Updated env_poll_paper_2_submission.zip"

# 2. Paper 3 (Environmental Research)
(
  cd manuscripts/paper_3_systematic_review
  zip -q -r ../submissions/env_res_paper_3_submission.zip \
    main.pdf main.tex references.bib \
    elsarticle.cls elsarticle-harv.bst \
    fig1_prisma.png fig2_quality_heatmap.png fig3_evidence_map.png \
    fig_meta_regression_forest_plot.png cover_letter_env_res.md
)
echo "Updated env_res_paper_3_submission.zip"

# 3. Paper 4 (Data in Brief)
(
  cd manuscripts/paper_4_data_descriptor
  zip -q -r ../submissions/data_in_brief_paper_4_submission.zip \
    main.pdf main.tex references.bib \
    fig1_spatial_coverage.png cover_letter_data_in_brief.md
)
echo "Updated data_in_brief_paper_4_submission.zip"

# 4. Paper 5 (Journal of Hazardous Materials)
(
  cd manuscripts/paper_5_spatial_ml_risk
  zip -q -r ../submissions/jhm_paper_5_submission.zip \
    main.pdf main.tex references.bib elsarticle.cls elsarticle-harv.bst \
    fig_cv_transferability.png fig_shap_drivers.png fig_aoa_coverage.png \
    cover_letter_jhm.md
)
echo "Updated jhm_paper_5_submission.zip"

# 5. Zenodo deposit
./scripts/package_zenodo_deposit.sh

echo "All active submission archives successfully repackaged!"
