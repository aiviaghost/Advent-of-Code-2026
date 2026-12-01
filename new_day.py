#!/usr/bin/env python3
"""Set up a new Advent of Code day.

Usage:
    ./new_day.py        # today's puzzle (by your local date)
    ./new_day.py 7      # day 7

Creates day-NN/ with a copy of template.py as solve.py and downloads the
puzzle input to day-NN/input.

Needs your adventofcode.com session cookie, read from (in order):
    1. the AOC_SESSION environment variable
    2. a .aoc_session file in the repo root (git-ignored)
"""

import os
import shutil
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

YEAR = 2026
ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "template.py"
SESSION_FILE = ROOT / ".aoc_session"
USER_AGENT = os.environ.get(
    "AOC_USER_AGENT", "new_day.py (personal AoC input downloader)"
)


def today() -> int:
    now = datetime.now()
    if now.year != YEAR or now.month != 12:
        sys.exit(
            f"It's not December {YEAR} (local time), so pass a day number explicitly."
        )
    return now.day


def get_session() -> str | None:
    if token := os.environ.get("AOC_SESSION"):
        return token.strip()
    if SESSION_FILE.exists():
        return SESSION_FILE.read_text().strip() or None
    return None


def download_input(day: int, dest: Path) -> None:
    if dest.exists() and dest.stat().st_size > 0:
        print(f"  input already exists, skipping download: {dest.relative_to(ROOT)}")
        return

    session = get_session()
    if not session:
        print(
            "  no session cookie found; set AOC_SESSION or put it in .aoc_session to download input",
            file=sys.stderr,
        )
        return

    url = f"https://adventofcode.com/{YEAR}/day/{day}/input"
    req = urllib.request.Request(
        url, headers={"Cookie": f"session={session}", "User-Agent": USER_AGENT}
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            dest.write_bytes(resp.read())
    except urllib.error.HTTPError as e:
        hint = {
            400: "session cookie is probably invalid or expired",
            404: "puzzle isn't unlocked yet",
            500: "session cookie is probably invalid or expired",
        }.get(e.code, "")
        print(
            f"  failed to download input: HTTP {e.code} {hint}".rstrip(),
            file=sys.stderr,
        )
        return
    except urllib.error.URLError as e:
        print(f"  failed to download input: {e.reason}", file=sys.stderr)
        return

    print(f"  downloaded input -> {dest.relative_to(ROOT)}")


def main() -> None:
    if len(sys.argv) > 2:
        sys.exit(f"usage: {sys.argv[0]} [day]")

    if len(sys.argv) == 2:
        try:
            day = int(sys.argv[1])
        except ValueError:
            sys.exit(f"day must be a number, got {sys.argv[1]!r}")
    else:
        day = today()

    if not 1 <= day <= 25:
        sys.exit(f"day must be between 1 and 25, got {day}")

    folder = ROOT / f"day-{day:02d}"
    folder.mkdir(exist_ok=True)
    print(f"Day {day} -> {folder.relative_to(ROOT)}/")

    solution = folder / "solve.py"
    if solution.exists():
        print(f"  {solution.relative_to(ROOT)} already exists, not overwriting")
    else:
        shutil.copy(TEMPLATE, solution)
        print(f"  copied template -> {solution.relative_to(ROOT)}")

    download_input(day, folder / "input")


if __name__ == "__main__":
    main()
