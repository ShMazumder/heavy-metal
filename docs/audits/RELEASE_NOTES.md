# Bangladesh river chemistry review candidate

This revision supersedes the numerical estimates at commit 6975e38. The repository contains a fixed corpus of 28 articles. Original database query logs and record-level screening decisions were unavailable. Do not use the historical flow estimates to claim systematic completeness.

## Sample reconciliation

The unchanged 557-row workbook contributes 495 retained observation rows after removal of 42 within-report repeats and 20 cross-report overlaps. P21 repeats P20 and P25 repeats P28 according to the original curation. We also set aside eight P14 sediment means because the Paira surveys in P13 and P14 have matching sampling windows, sites and closely corresponding seasonal averages. This is a provisional overlap decision. Both exclusion files are retained. The primary dataset has 25 contributing reports. Five provide physicochemical data alone.

Water contributes 253 rows, including 147 with metals information and 106 supporting observations. Sediment contributes 242 rows. A record may be a published mean. An identifier represents an article, river and station label, not an independently established physical site. Of 203 identifiers, 64 have reported GPS positions, 28 use proxies and 111 are unresolved. The 92 resolved identifiers span 73 coordinate pairs. The numerical articles and the full geographical inventory have different denominators.

## Source corrections

* P02 Tables 2 and 3 report eight water values and two sediment values below analytical limits. The point fields are empty and the limits retained.
* P06 Table 2 lists March zinc below 8 micrograms/L. The adjacent potassium column contains 16.51 and 16.55. Earlier versions misassigned those measurements.
* P08 Table 2, P09 Table 3, P13 Table 2, P19 Table 2 and P22 Table 4 account for 80 changes to quantified values or censoring status. The station correction file uses mg/L in water and mg/kg in sediment. The source value column contains converted values. P13 uses the authors' seasonal labels, including March as winter. P18 summer corresponds to June–August 2018 and the retained winter observations use the reported 2019 label.
* P10 Table 2 confirms the previously repaired cadmium column. P17 Table 6 contains ecological risk factors. The replacement station concentrations and coordinates come from Tables S3 and S1 of the [publisher supplement](https://mdpi-res.com/d_attachment/water/water-14-00180/article_deploy/water-14-00180-s001.zip). The station table takes precedence over inconsistent summary statistics. Keep DTPA-extracted Cu, Zn, Fe and Mn separate from acid digests.
* P27 Table 1 conflicts with the source's endpoint descriptions. Coordinates are withheld. The table heading is ambiguous for sediment. The mg/kg interpretation is provisional. Check the supplied omission analysis before use.

## Reading the numerical audit

The crosswalk contains 2,370 quantified metal cells. The field name identifies the analyte and fraction. Multiplying the harmonized value by source_multiplier recovers the numerical source scale. Page numbers are one-based PDF pages. The P17 digest identifies the supplement. Rows marked no_retained_values indicate excluded reports or articles with only supporting chemistry. A table agreement means a match to a transcribed row and column, including the corrected fields. This is an internal reconciliation. Some transcriptions are also the input to the ETL. It cannot establish independent agreement between extractors.

The audit does not certify every ancillary variable, laboratory method, raw coordinate, bibliographic entry or non-detect. A reported zero may reflect rounding. Keep these uncertainties separate from numerical agreement. Reported limits and scenario substitutions have different evidential status. A missing point with a censoring indicator is not a measured zero. The 16-row retrospective search summary is archival only.

## Release conditions

This is a local review copy. Independent source adjudication, final author details and declarations, benchmark source-page verification, review of redistribution terms for third-party layers and an archival identifier remain outstanding. No journal submission or public deposit is implied.
