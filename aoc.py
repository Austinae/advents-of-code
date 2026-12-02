#!/usr/bin/env python3
"""Advent of Code helper CLI. Works for any year. Stdlib only.

Layout:  <year>/dayNN/{solution.py, input.txt, test_input.txt, problem.md}
Usage:   python3 aoc.py --help   (or `make help`)
"""

from __future__ import annotations

import argparse
import ast
import datetime as dt
import html
import importlib.util
import json
import os
import re
import shlex
import statistics
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
BASE_URL = "https://adventofcode.com"
# Commit message style for `make publish`. Change it here.
COMMIT_MESSAGE = "{year}/day{day:02d}: solve part {part}"

TEMPLATE = '''\
"""Advent of Code {year} - Day {day:02d}."""

from __future__ import annotations

from utils import DIRS4, DIRS8, grid, lines, numbers  # noqa: F401


class Solution:
    def parse(self, raw: str):
        """Parse once, cheaply. Keep the shape that suits the puzzle."""
        return raw.splitlines()
        # return numbers(raw)                                   # every int in the blob
        # return [numbers(l) for l in raw.splitlines()]         # ints per line
        # return [list(r) for r in raw.splitlines()]            # char grid
        # return [b.splitlines() for b in raw.split("\\n\\n")]    # blank-line sections

    def part1(self, data):
        raise NotImplementedError

    def part2(self, data):
        raise NotImplementedError
'''


# --------------------------------------------------------------------------- #
# Small helpers
# --------------------------------------------------------------------------- #
def load_env() -> None:
    """Load KEY=VALUE (or `export KEY=VALUE`) lines from .env into os.environ."""
    env = ROOT / ".env"
    if not env.exists():
        return
    for line in env.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        line = re.sub(r"^export\s+", "", line)
        key, sep, value = line.partition("=")
        if sep:
            os.environ.setdefault(key.strip(), value.strip().strip("'\""))


def default_year() -> int:
    if os.getenv("YEAR"):
        return int(os.environ["YEAR"])
    today = dt.date.today()
    return today.year if today.month == 12 else today.year - 1


def day_dir(year: int, day: int) -> Path:
    return ROOT / str(year) / f"day{day:02d}"


def resolve(args: argparse.Namespace) -> tuple[int, int]:
    year = args.year or default_year()
    day = args.day
    if day is None and os.getenv("DAY"):
        day = int(os.environ["DAY"])
    if day is None:
        today = dt.date.today()
        if today.month != 12 or today.day > 25:
            raise SystemExit("Pass a day with -d / DAY=<n> (not December 1-25).")
        day = today.day
    if not 1 <= day <= 25:
        raise SystemExit("Day must be between 1 and 25.")
    return year, day


