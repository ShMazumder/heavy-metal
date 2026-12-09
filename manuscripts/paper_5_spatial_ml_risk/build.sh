#!/usr/bin/env bash
set -e
echo "Building Paper 5 (Spatial ML + AOA + Correlated MC Risk) LaTeX..."
pdflatex -interaction=nonstopmode main.tex
bibtex main || true
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
echo "Successfully built manuscripts/paper_5_spatial_ml_risk/main.pdf"
