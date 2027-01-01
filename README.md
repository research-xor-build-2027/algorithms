# algorithms
Implementations covering graph algorithms, dynamic programming, search and optimization, core data structures, and computational puzzles, with complexity analysis for each. Source code available upon request.

Python solutions to problems, grouped by technique. Each solution has a Google-style docstring with the problem statement, and every solution is checked against sample cases in `data.csv`.

## Example Problems

| Folder | Problem | File |
| --- | --- | --- |
| `binary_search` | Find Minimum in Rotated Sorted Array | `find_minimum_rotated_sorted_array.py` |
| `bit_manipulation` | Add Binary | `add_binary.py` |
| `breadth_first_search` | Find All Groups of Farmland | `find_all_groups.py` |
| `dynamic_programming` | Decode Ways | `decode_ways.py` |
| `general_counting` | Total Appeal of a String | `total_appeal_of_string.py` |

## Project layout

```
.
├── <topic>/              # One folder per technique, one file per problem
├── _general.py           # Shared test helpers
├── data.csv              # Test cases
├── time_complexity.py    
└── pyproject.toml        # Ruff configuration
```

## Requirements

- Python 3.10+ (developed on 3.13)
- `numpy` and `pandas` (used by `time_complexity.py`)
- [`ruff`](https://docs.astral.sh/ruff/) for linting and formatting

```bash
pip3 install numpy pandas ruff
```

## CLI Usage
Format the code:
```bash
ruff check --fix .
```

Run the test suite:
```bash
python3 {fileName}.py
```

Every solution file has its own `__main__` block, e.g. `python3 sorting/wiggle_sort.py`.

To run every solution against `data.csv` and print timings, run from the repo root:
```bash
python3 time_complexity.py
```

## Adding a problem

1. Add `<topic>/<problem_name>.py` with a docstring giving the problem number, title and statement.
2. Add test rows to `data.csv` as `function,"<input JSON>",<expected output>`.
3. Add a `run_test_<name>` function in `time_complexity.py` and call it from the `__main__` block, using the
   same `function` label as in `data.csv`.
4. Run `ruff check --fix .` and `python3 time_complexity.py`.

## Code style

Ruff is set up in `pyproject.toml` with every rule enabled (`select = ["ALL"]`, preview mode on), 2-space
indentation, 120-character lines, double quotes, one import per line, and Google-style docstrings.

## License

MIT. See [LICENSE](LICENSE).
