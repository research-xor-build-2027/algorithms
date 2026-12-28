# Copyright (c) 2026 Greg Soh. All rights reserved.

"""Time each algorithm against sample inputs and print how long it took."""

import json
import timeit

import numpy as np
import pandas as pd

from _general import ListNode
from _general import compare_two_lists
from _general import compare_two_lists_nested
from binary_search.find_minimum_rotated_sorted_array import find_min_rotated_sorted_array
from binary_search.ugly_number_three import nth_ugly_number
from bit_manipulation.add_binary import add_binary
from bit_manipulation.gray_code import gray_code
from breadth_first_search.find_all_groups import find_farmland
from breadth_first_search.perfect_squares import num_squares
from dynamic_programming.decode_ways import num_decodings
from general_counting.total_appeal_of_string import appeal_sum
from hash_map.bulls_cows import get_hint
from hash_map.non_decreasing_subsequence import find_sequence
from hash_map.ransom_note import can_construct
from heap.top_k_frequent_elements import top_k_frequent
from linked_list.remove_nth_node import remove_nth_from_end
from stack.remove_k_digits import remove_k_digits


def run_test_find_min_rotated_sorted_array(df: pd.DataFrame) -> None:
  """Time run_test_find_min_rotated_sorted_array on a sample input."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    assert find_min_rotated_sorted_array(arr) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run find_min_rotated_sorted_array is", end_time - start_time)


def run_test_ugly_number_three(df: pd.DataFrame) -> None:
  """Time ugly_number_three on a sample input."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    assert nth_ugly_number(arr[0], arr[1], arr[2], arr[3]) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run nth_ugly_number is", end_time - start_time)


def run_test_add_binary(df: pd.DataFrame) -> None:
  """Time add_binary on a sample input."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=object)
    assert add_binary(str(arr[0]), str(arr[1])) == str(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run add_binary is", end_time - start_time)


def run_test_gray_code(df: pd.DataFrame) -> None:
  """Time gray_code on a sample input."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = int(row["input"])
    output = np.array(json.loads(row["output"]), dtype=int)
    assert compare_two_lists(gray_code(arr), output)
  end_time = timeit.default_timer()
  print("The time took to run gray_code is", end_time - start_time)


def run_test_find_farmland(df: pd.DataFrame) -> None:
  """Time find_farmland on a sample input."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    output = np.array(json.loads(row["output"]), dtype=int)
    assert np.array_equal(np.array(find_farmland(arr)), output)
  end_time = timeit.default_timer()
  print("The time took to run find_farmland is", end_time - start_time)


def run_test_num_squares(df: pd.DataFrame) -> None:
  """Time num_squares on a sample input."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    assert num_squares(int(row["input"])) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run num_squares is", end_time - start_time)


def run_test_decode_ways(df: pd.DataFrame) -> None:
  """Time decode_ways on a sample input."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    assert num_decodings(str(row["input"])) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to decode_ways is", end_time - start_time)


def run_test_appeal_sum(df: pd.DataFrame) -> None:
  """Time appeal_sum on a sample input."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    assert appeal_sum(str(row["input"])) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run appeal_sum is", end_time - start_time)


def run_test_bulls_cows() -> None:
  """Time bulls_cows on a sample input."""
  start_time = timeit.default_timer()
  assert get_hint("1123", "0111") == "1A1B"
  end_time = timeit.default_timer()
  print("The time took to run bulls_cows is", end_time - start_time)


def run_non_decreasing_subsequence() -> None:
  """Time non_decreasing_subsequence on a sample input."""
  start_time = timeit.default_timer()
  assert compare_two_lists_nested(
    find_sequence([4, 6, 7, 7]), [[7, 7], [4, 6], [4, 7, 7], [6, 7], [6, 7, 7], [4, 6, 7], [4, 6, 7, 7], [4, 7]]
  )
  end_time = timeit.default_timer()
  print("The time took to run non_decreasing_subsequence is", end_time - start_time)


def run_test_ransom_note() -> None:
  """Time ransom_note on a sample input."""
  start_time = timeit.default_timer()
  assert not can_construct("abcdefghijkabcdefgh", "abcdefghijkabcdefg")
  end_time = timeit.default_timer()
  print("The time took to run ransom_note is", end_time - start_time)


def run_test_top_k_frequent_element() -> None:
  """Time top_k_frequent_element on a sample input."""
  start_time = timeit.default_timer()
  assert top_k_frequent([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2) == [1, 2]
  end_time = timeit.default_timer()
  print("The time took to run top_k_frequent_element is", end_time - start_time)


def run_test_remove_nth_node() -> None:
  """Time remove_nth_node on a sample input."""
  start_time = timeit.default_timer()
  example_two = ListNode(2)
  example_two_result = None
  assert remove_nth_from_end(example_two, 1) == example_two_result
  end_time = timeit.default_timer()
  print("The time took to run remove_nth_node is", end_time - start_time)


def run_test_remove_k_digits() -> None:
  """Time remove_k_digits on a sample input."""
  start_time = timeit.default_timer()
  assert remove_k_digits("120836125209383484562351250483275623", 9) == "9383484562351250483275623"
  end_time = timeit.default_timer()
  print("The time took to remove_k_digits is", end_time - start_time)


if __name__ == "__main__":
  df = pd.read_csv("data.csv", names=["function", "input", "output"])
  # binary_search
  run_test_find_min_rotated_sorted_array(df[df["function"] == "find_min_rotated_sorted_array"])
  run_test_ugly_number_three(df[df["function"] == "nth_ugly_number"])
  # bit_manipulation
  run_test_add_binary(df[df["function"] == "add_binary"])
  run_test_gray_code(df[df["function"] == "gray_code"])
  # breadth_first_search
  run_test_find_farmland(df[df["function"] == "find_farmland"])
  run_test_num_squares(df[df["function"] == "num_squares"])
  # dynamic_programming
  run_test_decode_ways(df[df["function"] == "num_decodings"])

  # general counting
  run_test_appeal_sum(df[df["function"] == "appeal_sum"])

  run_test_bulls_cows()
  run_non_decreasing_subsequence()
  run_test_ransom_note()
  run_test_remove_nth_node()
  run_test_top_k_frequent_element()
  run_test_remove_k_digits()
