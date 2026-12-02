from __future__ import annotations

import argparse
import importlib
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request
from typing import Dict

ROOT = Path(__file__).parent.resolve()
DEFAULT_YEAR = 2025

# Base headers pulled from the user's provided cURL example.
BASE_HEADERS: Dict[str, str] = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-language": "en-US,en;q=0.9,fr;q=0.8",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "priority": "u=0, i",
    "sec-ch-ua": '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"macOS"',
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "same-origin",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run Advent of Code 2025 solutions")
    parser.add_argument("day", type=int, help="Day number (1-25)")
    parser.add_argument("part", type=int, choices=[1, 2, 3], help="Part number (1-3)")
    parser.add_argument(
        "--year",
        type=int,
        default=DEFAULT_YEAR,
        help="Override the event year (default: 2025)",
    )
    parser.add_argument(
        "--input",
        dest="input_path",
        type=Path,
        help="Optional path to an alternative input file",
    )
    parser.add_argument(
        "--session",
        dest="session",
        default=os.getenv("AOC_SESSION"),
        help="Advent of Code session token (defaults to AOC_SESSION env var)",
    )
    parser.add_argument(
        "--force-download",
        action="store_true",
        help="Re-download the input even if a local file exists",
    )
    parser.add_argument(
        "--user-agent",
        dest="user_agent",
        default=os.getenv(
            "AOC_USER_AGENT",
            "advent-of-code-runner/2025 (+https://adventofcode.com)",
        ),
        help="User-Agent header for input downloads",
    )
    return parser.parse_args()


def load_module(day: int):
    module_name = f"day{day:02d}.solution"
    try:
        return importlib.import_module(module_name)
    except ModuleNotFoundError as exc:
        raise SystemExit(f"Day {day:02d} is not implemented yet ({exc}).") from exc


def should_download(input_path: Path, force: bool) -> bool:
    if force:
        return True
    if not input_path.exists():
        return True
    try:
        content = input_path.read_text()
    except OSError:
        return True
    # Treat empty or placeholder files as missing.
    if not content.strip():
        return True
    if "TODO: add your puzzle input" in content:
        return True
    return False


def download_input(day: int, year: int, session: str, user_agent: str) -> str:
    if not session:
        raise SystemExit(
            "No session token provided. Set AOC_SESSION or pass --session to download inputs."
        )

    url = f"https://adventofcode.com/{year}/day/{day}/input"
    headers = BASE_HEADERS | {
        "cookie": f"session={session}",
        "referer": f"https://adventofcode.com/{year}/day/{day}",
        "user-agent": user_agent,
    }

    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request) as response:
            return response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        raise SystemExit(
            f"Failed to download input for day {day}: HTTP {exc.code} {exc.reason}"
        ) from exc
    except urllib.error.URLError as exc:
        raise SystemExit(f"Failed to download input for day {day}: {exc.reason}") from exc


def ensure_input(
    day: int,
    year: int,
    input_path: Path,
    session: str,
    user_agent: str,
    force_download: bool,
) -> str:
    input_path.parent.mkdir(parents=True, exist_ok=True)

    if should_download(input_path, force=force_download):
        data = download_input(day, year, session, user_agent)
        input_path.write_text(data)
        return data

    return input_path.read_text()


def main() -> int:
    args = parse_args()
    if not 1 <= args.day <= 25:
        raise SystemExit("Day must be between 1 and 25.")

    sys.path.insert(0, str(ROOT))
    day_dir = ROOT / f"day{args.day:02d}"
    input_path = args.input_path if args.input_path else day_dir / "input.txt"

    raw_input = ensure_input(
        day=args.day,
        year=args.year,
        input_path=input_path,
        session=args.session,
        user_agent=args.user_agent,
        force_download=args.force_download,
    )

    module = load_module(args.day)
    if not hasattr(module, "run"):
        raise SystemExit(f"Day {args.day:02d} does not expose a run(part, raw) function.")

    result = module.run(args.part, raw_input)
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

