.DEFAULT_GOAL := help
.PHONY: help dev check

help: ## List the available commands
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-12s %s\n", $$1, $$2}'

dev: ## Serve the site locally on port 8080
	python3 -m http.server 8080

check: ## Check the site and run the tests
	python3 scripts/check_site.py
	python3 -m unittest discover -s tests
