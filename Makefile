# Copyright (c) 2026 Théo Bohard. All rights reserved.

YEAR ?= 2026
DAY ?= 1
TITLE ?= Untitled
ARGS ?=

export PYTHONPATH := src

.PHONY: test list run statement new format

test:
	python3 -m unittest discover -s tests -v

format:
	python3 -m black src tests
	git add -u -- src tests
	git diff --cached --quiet -- src tests || git commit -m "Format Python" -- src tests

list:
	python3 -m aoc list

run:
	python3 -m aoc run $(YEAR) $(DAY) $(ARGS)

statement:
	python3 -m aoc statement $(YEAR) $(DAY)

new:
	python3 -m aoc new $(YEAR) $(DAY) --title "$(TITLE)"
