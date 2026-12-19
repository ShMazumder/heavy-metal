#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
pdflatex -halt-on-error -interaction=nonstopmode main.tex
bibtex main
pdflatex -halt-on-error -interaction=nonstopmode main.tex
pdflatex -halt-on-error -interaction=nonstopmode main.tex
pdflatex -halt-on-error -interaction=nonstopmode supplement.tex
pdflatex -halt-on-error -interaction=nonstopmode supplement.tex
echo "Systematic Evidence Map compiled to $(pwd)/main.pdf and supplement.pdf"
