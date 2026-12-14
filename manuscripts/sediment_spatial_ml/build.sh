#!/usr/bin/env bash
set -e
echo "Building Sediment Spatial ML (Journal of Hazardous Materials) LaTeX..."
pdflatex -interaction=nonstopmode main.tex
bibtex main || true
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
echo "Successfully built manuscripts/sediment_spatial_ml/main.pdf"
