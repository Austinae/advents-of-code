.DEFAULT_GOAL := help
.PHONY: help install setup new input problem run test bench submit publish status open clean

help: ## Show this help
	@awk 'BEGIN {FS = ":.*## "} /^[a-z-]+:.*## / {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)
	@echo "\nVars: Y=<year> D=<day> (or YEAR/DAY, which also default from .env), P=1|2 (PART in .env is the default for run, test and submit), TEST=1 uses sample, N=<repeats>, ANSWER=<x>"
	@echo "\nExamples:"
	@echo "  make setup Y=2026 D=1              start a new day (scaffold, input, problem)"
	@echo "  make run Y=2026 D=1                run both parts on your real input"
	@echo "  make run Y=2026 D=1 P=1 TEST=1     run part 1 on the sample input"
	@echo "  make submit Y=2026 D=1 P=1         submit your part 1 answer"
	@echo "  make problem Y=2026 D=1            add part 2 to problem.md once unlocked"
	@echo "  make status                        progress for the current year (ALL=1 for every year)"
	@echo "\nTip: set YEAR and DAY in .env (see .env.example) and drop the flags."

PY    ?= python3
AOC    = $(PY) aoc.py
# Short forms: Y=2026 D=1 work the same as YEAR=2026 DAY=1
YEAR  ?= $(Y)
DAY   ?= $(D)
# YEAR / DAY default to today's date in December (see aoc.py). Override: make run YEAR=2025 DAY=3
OPTS   = $(if $(YEAR),-y $(YEAR)) $(if $(DAY),-d $(DAY))

install: ## Install Python dependencies
	$(PY) -m pip install -r requirements.txt

setup: ## Scaffold + download input + problem + sample (start a new day)
	$(AOC) setup $(OPTS)

new: ## Create solution.py from the template (never overwrites)
	$(AOC) new $(OPTS)

input: ## Download puzzle input (skipped if already saved)
	$(AOC) input $(OPTS)

problem: ## Download problem.md and sample; adds part 2 once it unlocks
	$(AOC) problem $(OPTS)

run: ## Run solution (both parts; P=1|2, TEST=1 for sample, N=20 to time)
	$(AOC) run $(OPTS) $(if $(P),-p $(P)) $(if $(TEST),-t) $(if $(N),-n $(N))

test: ## Run solution on the sample input
	$(AOC) run $(OPTS) $(if $(P),-p $(P)) -t

bench: ## Run solution 20 times and report best / median time
	$(AOC) run $(OPTS) $(if $(P),-p $(P)) -n $(or $(N),20)

submit: ## Submit an answer for PART in .env (or P=1|2), then publish if correct
	$(AOC) submit $(OPTS) $(if $(P),-p $(P)) $(if $(ANSWER),-a $(ANSWER))
	@$(MAKE) --no-print-directory publish

publish: ## Commit and push this day's folder (DRY=1 prints the git commands only)
	$(AOC) publish $(OPTS) $(if $(P),-p $(P)) $(if $(DRY),-n)

status: ## Progress for the current event year (Dec 1 to Nov 30); ALL=1 for every year
	$(AOC) status $(if $(YEAR),-y $(YEAR)) $(if $(ALL),-a)

open: ## Open the puzzle page in the browser
	$(AOC) open $(OPTS)

clean: ## Remove __pycache__ directories
	$(AOC) clean