def http(url: str, data: dict | None = None) -> str:
    session = os.getenv("AOC_SESSION")
    if not session:
        raise SystemExit("AOC_SESSION is not set. Put it in .env (export AOC_SESSION=...).")
    headers = {
        "cookie": f"session={session}",
        "user-agent": os.getenv(
            "AOC_USER_AGENT", "github.com/Austinae/advents-of-code (personal runner)"
        ),
    }
    body = urllib.parse.urlencode(data).encode() if data else None
    request = urllib.request.Request(url, data=body, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        hint = " (puzzle not unlocked yet, or bad session cookie)" if exc.code in (400, 404) else ""
        raise SystemExit(f"HTTP {exc.code} {exc.reason} for {url}{hint}") from exc
    except urllib.error.URLError as exc:
        raise SystemExit(f"Network error for {url}: {exc.reason}") from exc


# --------------------------------------------------------------------------- #
# HTML -> markdown (just enough for AoC puzzle pages)
# --------------------------------------------------------------------------- #
class _Markdown(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.in_pre = False
        self.href: str | None = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h2":
            self.out.append("\n## ")
        elif tag == "p":
            self.out.append("\n\n")
        elif tag == "pre":
            self.in_pre = True
            self.out.append("\n\n```\n")
        elif tag == "code" and not self.in_pre:
            self.out.append("`")
        elif tag in ("em", "i"):
            self.out.append("*")
        elif tag == "li":
            self.out.append("\n- ")
        elif tag == "a":
            self.href = a.get("href")
            self.out.append("[")

    def handle_endtag(self, tag):
        if tag == "h2":
            self.out.append("\n")
        elif tag == "pre":
            self.in_pre = False
            self.out.append("\n```\n")
        elif tag == "code" and not self.in_pre:
            self.out.append("`")
        elif tag in ("em", "i"):
            self.out.append("*")
        elif tag == "a":
            self.out.append(f"]({self.href})" if self.href else "]")
            self.href = None

    def handle_data(self, data):
        self.out.append(data)


def articles(page: str) -> list[str]:
    return re.findall(r'<article class="day-desc">(.*?)</article>', page, re.DOTALL)


def render(bodies: list[str]) -> str:
    parts = []
    for body in bodies:
        md = _Markdown()
        md.feed(body)
        parts.append(re.sub(r"\n{3,}", "\n\n", "".join(md.out)).strip())
    return "\n\n".join(parts) + "\n"


def count_parts(text: str) -> int:
    """Each puzzle part starts with a '## --- ' heading in problem.md."""
    return len(re.findall(r"^## --- ", text, re.MULTILINE))


def first_example(page: str) -> str | None:
    """First <pre><code> block of the first article: usually the sample input."""
    arts = articles(page)
    if not arts:
        return None
    match = re.search(r"<pre><code>(.*?)</code></pre>", arts[0], re.DOTALL)
    if not match:
        return None
    return html.unescape(re.sub(r"<[^>]+>", "", match.group(1)))


# --------------------------------------------------------------------------- #
# Commands
# --------------------------------------------------------------------------- #
def cmd_input(args) -> None:
    year, day = resolve(args)
    path = day_dir(year, day) / "input.txt"
    if path.exists() and path.read_text().strip():
        print(f"input exists: {path.relative_to(ROOT)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(http(f"{BASE_URL}/{year}/day/{day}/input"))
    print(f"saved {path.relative_to(ROOT)}")


def cmd_problem(args) -> None:
    year, day = resolve(args)
    folder = day_dir(year, day)
    problem = folder / "problem.md"
    folder.mkdir(parents=True, exist_ok=True)
    page = http(f"{BASE_URL}/{year}/day/{day}")
    bodies = articles(page)
    if not problem.exists():
        problem.write_text(f"# {year} day {day}\n\n{BASE_URL}/{year}/day/{day}\n\n" + render(bodies))
        print(f"saved {problem.relative_to(ROOT)}")
    else:
        # Append any part that has unlocked since the last run (part 2 after part 1 is solved).
        known = count_parts(problem.read_text())
        new = bodies[known:]
        if new:
            with problem.open("a") as f:
                f.write("\n" + render(new))
            print(f"appended part {known + 1} to {problem.relative_to(ROOT)}")
        else:
            print(f"{problem.relative_to(ROOT)} is up to date")
    example = folder / "test_input.txt"
    sample = first_example(page)
    if sample and not example.exists():
        example.write_text(sample)
        print(f"saved {example.relative_to(ROOT)} (first example block, double check it)")


def cmd_new(args) -> None:
    year, day = resolve(args)
    path = day_dir(year, day) / "solution.py"
    if path.exists():
        print(f"solution exists, left alone: {path.relative_to(ROOT)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEMPLATE.format(year=year, day=day))
    print(f"created {path.relative_to(ROOT)}")


def cmd_setup(args) -> None:
    cmd_new(args)
    cmd_input(args)
    cmd_problem(args)


def load_solution(year: int, day: int):
    path = day_dir(year, day) / "solution.py"
    if not path.exists():
        raise SystemExit(f"{path.relative_to(ROOT)} not found. Run `make new`.")
    sys.path.insert(0, str(ROOT))
    spec = importlib.util.spec_from_file_location(f"aoc_{year}_{day:02d}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def solve(module, part: int, raw: str):
    """Support the class style (Solution.parse/part1/part2) and the old run(part, raw)."""
    if hasattr(module, "Solution"):
        solution = module.Solution()
        method = getattr(solution, f"part{part}", None)
        if method is None:
            raise SystemExit(f"Solution has no part{part}().")
        return method(solution.parse(raw))
    if hasattr(module, "run"):
        return module.run(part, raw)
    raise SystemExit("solution.py needs a Solution class or a run(part, raw) function.")


def cmd_run(args) -> None:
    year, day = resolve(args)
    folder = day_dir(year, day)
    module = load_solution(year, day)
    if args.input:
        path = Path(args.input)
    else:
        path = folder / ("test_input.txt" if args.test else "input.txt")
    if not path.exists():
        raise SystemExit(f"{path} not found. Run `make input`" + (" / `make problem`." if args.test else "."))
    raw = path.read_text().rstrip("\n")

    label = "test" if args.test else "input"
    # P=1|2 wins, then PART in .env, else run both parts.
    chosen = args.part or (int(os.environ["PART"]) if os.getenv("PART") else None)
    for part in [chosen] if chosen else [1, 2]:
        times = []
        for _ in range(max(1, args.repeat)):
            start = time.perf_counter()
            try:
                result = solve(module, part, raw)
            except NotImplementedError:
                result = "not implemented yet"
                times.append(time.perf_counter() - start)
                break
            times.append(time.perf_counter() - start)
        if args.repeat > 1:
            timing = f"best {min(times) * 1000:.2f} ms, median {statistics.median(times) * 1000:.2f} ms over {len(times)}"
        else:
            timing = f"{times[0] * 1000:.2f} ms"
        print(f"{year} day {day:02d} part {part} [{label}]: {result}   ({timing})")


def cmd_submit(args) -> None:
    year, day = resolve(args)
    part = args.part or (int(os.environ["PART"]) if os.getenv("PART") else None)
    if part is None:
        raise SystemExit("Set PART in .env, or pass P=1 or P=2, to submit.")
    if args.answer is None:
        module = load_solution(year, day)
        raw = (day_dir(year, day) / "input.txt").read_text().rstrip("\n")
        try:
            answer = str(solve(module, part, raw))
        except NotImplementedError:
            raise SystemExit(f"Part {part} is not written yet, so nothing was submitted.")
    else:
        answer = args.answer
    print(f"submitting part {part}: {answer}")
    page = http(f"{BASE_URL}/{year}/day/{day}/answer", {"level": part, "answer": answer})
    body = articles(page.replace("<main>", '<article class="day-desc">').replace("</main>", "</article>"))
    text = re.sub(r"<[^>]+>", "", body[0] if body else page)
    print(re.sub(r"\s+", " ", html.unescape(text)).strip()[:400])
    if "right answer" not in text:
        # Non-zero exit stops `make submit` before it publishes anything.
        raise SystemExit("Not accepted, so nothing was saved or published.")
    save_answer(year, day, part, answer)
    if part == 1:
        # Part 2 unlocks now, so pull it straight into problem.md.
        cmd_problem(args)


def save_answer(year: int, day: int, part: int, answer: str) -> None:
    """Record a correct answer in <year>/dayNN/answers.json, e.g. {"1": "76923790"}."""
    path = day_dir(year, day) / "answers.json"
    data = json.loads(path.read_text()) if path.exists() else {}
    data[str(part)] = answer
    path.write_text(json.dumps(data, indent=2) + "\n")
    print(f"saved part {part} answer to {path.relative_to(ROOT)}")


def cmd_publish(args) -> None:
    """Commit and push this day's solution.py. Nothing else is staged or committed."""
    year, day = resolve(args)
    part = args.part or (int(os.environ["PART"]) if os.getenv("PART") else None)
    if part is None:
        raise SystemExit("Set PART in .env, or pass P=1 or P=2, to publish.")
    solution = str((day_dir(year, day) / "solution.py").relative_to(ROOT))
    message = COMMIT_MESSAGE.format(year=year, day=day, part=part)

    def git(*cmd: str) -> int:
        print("$ git " + shlex.join(cmd))
        if args.dry_run:
            return 0
        return subprocess.run(["git", *cmd], cwd=ROOT).returncode

    if git("add", "--", solution):
        raise SystemExit("git add failed.")
    if not args.dry_run:
        unchanged = subprocess.run(["git", "diff", "--cached", "--quiet", "--", solution], cwd=ROOT).returncode == 0
        if unchanged:
            print("solution.py has no new changes, nothing to commit or push.")
            return
    # A path after -- commits only that file, so other staged work stays untouched.
    if git("commit", "-m", message, "--", solution):
        raise SystemExit("git commit failed.")
    if git("push"):
        raise SystemExit("git push failed. The commit is saved locally.")


def _part_done(tree: ast.AST, source: str, part: int) -> bool:
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == f"part{part}":
            segment = ast.get_source_segment(source, node) or ""
            return "NotImplementedError" not in segment and "TODO" not in segment
    return False


def _painter(enabled: bool):
    """Return paint(text, code) that adds ANSI colour only when enabled."""

    def paint(text: str, code: str) -> str:
        return f"\033[{code}m{text}\033[0m" if enabled else text

    return paint


def cmd_status(args) -> None:
    paint = _painter(sys.stdout.isatty() and "NO_COLOR" not in os.environ)
    if args.all:
        years = sorted(p.name for p in ROOT.iterdir() if p.is_dir() and re.fullmatch(r"\d{4}", p.name))
        years = [y for y in years if any((ROOT / y).glob("day*"))]
    else:
        # Default: the current event year (Dec 1 to Nov 30), or the one given with -y.
        years = [str(args.year or default_year())]
    if not years:
        print("No years found yet. Try `make setup Y=2026 D=1`.")
        return

    width = 40
    for year in years:
        stars = 0
        cells = []  # one (glyph, colour code) per day
        for day in range(1, 26):
            solution = day_dir(int(year), day) / "solution.py"
            if not solution.exists():
                cells.append(("--", "2;90"))
                continue
            source = solution.read_text()
            try:
                tree = ast.parse(source)
            except SyntaxError:
                cells.append(("!!", "1;31"))
                continue
            done = sum(_part_done(tree, source, p) for p in (1, 2))
            stars += done
            cells.append({0: ("··", "2"), 1: ("★☆", "33"), 2: ("★★", "1;33")}[done])

        filled = round(stars / 50 * width)
        bar = paint("█" * filled, "32") + paint("░" * (width - filled), "2")
        print()
        print(f"  {paint(f'Advent of Code {year}', '1;36')}")
        print(f"  {bar}  {stars:>2}/50 stars  ({stars / 50:.0%})")
        print()
        for first in range(1, 26, 5):
            line = ""
            for day in range(first, min(first + 5, 26)):
                glyph, code = cells[day - 1]
                line += f"{paint(f'{day:>2}', '2')} {paint(glyph, code)}    "
            print("  " + line.rstrip())
        print()

    legend = [
        ("★★", "1;33", "both parts"),
        ("★☆", "33", "part 1 only"),
        ("··", "2", "scaffolded"),
        ("--", "2;90", "not started"),
        ("!!", "1;31", "syntax error"),
    ]
    print("  " + "   ".join(f"{paint(g, c)} {label}" for g, c, label in legend))
    print()


def cmd_open(args) -> None:
    year, day = resolve(args)
    url = f"{BASE_URL}/{year}/day/{day}"
    subprocess.run(["open" if sys.platform == "darwin" else "xdg-open", url], check=False)


def cmd_clean(_args) -> None:
    for cache in ROOT.rglob("__pycache__"):
        subprocess.run(["rm", "-rf", str(cache)], check=False)
    print("removed __pycache__ directories")


# --------------------------------------------------------------------------- #
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Advent of Code helper")
    sub = parser.add_subparsers(dest="command", required=True)

    def add(name, func, help, *, part=False):
        p = sub.add_parser(name, help=help)
        p.add_argument("-y", "--year", type=int, help="default: YEAR in .env, else the current event year")
        p.add_argument("-d", "--day", type=int, help="default: DAY in .env, else today (during December)")
        if part:
            p.add_argument("-p", "--part", type=int, choices=[1, 2])
        p.set_defaults(func=func)
        return p

    add("input", cmd_input, "download puzzle input")
    add("problem", cmd_problem, "download problem.md (adds part 2 once unlocked)")
    add("new", cmd_new, "scaffold solution.py")
    add("setup", cmd_setup, "new + input + problem")
    run = add("run", cmd_run, "run a solution (both parts by default)", part=True)
    run.add_argument("-t", "--test", action="store_true", help="use test_input.txt")
    run.add_argument("-i", "--input", help="use this input file")
    run.add_argument("-n", "--repeat", type=int, default=1, help="repeat for timing")
    submit = add("submit", cmd_submit, "submit an answer", part=True)
    submit.add_argument("-a", "--answer", help="answer to submit (default: run solution)")
    publish = add("publish", cmd_publish, "git add, commit and push solution.py", part=True)
    publish.add_argument("-n", "--dry-run", action="store_true", help="print the git commands only")
    status = add("status", cmd_status, "progress overview (current event year by default)")
    status.add_argument("-a", "--all", action="store_true", help="show every year")
    add("open", cmd_open, "open the puzzle page in the browser")
    sub.add_parser("clean", help="remove __pycache__").set_defaults(func=cmd_clean)
    return parser


def main() -> int:
    load_env()
    sys.path.insert(0, str(ROOT))
    args = build_parser().parse_args()
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
