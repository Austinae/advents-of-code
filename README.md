# Advent of Code

Layout: `<year>/dayNN/{solution.py, input.txt, test_input.txt, problem.md}`.
Shared code lives at the root: `aoc.py` (CLI), `utils.py` (parsing helpers), `Makefile`.

## Setup

```bash
cp .env.example .env    # then fill in AOC_SESSION (.env is gitignored)
make install
```

`.env` holds your session cookie and the current defaults:

| Key | Used for |
| --- | --- |
| `AOC_SESSION` | Your adventofcode.com session cookie (needed for input and submit) |
| `YEAR` | Event year for every command |
| `DAY` | Day for every command |
| `PART` | Part used by `run`, `test` and `submit` (unset means both parts for `run` and `test`) |

## Daily flow

```bash
make setup     # scaffold + input + problem + sample
make test      # run on sample input
make run       # run on real input
make submit           # uses PART from .env, then commits and pushes solution.py if correct
make problem           # adds part 2 to problem.md once unlocked
```

Flags still work and override `.env`, for example `make setup Y=2025 D=3`. Run `make help` for all targets.

## Flow

```mermaid
flowchart TD
    A["Once: run make install"] --> B["Run make setup"]
    B --> C["Write the solution for the current part"]
    C --> D["Run make test"]
    D -->|Wrong against sample| C
    D -->|Matches sample| E["Run make submit"]
    E -->|Answer is wrong| C
    E -->|Part 1 earns a star| F["Run make problem. Set PART to 2 in .env."]
    F --> C
    E -->|Day is complete| G["Run make status"]
    G --> H["Set DAY to the next day in .env"]
    H --> B
```

Input stays the same between parts, so only the problem needs a refresh. Update `test_input.txt` if part 2 has a new example.

## Progress

`make status` shows the current event year (Dec 1 to Nov 30). Use `make status ALL=1` for every year.

## Solution format

```python
class Solution:
    def parse(self, raw): ...
    def part1(self, data): ...
    def part2(self, data): ...
```

The old `run(part, raw)` style still works.
