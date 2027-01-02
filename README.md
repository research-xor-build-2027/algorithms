# algorithms
Implementations covering graph algorithms, dynamic programming, search and optimization, core data structures, and computational puzzles, with complexity analysis for each. Source code available upon request.

Python solutions to problems, grouped by technique. Each solution has a Google-style docstring
with the problem statement, and every solution is checked by pytest against sample cases in `tests/data.csv`.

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
├── _general.py           # Shared test helpers (ListNode, linked-list builders, list comparisons)
├── tests/
│   ├── data.csv          # Test cases: function,input,output
│   └── test_cases.py     # Pytest suite: one parametrized test per solution, one case per data.csv row
└── pyproject.toml        # Ruff and pytest configuration
```

## Requirements

- Python 3.10+ (developed on 3.13)
- `numpy` and [`pytest`](https://docs.pytest.org/) for the test suite
- [`ruff`](https://docs.astral.sh/ruff/) for linting and formatting

```bash
pip3 install numpy pytest ruff
```

## CLI Usage
Format the code:
```bash
ruff check --fix .
```

Run the test suite from the repo root (so pytest picks up the config in `pyproject.toml`):
```bash
pytest                                        # every case
pytest -v                                     # one line per case
pytest -k reverse_integer                     # only tests for specific functions
pytest tests/test_cases.py::test_square_root  # a single test function
pytest --durations=0                          # show how long each case took
```

If `pytest` is not on your PATH, use `python3 -m pytest` instead.

Every solution file also has its own `__main__` block, e.g. `python3 sorting/wiggle_sort.py`.

## Adding a problem

1. Add `<topic>/<problem_name>.py` with a docstring giving the problem number, title and statement.
2. Add test rows to `tests/data.csv` as `function,"<input JSON>",<expected output>`.
3. Add a `test_<name>` function in `tests/test_cases.py`, parametrized with `cases("<function label>")` using
   the same `function` label as in `data.csv`.
4. Run `ruff check --fix .` and `pytest`.

## Code style

Ruff is set up in `pyproject.toml` with every rule enabled (`select = ["ALL"]`, preview mode on), 2-space
indentation, 120-character lines, double quotes, one import per line, and Google-style docstrings.

## License

MIT. See [LICENSE](LICENSE).
