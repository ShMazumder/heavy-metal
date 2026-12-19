export OMP_NUM_THREADS := 1
export OPENBLAS_NUM_THREADS := 1
export MPLBACKEND := Agg
PYTHON ?= $(shell if [ -x .venv/bin/python ]; then echo .venv/bin/python; elif command -v python3 >/dev/null 2>&1; then command -v python3; else command -v python; fi)
PDFLATEX ?= $(shell command -v pdflatex || if [ -x /Library/TeX/texbin/pdflatex ]; then echo /Library/TeX/texbin/pdflatex; else echo pdflatex; fi)
BIBTEX ?= $(shell command -v bibtex || if [ -x /Library/TeX/texbin/bibtex ]; then echo /Library/TeX/texbin/bibtex; else echo bibtex; fi)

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
		(cd manuscripts/$$dir && $(PDFLATEX) -halt-on-error -interaction=nonstopmode main.tex > /dev/null && $(BIBTEX) main > /dev/null && $(PDFLATEX) -halt-on-error -interaction=nonstopmode main.tex > /dev/null && $(PDFLATEX) -halt-on-error -interaction=nonstopmode main.tex > /dev/null); \
	done
	(cd manuscripts/systematic_evidence_map && $(PDFLATEX) -halt-on-error -interaction=nonstopmode supplement.tex > /dev/null && $(PDFLATEX) -halt-on-error -interaction=nonstopmode supplement.tex > /dev/null)

bundles:
	bash scripts/package_submissions.sh

test:
	$(PYTHON) scripts/release_checks.py
	$(PYTHON) -m unittest discover -s tests -v

all: db studies pdfs test bundles
