# Copyright (c) 2026 Théo Bohard. All rights reserved.

YEAR ?= 2026
DAY ?= 1
TITLE ?= Untitled
ARGS ?=

export PYTHONPATH := src

.PHONY: test list run statement new

test:
	python3 -m unittest discover -s tests -v

list:
	python3 -m aoc list

run:
	python3 -m aoc run $(YEAR) $(DAY) $(ARGS)

statement:
	python3 -m aoc statement $(YEAR) $(DAY)

new:
	python3 -m aoc new $(YEAR) $(DAY) --title "$(TITLE)"
