#!/bin/bash
set -e
cd "$(dirname "$0")"
pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
echo "Geospatial Data Descriptor compiled successfully to $(pwd)/main.pdf"
