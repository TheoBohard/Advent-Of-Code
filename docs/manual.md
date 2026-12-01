Copyright (c) 2026 Théo Bohard. All rights reserved.

# Manual

## Day package

Each day lives in `src/aoc/years/y<year>/day<NN>/`.

| File | Role |
| --- | --- |
| `puzzle.py` | `part_one` and `part_two` |
| `example.txt` | sample from the statement |
| `statement.md` | puzzle text |

`part_one` and `part_two` take the raw text and return an `int` or a `str`. Shared parsers are in `aoc.parse`: `lines`, `blocks`, `ints`.

The runner imports every day package under `aoc.years`. Keep the work inside the two methods.

## Runner

```
python3 -m aoc list
python3 -m aoc run <year> <day> [--example] [--part 1|2] [--input PATH]
python3 -m aoc statement <year> <day>
python3 -m aoc new <year> <day> --title "Title"
```

`run` without `--example` reads `inputs/<year>/dayNN.txt`.

## Init a challenge

macOS and Linux:

```
scripts/init-challenge.sh <year> <day> [title]
```

Windows:

```
scripts\init-challenge.bat <year> <day> [title]
```

Both call `aoc new`, then commit the new day package, the year package file, and `inputs/<year>/.gitkeep`. The commit message is `Add <year> day NN`.

Days are numbered from 1 to 25. Years start at 2015. An existing day is left as it is.

## Input

Save the puzzle input at `inputs/<year>/dayNN.txt`. `inputs/.gitignore` ignores `*.txt`, so inputs stay on the machine.

## Copyright

Copyright (c) 2026 Théo Bohard. All rights reserved.

Source code and these notes are copyright Théo Bohard. Puzzle text copied into `statement.md` remains the property of Advent of Code.
