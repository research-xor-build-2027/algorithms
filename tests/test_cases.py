# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""Run each algorithm against the sample inputs in data.csv.

Use `pytest --durations=0` to see how long each case took.
"""

import csv
import json
from collections import defaultdict
from pathlib import Path

import numpy as np
import pytest

from _general import compare_two_linked_list
from _general import compare_two_lists
from _general import compare_two_lists_nested
from _general import python_list_to_linked_list
from backtracking.letter_combinations import letter_combinations
from basic_operations.reverse_integer import reverse_integer
from binary_search.find_minimum_rotated_sorted_array import find_min_rotated_sorted_array
from binary_search.square_root import square_root
from binary_search.ugly_number_three import nth_ugly_number
from bit_manipulation.add_binary import add_binary
from bit_manipulation.gray_code import gray_code
from breadth_first_search.find_all_groups import find_farmland
from breadth_first_search.perfect_squares import num_squares
from breadth_first_search.rotten_oranges import oranges_rotting
from design.encode_decode_string import Codec
from dynamic_programming.decode_ways import num_decodings
from dynamic_programming.paint_house import min_cost
from general_counting.fuel_station import can_complete_circuit
from general_counting.total_appeal_of_string import appeal_sum
from hash_map.bulls_cows import get_hint
from hash_map.confusing_number import confusing_number
from hash_map.k_distinct_string import kth_distinct
from hash_map.non_decreasing_subsequence import find_sequence
from hash_map.ransom_note import can_construct
from heap.top_k_frequent_elements import top_k_frequent
from linked_list.remove_nth_node import remove_nth_from_end
from list_array.move_zeros import move_zeroes
from sorting.sort_colors import sort_colors
from sorting.wiggle_sort import check_wiggle_sort
from sorting.wiggle_sort import wiggle_sort
from stack.remove_k_digits import remove_k_digits

DATA = Path(__file__).resolve().parent / "data.csv"


def _load() -> dict[str, list[tuple[str, str]]]:
  """Read data.csv once and group its rows by function name.

  Returns:
        Mapping of function name to its (input, output) rows.
  """
  grouped = defaultdict(list)
  with DATA.open(newline="") as f:
    for r in csv.DictReader(f):
      grouped[r["function"]].append((r["input"], r["output"]))
  return dict(grouped)


_CASES = _load()


def cases(label: str) -> list[tuple[str, str]]:
  """Return the (input, output) rows in data.csv for label, raising if there are none.

  Raises:
        ValueError: If data.csv has no rows for label.
  """
  rows = _CASES.get(label)
  if not rows:
    msg = f"no rows in data.csv for {label!r}"
    raise ValueError(msg)
  return list(rows)


# backtracking
@pytest.mark.parametrize(("inp", "out"), cases("letter_combinations"))
def test_letter_combinations(inp: str, out: str) -> None:
  """letter_combinations matches data.csv."""
  output = json.loads(out)
  assert compare_two_lists(letter_combinations(str(inp)), output)


# basic_operations
@pytest.mark.parametrize(("inp", "out"), cases("reverse_integer"))
def test_reverse_integer(inp: str, out: str) -> None:
  """reverse_integer matches data.csv."""
  assert reverse_integer(int(inp)) == int(out)


# binary_search
@pytest.mark.parametrize(("inp", "out"), cases("find_min_rotated_sorted_array"))
def test_find_min_rotated_sorted_array(inp: str, out: str) -> None:
  """find_min_rotated_sorted_array matches data.csv."""
  arr = np.array(json.loads(inp), dtype=int)
  assert find_min_rotated_sorted_array(arr) == int(out)


@pytest.mark.parametrize(("inp", "out"), cases("nth_ugly_number"))
def test_ugly_number_three(inp: str, out: str) -> None:
  """nth_ugly_number matches data.csv."""
  arr = np.array(json.loads(inp), dtype=int)
  assert nth_ugly_number(arr[0], arr[1], arr[2], arr[3]) == int(out)


@pytest.mark.parametrize(("inp", "out"), cases("square_root"))
def test_square_root(inp: str, out: str) -> None:
  """square_root matches data.csv."""
  assert square_root(int(inp)) == int(out)


# bit_manipulation
@pytest.mark.parametrize(("inp", "out"), cases("add_binary"))
def test_add_binary(inp: str, out: str) -> None:
  """add_binary matches data.csv."""
  arr = np.array(json.loads(inp), dtype=object)
  assert add_binary(str(arr[0]), str(arr[1])) == out


@pytest.mark.parametrize(("inp", "out"), cases("gray_code"))
def test_gray_code(inp: str, out: str) -> None:
  """gray_code matches data.csv."""
  output = np.array(json.loads(out), dtype=int)
  assert compare_two_lists(gray_code(int(inp)), output)


# design
@pytest.mark.parametrize(("inp", "out"), cases("encode_decode"))
def test_encode_decode_string(inp: str, out: str) -> None:
  """Codec encodes to the data.csv output and decodes back to the input."""
  arr = json.loads(inp)
  codec = Codec()
  encoded_string = codec.encode(arr)
  assert encoded_string == out
  assert codec.decode(encoded_string) == arr


# breadth_first_search
@pytest.mark.parametrize(("inp", "out"), cases("find_farmland"))
def test_find_farmland(inp: str, out: str) -> None:
  """find_farmland matches data.csv."""
  arr = np.array(json.loads(inp), dtype=int)
  output = np.array(json.loads(out), dtype=int)
  assert np.array_equal(np.array(find_farmland(arr)), output)


@pytest.mark.parametrize(("inp", "out"), cases("num_squares"))
def test_num_squares(inp: str, out: str) -> None:
  """num_squares matches data.csv."""
  assert num_squares(int(inp)) == int(out)


@pytest.mark.parametrize(("inp", "out"), cases("rotten_oranges"))
def test_rotten_oranges(inp: str, out: str) -> None:
  """oranges_rotting matches data.csv."""
  arr = np.array(json.loads(inp), dtype=int)
  assert oranges_rotting(arr) == int(out)


# dynamic_programming
@pytest.mark.parametrize(("inp", "out"), cases("num_decodings"))
def test_decode_ways(inp: str, out: str) -> None:
  """num_decodings matches data.csv."""
  assert num_decodings(inp) == int(out)


@pytest.mark.parametrize(("inp", "out"), cases("paint_house"))
def test_paint_house(inp: str, out: str) -> None:
  """min_cost matches data.csv."""
  assert min_cost(json.loads(inp)) == int(out)


# general_counting
@pytest.mark.parametrize(("inp", "out"), cases("can_complete_circuit"))
def test_can_complete_circuit(inp: str, out: str) -> None:
  """can_complete_circuit matches data.csv."""
  inputs = json.loads(inp)
  assert can_complete_circuit(inputs[0], inputs[1]) == int(out)


@pytest.mark.parametrize(("inp", "out"), cases("appeal_sum"))
def test_appeal_sum(inp: str, out: str) -> None:
  """appeal_sum matches data.csv."""
  assert appeal_sum(inp) == int(out)


# hash_map
@pytest.mark.parametrize(("inp", "out"), cases("bulls_and_cows"))
def test_bulls_cows(inp: str, out: str) -> None:
  """get_hint matches data.csv."""
  arr = np.array(json.loads(inp), dtype=int)
  assert get_hint(str(arr[0]), str(arr[1])) == out


@pytest.mark.parametrize(("inp", "out"), cases("confusing_number"))
def test_confusing_number(inp: str, out: str) -> None:
  """confusing_number matches data.csv."""
  assert confusing_number(int(inp)) == (out == "True")


@pytest.mark.parametrize(("inp", "out"), cases("k_distinct_string"))
def test_k_distinct_string(inp: str, out: str) -> None:
  """kth_distinct matches data.csv (an empty output means no such string)."""
  arr = json.loads(inp)
  assert kth_distinct(arr[:-1], int(arr[-1])) == out


@pytest.mark.parametrize(("inp", "out"), cases("non_decreasing_subsequence"))
def test_non_decreasing_subsequence(inp: str, out: str) -> None:
  """find_sequence matches data.csv, ignoring order."""
  arr = np.array(json.loads(inp), dtype=int)
  output = np.array(json.loads(out), dtype=object)
  assert compare_two_lists_nested(find_sequence(arr), list(output))


@pytest.mark.parametrize(("inp", "out"), cases("ransom_note"))
def test_ransom_note(inp: str, out: str) -> None:
  """can_construct matches data.csv."""
  arr = np.array(json.loads(inp), dtype=str)
  assert can_construct(arr[0], arr[1]) == (out == "True")


# heap
@pytest.mark.parametrize(("inp", "out"), cases("top_k_frequent"))
def test_top_k_frequent_element(inp: str, out: str) -> None:
  """top_k_frequent matches data.csv, ignoring order."""
  arr = np.array(json.loads(inp), dtype=int)
  output = np.array(json.loads(out), dtype=int)
  assert compare_two_lists(top_k_frequent(arr[:-1], arr[-1]), output)


# linked_list
@pytest.mark.parametrize(("inp", "out"), cases("remove_nth_from_end"))
def test_remove_nth_node(inp: str, out: str) -> None:
  """remove_nth_from_end matches data.csv."""
  arr = np.array(json.loads(inp), dtype=int)
  output = np.array(json.loads(out), dtype=int)
  assert compare_two_linked_list(
    remove_nth_from_end(python_list_to_linked_list(arr[:-1]), int(arr[-1])),
    python_list_to_linked_list(output),
    len(output),
  )


# list_array
@pytest.mark.parametrize(("inp", "out"), cases("move_zeroes"))
def test_move_zeroes(inp: str, out: str) -> None:
  """move_zeroes matches data.csv."""
  arr = json.loads(inp)
  move_zeroes(arr)
  assert arr == json.loads(out)


# sorting
@pytest.mark.parametrize(("inp", "out"), cases("sorting_algo_one"))
def test_sort_colors(inp: str, out: str) -> None:
  """sort_colors matches data.csv."""
  arr = json.loads(inp)
  sort_colors(arr)
  assert arr == json.loads(out)


@pytest.mark.parametrize(("inp", "_out"), cases("wiggle_sort"))
def test_wiggle_sort(inp: str, _out: str) -> None:
  """wiggle_sort leaves every data.csv input in wiggle order."""
  arr = json.loads(inp)
  wiggle_sort(arr)
  assert check_wiggle_sort(arr)


# stack
@pytest.mark.parametrize(("inp", "out"), cases("remove_k_digits"))
def test_remove_k_digits(inp: str, out: str) -> None:
  """remove_k_digits matches data.csv."""
  arr = np.array(json.loads(inp), dtype=int)
  assert remove_k_digits(str(arr[0]), arr[1]) == out
