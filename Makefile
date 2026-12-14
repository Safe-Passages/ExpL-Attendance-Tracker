PYTHON := .venv/bin/python

.PHONY: etl download-tableau clean-downloads generate-session-uid aggregate-schools identify-zeros compile-output-files help

# Run every task in order. Each task can also be run on its own.
# .github/workflows/etl.yml runs the same tasks as separate steps; keep them in sync.
etl: download-tableau clean-downloads generate-session-uid aggregate-schools identify-zeros compile-output-files

download-tableau:
	$(PYTHON) download-tableau/src/main.py

clean-downloads:
	$(PYTHON) clean-downloads/src/main.py

generate-session-uid:
	$(PYTHON) generate-session-uid/src/main.py

aggregate-schools:
	$(PYTHON) aggregate-schools/src/main.py

identify-zeros:
	$(PYTHON) identify-zeros/src/main.py

compile-output-files:
	$(PYTHON) compile-output-files/src/main.py

help:
	@echo "make etl                   Run the full pipeline (all tasks below, in order)"
	@echo "make download-tableau      Download the 6 Tableau crosstabs"
	@echo "make clean-downloads       Clean the downloads"
	@echo "make generate-session-uid  Build the session UID table"
	@echo "make aggregate-schools     Build the attendance tables in Zoho format"
	@echo "make identify-zeros        List session-days with zero total attendance"
	@echo "make compile-output-files  Collect the public files into compile-output-files/output/"
