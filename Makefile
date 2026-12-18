export OMP_NUM_THREADS := 1
export OPENBLAS_NUM_THREADS := 1
export MPLBACKEND := Agg
PYTHON := .venv/bin/python
TEX_PATH := PATH="/Library/TeX/texbin:$(PATH)"

.PHONY: help db studies pdfs bundles test all

help:
	@echo "Targets: make db | make studies | make pdfs | make bundles | make test | make all"

db:
	$(PYTHON) src/database/normalize_database_and_spatial_identities.py

studies:
	$(PYTHON) src/studies/surface_water_synthesis/reproduce.py
	$(PYTHON) src/studies/systematic_evidence_map/reproduce_evidence_map.py
	$(PYTHON) src/studies/systematic_evidence_map/run_meta_regression.py
	$(PYTHON) src/studies/geospatial_data_descriptor/generate_coverage_figure.py
	$(PYTHON) src/studies/sediment_spatial_ml/train_and_benchmark.py --tune
	$(PYTHON) src/common/generate_macros.py
	$(PYTHON) scripts/coverage_sensitivity.py
	$(PYTHON) scripts/publication_tables.py

pdfs:
	$(PYTHON) scripts/descriptor_word.py
	set -e; for dir in systematic_evidence_map geospatial_data_descriptor sediment_spatial_ml; do \
		(cd manuscripts/$$dir && $(TEX_PATH) pdflatex -halt-on-error -interaction=nonstopmode main.tex > /dev/null && $(TEX_PATH) bibtex main > /dev/null && $(TEX_PATH) pdflatex -halt-on-error -interaction=nonstopmode main.tex > /dev/null && $(TEX_PATH) pdflatex -halt-on-error -interaction=nonstopmode main.tex > /dev/null); \
	done
	(cd manuscripts/systematic_evidence_map && $(TEX_PATH) pdflatex -halt-on-error -interaction=nonstopmode supplement.tex > /dev/null && $(TEX_PATH) pdflatex -halt-on-error -interaction=nonstopmode supplement.tex > /dev/null)

bundles:
	bash scripts/package_submissions.sh

test:
	$(PYTHON) scripts/release_checks.py
	$(PYTHON) -m unittest discover -s tests -v

all: db studies pdfs test bundles
