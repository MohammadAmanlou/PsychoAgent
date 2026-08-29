.PHONY: validate test analyze reproduce secret-scan

validate:
	python code/psychoagent_bica_experiment.py --validate-only

# Offline structural test + repository integrity tests
test:
	python code/test_experiment.py
	pytest -q

analyze:
	python analysis/run_all_analysis.py

reproduce: validate test analyze
	python analysis/validate_reported_results.py

secret-scan:
	python scripts/secret_scan.py
