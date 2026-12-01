#!/bin/sh
# Copyright (c) 2026 Théo Bohard. All rights reserved.
# macOS and Linux. Creates a day package and commits it.

set -eu

if [ "$#" -lt 2 ] || [ "$#" -gt 3 ]; then
    echo "usage: init-challenge.sh <year> <day> [title]" >&2
    exit 1
fi

year=$1
day=$2
title=${3:-Untitled}
padded=$(printf '%02d' "$day")

root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
cd "$root"

if command -v python3 >/dev/null 2>&1; then
    py=python3
else
    py=python
fi

PYTHONPATH=src "$py" -m aoc new "$year" "$day" --title="$title"

git add \
    "src/aoc/years/y${year}/day${padded}" \
    "src/aoc/years/y${year}/__init__.py" \
    "inputs/${year}/.gitkeep"

git commit -m "Add ${year} day ${padded}" -- \
    "src/aoc/years/y${year}/day${padded}" \
    "src/aoc/years/y${year}/__init__.py" \
    "inputs/${year}/.gitkeep"
