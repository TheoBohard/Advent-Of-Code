# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Parsers."""

import re


def lines(data: str) -> list[str]:
    """Split text into lines, dropping a trailing newline only."""
    return data.splitlines()


def blocks(data: str) -> list[str]:
    """Split text on blank lines. Internal newlines stay intact."""
    chunks = re.split(r"\n\s*\n", data.strip())
    return [chunk.strip("\n") for chunk in chunks if chunk.strip()]


def ints(data: str) -> list[int]:
    """Return every integer in `data`, in order. A leading minus is kept."""
    return [int(token) for token in re.findall(r"-?\d+", data)]
