#!/bin/bash
# Package data files for Zenodo upload
set -e
OUTDIR="manuscripts/submissions/zenodo_deposit"
rm -rf "$OUTDIR" manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip
mkdir -p "$OUTDIR"

echo "Packaging Zenodo deposit..."

# Core database (CSV, Parquet, and SQLite)
cp data/processed/heavy_metal.db        "$OUTDIR/"
cp data/processed/water_data.csv        "$OUTDIR/"
cp data/processed/sediment_data.csv     "$OUTDIR/"
cp data/processed/stations.csv          "$OUTDIR/"
cp data/processed/studies.csv           "$OUTDIR/"
cp data/processed/master_harmonized.csv "$OUTDIR/"
cp data/processed/station_hydrorivers_matched.csv "$OUTDIR/"
cp data/processed/study_extraction_evidence.csv "$OUTDIR/"
cp data/processed/prisma_screening_records.csv "$OUTDIR/"
cp data/processed/campaign_duplicates_excluded.csv "$OUTDIR/"
cp data/processed/within_study_clones_excluded.csv "$OUTDIR/"
cp data/processed/studies.parquet data/processed/stations.parquet data/processed/station_hydrorivers_matched.parquet \
   data/processed/water_data.parquet data/processed/sediment_data.parquet data/processed/master_harmonized.parquet \
   data/processed/study_extraction_evidence.parquet data/processed/prisma_screening_records.parquet \
   data/processed/campaign_duplicates_excluded.parquet \
   "$OUTDIR/"

cp data/processed/station_value_corrections.csv docs/audits/additional_table_checks.csv docs/audits/source_crosswalk.csv docs/audits/RELEASE_NOTES.md "$OUTDIR/"

# GIS layers (mask raw bounding-box clip strictly to Bangladesh polygon & strip legacy prediction layer)
.venv/bin/python - "$OUTDIR" <<'PYGIS'
import json
from pathlib import Path
import sys
import geopandas as gpd
import shapely
from shapely.geometry import shape
layer="hydrorivers_bangladesh"
r=gpd.read_file("data/raw/"+layer+".gpkg",layer=layer)
assert len(r)==55668
bd_geom = shape(json.loads(Path("data/raw/bangladesh_boundary.geojson").read_text(encoding="utf-8"))["geometry"])
pts = r.geometry.representative_point()
r_bd = r.loc[shapely.contains_xy(bd_geom, pts.x.to_numpy(), pts.y.to_numpy())].copy().reset_index(drop=True)
assert 23800 <= len(r_bd) <= 24000, len(r_bd)
r_bd.to_file(Path(sys.argv[1])/(layer+".gpkg"),layer=layer,driver="GPKG",index=False)
PYGIS
cp data/raw/bangladesh_boundary.geojson "$OUTDIR/"

# Metadata
cp .zenodo.json "$OUTDIR/"

# Create README for the deposit
cat > "$OUTDIR/README.txt" << 'EOF'
==============================================================================
Heavy Metal Geospatial Database — Bangladesh Rivers (2010–2025)
==============================================================================

CONTENTS:
  heavy_metal.db                   Master SQLite relational database (9 tables, 2 views)
  *.parquet                        Columnar Parquet exports for active tables
  water_data.csv                   Surface water assays (253 rows x 72 cols; includes Water_Phase_Class & censoring)
  sediment_data.csv                Bed sediment assays (242 rows x 58 cols; includes DTPA Cu/Zn/Fe/Mn isolation & censoring)
  stations.csv                     Station identifiers (203 rows x 15 cols; 92 georeferenced across 73 coords, 111 descriptive)
  studies.csv                      Study metadata & instrumentation (28 rows x 12 cols; includes Primary_Campaign_Included flags)
  master_harmonized.csv            Denormalized master table (495 rows x 85 cols)
  station_hydrorivers_matched.csv  Metric UTM 45N topological reach join table (92 records x 20 cols)
  study_extraction_evidence.csv    8-domain CEE extraction evidence table (28 studies x 28 cols)
  prisma_screening_records.csv     Historical estimates only, not a record-level screening log
  campaign_duplicates_excluded.csv Quarantined cross-study overlaps P14, P21 and P25 (20 rows x 87 cols)
  within_study_clones_excluded.csv Removed within-study replicate/mean clone rows in P14, P18, P20, P24 (42 rows x 86 cols)
  hydrorivers_bangladesh.gpkg      HydroSHEDS HydroRIVERS clipped network
  bangladesh_boundary.geojson      National boundary polygon (WGS84)

COORDINATE SYSTEM: EPSG:4326 (WGS84) / Metric Snapping in EPSG:32645 (UTM Zone 45N)
REVIEW COPY. Confirm source redistribution permissions before deposit.
CODE: https://github.com/ShMazumder/heavy-metal
EOF

# Create ZIP archive
(cd "$OUTDIR" && zip -r ../zenodo_heavy_metal_database_v1.0.0.zip ./)

echo ""
echo "Done. Local data review archive"
echo "  manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip"
echo ""
ls -lh manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip
