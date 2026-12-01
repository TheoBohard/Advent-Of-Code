# Copyright (c) 2026 Théo Bohard. All rights reserved.

"""Create a day package from aoc/templates/day."""

from pathlib import Path

TEMPLATE_DIR = Path(__file__).resolve().parent / "templates" / "day"
FIRST_YEAR = 2015
LAST_DAY = 25


def scaffold_day(root: Path, year: int, day: int, title: str) -> Path:
    """Write a day package under `root` and return its directory."""
    _validate(year, day, title)
    year_dir = root / "src" / "aoc" / "years" / f"y{year}"
    day_dir = year_dir / f"day{day:02}"
    if day_dir.exists():
        raise FileExistsError(f"{year} day {day} already exists at {day_dir}")

    year_dir.mkdir(parents=True, exist_ok=True)
    year_init = year_dir / "__init__.py"
    if not year_init.exists():
        year_init.write_text(
            "# Copyright (c) 2026 Théo Bohard. All rights reserved.\n\n"
            f'"""Advent of Code {year}."""\n',
            encoding="utf-8",
        )

    values = {
        "year": str(year),
        "day": str(day),
        "day_padded": f"{day:02}",
        "title": title.replace("\\", "\\\\").replace('"', '\\"'),
        "title_md": title,
    }
    day_dir.mkdir()
    for template in sorted(TEMPLATE_DIR.iterdir()):
        if not template.is_file():
            continue
        target_name = template.name.removesuffix(".tpl")
        text = template.read_text(encoding="utf-8")
        for key, value in values.items():
            text = text.replace("{{" + key + "}}", value)
        (day_dir / target_name).write_text(text, encoding="utf-8")

    input_dir = root / "inputs" / str(year)
    input_dir.mkdir(parents=True, exist_ok=True)
    gitkeep = input_dir / ".gitkeep"
    if not gitkeep.exists():
        gitkeep.write_text("", encoding="utf-8")
    return day_dir


def _validate(year: int, day: int, title: str) -> None:
    if year < FIRST_YEAR:
        raise ValueError(f"year must be {FIRST_YEAR} or later, got {year}")
    if not 1 <= day <= LAST_DAY:
        raise ValueError(f"day must be between 1 and {LAST_DAY}, got {day}")
    if not title.strip():
        raise ValueError("title must not be empty")
