from __future__ import annotations

from pathlib import Path
import re
from typing import Callable, Iterable, Iterator, Sequence, TypeVar

T = TypeVar("T")


# Small, reusable helpers shared across the AoC day solutions.

# Read a puzzle input file (or any text file) and trim the trailing newline the
# AoC site includes by default.
def read_text(path: str | Path) -> str:
    """Read a file and strip a trailing newline."""
    return Path(path).read_text().rstrip("\n")


# Split raw input into lines while optionally stripping whitespace and deciding
# whether to keep empty lines. Useful when inputs contain padding/spacing.
# Example:
#   lines(" a \n\nb ", keep_empty=True) -> ["a", "", "b"]
def lines(raw: str, *, keep_empty: bool = False, strip: bool = True) -> list[str]:
    """Split text into lines with optional stripping and empty-line handling."""
    result: list[str] = []
    for line in raw.splitlines():
        if strip:
            line = line.strip()
        if line or keep_empty:
            result.append(line)
    return result


# Pull every integer (negative or positive) out of a blob of text. Handy for
# inputs that mix numbers with punctuation.
# Example:
#   numbers("x=-2 and 45, then 007") -> [-2, 45, 7]
def numbers(raw: str) -> list[int]:
    """Extract all integers (including negatives) from a string."""
    return [int(x) for x in re.findall(r"-?\d+", raw)]


# Parse integers for each line. If a separator is provided we split on it; if
# not, we grab all numbers from the line. Returns a list of per-line integer
# lists.
# Example:
#   ints_per_line("1 2\n-3 4") -> [[1, 2], [-3, 4]]
def ints_per_line(raw: str, sep: str | None = None) -> list[list[int]]:
    """Parse integers on each line; if sep is None, extract all numbers found."""
    parsed: list[list[int]] = []
    for line in lines(raw, keep_empty=False, strip=True):
        if sep is None:
            parsed.append(numbers(line))
        else:
            parsed.append([int(x) for x in line.split(sep) if x])
    return parsed


# Break text into sections separated by blank lines (common in AoC). Each
# section preserves the original line order.
# Example:
#   split_sections("a\nb\n\nc\n\nd\ne") -> [["a","b"],["c"],["d","e"]]
def split_sections(raw: str) -> list[list[str]]:
    """Split text into sections separated by blank lines."""
    sections: list[list[str]] = []
    current: list[str] = []
    for line in raw.splitlines():
        if not line.strip():
            if current:
                sections.append(current)
                current = []
            continue
        current.append(line.rstrip("\n"))
    if current:
        sections.append(current)
    return sections


# Convert text to a 2D grid of values. By default keeps characters, but a
# converter can be supplied (e.g., int) to map each cell.
# Example:
#   grid("12\n34", convert=int) -> [[1, 2], [3, 4]]
def grid(raw: str, convert: Callable[[str], T] = str, *, keep_empty: bool = False) -> list[list[T]]:
    """Convert text into a 2D grid of characters (or converted values)."""
    return [[convert(ch) for ch in row] for row in raw.splitlines() if row or keep_empty]


# Split any sequence into fixed-size groups. Raises if the requested size is
# non-positive.
# Example:
#   chunks([1,2,3,4,5], 2) -> [[1,2],[3,4],[5]]
def chunks(seq: Sequence[T], size: int) -> list[list[T]]:
    """Group a sequence into fixed-size chunks."""
    if size <= 0:
        raise ValueError("chunk size must be positive")
    return [list(seq[i : i + size]) for i in range(0, len(seq), size)]


# Iterate through items two at a time. Stops early if there's an odd item out.
# Example:
#   list(pairwise([10,20,30,40,50])) -> [(10,20),(30,40)]
def pairwise(iterable: Iterable[T]) -> Iterator[tuple[T, T]]:
    """Yield items two at a time: (a0, a1), (a2, a3), ..."""
    it = iter(iterable)
    for first in it:
        second = next(it, None)
        if second is None:
            return
        yield first, second


# Locate and read the `input.txt` for a specific year/day.
# Example:
#   read_input_for_day(2025, 3) -> contents of 2025/day03/input.txt without trailing "\n"
def read_input_for_day(year: int, day: int) -> str:
    """Read <year>/dayNN/input.txt relative to the repo root."""
    return read_text(Path(__file__).parent / str(year) / f"day{day:02d}" / "input.txt")


# Neighbour offsets as (row, col) for grid puzzles.
DIRS4 = ((-1, 0), (0, 1), (1, 0), (0, -1))
DIRS8 = DIRS4 + ((-1, 1), (1, 1), (1, -1), (-1, -1))
