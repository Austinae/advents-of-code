```bash
export AOC_SESSION="your_session_cookie_value"
python3 main.py 1 1                     # runs, day 1, part 1
python3 main.py 5 2 --year 2025         # specify the year
python3 main.py 3 1 --force-download    # re-downloads even if a local file exists.
python3 main.py 3 1 --input XX    # overrides the input file. 
python3 main.py 3 1 --session    # overrides the `AOC_SESSION` env var.
```


- `read_text(path)`: read a file and strip trailing newline.
- `lines(raw, keep_empty=False, strip=True)`: split lines with optional stripping.
- `numbers(raw)`, `ints_per_line(raw, sep=None)`: parse integers.
- `split_sections(raw)`: break on blank lines.
- `grid(raw, convert=str)`: turn text into a 2D grid.
- `chunks(seq, size)`, `pairwise(iterable)`: simple grouping helpers.
- `read_input_for_day(day)`: convenience reader for `dayXX/input.txt`.
