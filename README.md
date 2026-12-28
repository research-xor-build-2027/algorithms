# algorithms
Algorithmic challenges, data structure problems, optimization problems, computational puzzles

Python solutions to LeetCode-style problems, grouped by technique. Each solution has a Google-style docstring
with the problem statement, and every solution is checked against sample cases in `data.csv`.

## Problems

| Folder | Problem | File |
| --- | --- | --- |
| `binary_search` | 153. Find Minimum in Rotated Sorted Array | `find_minimum_rotated_sorted_array.py` |
| `binary_search` | 1201. Ugly Number III | `ugly_number_three.py` |
| `bit_manipulation` | 67. Add Binary | `add_binary.py` |
| `bit_manipulation` | 89. Gray Code | `gray_code.py` |
| `breadth_first_search` | 1992. Find All Groups of Farmland | `find_all_groups.py` |
| `breadth_first_search` | 279. Perfect Squares | `perfect_squares.py` |
| `dynamic_programming` | 91. Decode Ways | `decode_ways.py` |
| `general_counting` | 2262. Total Appeal of a String | `total_appeal_of_string.py` |
| `hash_map` | 299. Bulls and Cows | `bulls_cows.py` |
| `hash_map` | 491. Non-decreasing Subsequences | `non_decreasing_subsequence.py` |
| `hash_map` | 383. Ransom Note | `ransom_note.py` |
| `heap` | 347. Top K Frequent Elements | `top_k_frequent_elements.py` |
| `linked_list` | 19. Remove Nth Node From End of List | `remove_nth_node.py` |
| `list_array` | 283. Move Zeroes | `move_zeros.py` |
| `sorting` | 75. Sort Colors | `sort_colors.py` |
| `sorting` | 280. Wiggle Sort | `wiggle_sort.py` |
| `stack` | 402. Remove K Digits | `remove_k_digits.py` |

## Project layout

```
.
├── <topic>/              # One folder per technique, one file per problem
├── _general.py           # Shared test helpers (ListNode, linked-list builders, list comparisons)
├── data.csv              # Test cases: function,input,output
├── time_complexity.py    # Runs every solution against data.csv and prints its run time
└── pyproject.toml        # Ruff configuration
```

## Requirements

- Python 3.10+ (developed on 3.13)
- `numpy` and `pandas` (used by `time_complexity.py`)
- [`ruff`](https://docs.astral.sh/ruff/) for linting and formatting

```bash
pip install numpy pandas ruff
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
