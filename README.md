Copyright (c) 2026 Théo Bohard. All rights reserved.

# Advent of Code

Personal Advent of Code repository. One package per day. Day 1 (2026, Dusty Shed) is in place; the two parts are not written yet.

## Layout

```
src/aoc/                         runner
src/aoc/years/yYYYY/dayNN/       puzzle.py, example.txt, statement.md
inputs/YYYY/dayNN.txt            puzzle input, kept local
scripts/init-challenge.sh        macOS and Linux
scripts/init-challenge.bat       Windows
docs/manual.md                   short manual
```

## Commands

```
make test
make list
make run ARGS=--example
make new YEAR=2026 DAY=2 TITLE="Title"
```

`make run` uses 2026 day 1 when `YEAR` and `DAY` are omitted. `--part 1` or `--part 2` runs a single part. `--input <file>` reads another file.

Same commands without Make, from the repository root:

```
PYTHONPATH=src python3 -m aoc list
PYTHONPATH=src python3 -m aoc run 2026 1 --example
PYTHONPATH=src python3 -m aoc statement 2026 1
PYTHONPATH=src python3 -m aoc new 2026 2 --title "Title"
```

## New challenge

Creates the day package and commits it.

```
scripts/init-challenge.sh 2026 2 "Title"
scripts\init-challenge.bat 2026 2 "Title"
```

Put the downloaded input at `inputs/<year>/dayNN.txt`. Files matching `inputs/**/*.txt` are ignored.

Further notes are in [docs/manual.md](docs/manual.md).
