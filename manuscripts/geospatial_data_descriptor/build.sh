#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
REPO_ROOT="$(cd ../.. && pwd)"
PYTHON="${PYTHON:-$(command -v python3 || command -v python)}"
[ -x "$REPO_ROOT/.venv/bin/python" ] && PYTHON="$REPO_ROOT/.venv/bin/python"
(cd "$REPO_ROOT" && "$PYTHON" scripts/descriptor_word.py)
pdflatex -halt-on-error -interaction=nonstopmode main.tex
bibtex main
pdflatex -halt-on-error -interaction=nonstopmode main.tex
pdflatex -halt-on-error -interaction=nonstopmode main.tex
echo "Geospatial Data Descriptor compiled to $(pwd)/main.pdf and main.docx"
