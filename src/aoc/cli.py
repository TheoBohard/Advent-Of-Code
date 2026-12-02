# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Command line."""

import argparse
import sys
import time
import traceback
from pathlib import Path

from aoc.io import read_puzzle_data, repo_root
from aoc.puzzle import Puzzle
from aoc.registry import discover, get
from aoc.scaffold import scaffold_day


def main(argv: list[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        return args.handler(args)
    except (KeyError, FileNotFoundError, FileExistsError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1
    except Exception:
        traceback.print_exc()
        return 1


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code runner")
    commands = parser.add_subparsers(dest="command", required=True)

    list_cmd = commands.add_parser("list", help="List days")
    list_cmd.set_defaults(handler=_cmd_list)

    run_cmd = commands.add_parser("run", help="Run one day")
    run_cmd.add_argument("year", type=int)
    run_cmd.add_argument("day", type=int)
    run_cmd.add_argument("--part", type=int, choices=(1, 2))
    run_cmd.add_argument(
        "--example", action="store_true", help="Use the day's example.txt"
    )
    run_cmd.add_argument("--input", type=Path, help="Read this file instead of inputs/")
    run_cmd.set_defaults(handler=_cmd_run)

    show_cmd = commands.add_parser("statement", help="Print a day's statement")
    show_cmd.add_argument("year", type=int)
    show_cmd.add_argument("day", type=int)
    show_cmd.set_defaults(handler=_cmd_statement)

    new_cmd = commands.add_parser("new", help="Create a day (1-25)")
    new_cmd.add_argument("year", type=int)
    new_cmd.add_argument("day", type=int)
    new_cmd.add_argument("--title", default="Untitled")
    new_cmd.set_defaults(handler=_cmd_new)
    return parser


def _cmd_list(_args: argparse.Namespace) -> int:
    puzzles = discover()
    if not puzzles:
        print("No days yet.")
        return 0
    current_year: int | None = None
    for year, day in sorted(puzzles):
        if year != current_year:
            print(year)
            current_year = year
        puzzle = puzzles[(year, day)]()
        print(f"  {day:02}  {puzzle.title}")
    return 0


def _cmd_run(args: argparse.Namespace) -> int:
    puzzle = get(args.year, args.day)
    label, data = read_puzzle_data(puzzle, example=args.example, path=args.input)
    parts = (args.part,) if args.part else (1, 2)
    print(f"{puzzle.year} Day {puzzle.day}: {puzzle.title}")
    print(f"source: {label}")
    print()
    for part in parts:
        _print_part(puzzle, part, data)
    return 0


def _cmd_statement(args: argparse.Namespace) -> int:
    text = get(args.year, args.day).statement()
    print(text, end="" if text.endswith("\n") else "\n")
    return 0


def _cmd_new(args: argparse.Namespace) -> int:
    day_dir = scaffold_day(repo_root(), args.year, args.day, args.title)
    print(f"Created {args.year} day {args.day} at {day_dir}")
    print(f"Input file: inputs/{args.year}/day{args.day:02}.txt")
    return 0


def _print_part(puzzle: Puzzle, part: int, data: str) -> None:
    method = puzzle.part_one if part == 1 else puzzle.part_two
    started = time.perf_counter()
    try:
        answer = method(data)
    except NotImplementedError:
        print(f"part {part}  not implemented")
        return
    elapsed = time.perf_counter() - started
    print(f"part {part}  {answer}  ({_format_elapsed(elapsed)})")


def _format_elapsed(seconds: float) -> str:
    milliseconds = seconds * 1000
    if milliseconds < 1000:
        return f"{milliseconds:.2f} ms"
    return f"{seconds:.3f} s"
