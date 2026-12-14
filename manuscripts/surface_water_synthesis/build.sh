#!/usr/bin/env bash
set -e
echo "Building Surface Water Synthesis (Environmental Pollution) LaTeX..."
pdflatex -interaction=nonstopmode main.tex
bibtex main || true
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
echo "Successfully built manuscripts/surface_water_synthesis/main.pdf"
