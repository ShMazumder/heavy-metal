#!/bin/bash
# Package data files for Zenodo upload
set -e
OUTDIR="manuscripts/submissions/zenodo_deposit"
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
cp data/processed/*.parquet             "$OUTDIR/"

# GIS layers
cp data/raw/hydrorivers_bangladesh.gpkg "$OUTDIR/"
cp data/raw/bangladesh_boundary.geojson "$OUTDIR/"

# Metadata
cp .zenodo.json "$OUTDIR/"

# Create README for the deposit
cat > "$OUTDIR/README.txt" << 'EOF'
==============================================================================
Heavy Metal Geospatial Database — Bangladesh Rivers (2010–2025)
==============================================================================

CONTENTS:
  heavy_metal.db                  Master SQLite relational database (8 tables, 2 views)
  *.parquet                       Columnar Parquet exports for all tables
  water_data.csv                  Surface water assays (268 rows x 51 cols; includes Water_Phase_Class)
  sediment_data.csv               Bed sediment assays (289 rows x 33 cols)
  stations.csv                    Physical sampling stations (222 rows x 15 cols; 89 georeferenced across 62 coords, 133 descriptive)
  studies.csv                     Study metadata & instrumentation (28 rows x 8 cols)
  master_harmonized.csv           Denormalized master table (557 rows x 60 cols)
  station_hydrorivers_matched.csv Metric UTM 45N topological reach join table (89 records x 20 cols)
  study_extraction_evidence.csv   8-domain CEE extraction evidence table (28 studies x 24 cols)
  prisma_screening_records.csv    PRISMA 2020 screening log (1,420 candidates -> 28 studies; 16 funnel rows)
  hydrorivers_bangladesh.gpkg     HydroSHEDS HydroRIVERS clipped network
  bangladesh_boundary.geojson     National boundary polygon (WGS84)

COORDINATE SYSTEM: EPSG:4326 (WGS84) / Metric Snapping in EPSG:32645 (UTM Zone 45N)
LICENSE: CC-BY 4.0
CODE: https://github.com/ShMazumder/heavy-metal
EOF

# Create ZIP archive
(cd "$OUTDIR" && zip -r ../zenodo_heavy_metal_database_v1.0.0.zip ./)

echo ""
echo "Done. Upload this file to Zenodo:"
echo "  manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip"
echo ""
ls -lh manuscripts/submissions/zenodo_heavy_metal_database_v1.0.0.zip
