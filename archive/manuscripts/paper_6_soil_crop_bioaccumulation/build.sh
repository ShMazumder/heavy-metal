#!/usr/bin/env bash
set -e
echo "Building Paper 6 (Soil-to-Crop Bioaccumulation & Dietary Risk) LaTeX..."
pdflatex -interaction=nonstopmode main.tex
bibtex main || true
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
echo "Successfully built manuscripts/paper_6_soil_crop_bioaccumulation/main.pdf"
