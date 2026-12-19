#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
pdflatex -halt-on-error -interaction=nonstopmode main.tex
bibtex main
pdflatex -halt-on-error -interaction=nonstopmode main.tex
pdflatex -halt-on-error -interaction=nonstopmode main.tex
echo "Successfully built manuscripts/sediment_spatial_ml/main.pdf"
