# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""Time each algorithm against sample inputs and print how long it took."""

import json
import timeit

import numpy as np
import pandas as pd

from _general import compare_two_linked_list
from _general import compare_two_lists
from _general import compare_two_lists_nested
from _general import python_list_to_linked_list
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


def run_test_reverse_integer(df: pd.DataFrame) -> None:
  """Time reverse_integer on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    assert reverse_integer(int(row["input"])) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run reverse_integer is", end_time - start_time)


def run_test_find_min_rotated_sorted_array(df: pd.DataFrame) -> None:
  """Time run_test_find_min_rotated_sorted_array on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    assert find_min_rotated_sorted_array(arr) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run find_min_rotated_sorted_array is", end_time - start_time)


def run_test_square_root(df: pd.DataFrame) -> None:
  """Time run_test_square_root on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    assert square_root(int(row["input"])) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run square_root is", end_time - start_time)


def run_test_ugly_number_three(df: pd.DataFrame) -> None:
  """Time run_test_ugly_number_three on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    assert nth_ugly_number(arr[0], arr[1], arr[2], arr[3]) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run nth_ugly_number is", end_time - start_time)


def run_test_add_binary(df: pd.DataFrame) -> None:
  """Time add_binary on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=object)
    assert add_binary(str(arr[0]), str(arr[1])) == str(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run add_binary is", end_time - start_time)


def run_test_gray_code(df: pd.DataFrame) -> None:
  """Time run_test_gray_code on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = int(row["input"])
    output = np.array(json.loads(row["output"]), dtype=int)
    assert compare_two_lists(gray_code(arr), output)
  end_time = timeit.default_timer()
  print("The time took to run gray_code is", end_time - start_time)


def run_test_find_farmland(df: pd.DataFrame) -> None:
  """Time run_test_find_farmland on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    output = np.array(json.loads(row["output"]), dtype=int)
    assert np.array_equal(np.array(find_farmland(arr)), output)
  end_time = timeit.default_timer()
  print("The time took to run find_farmland is", end_time - start_time)


def run_test_num_squares(df: pd.DataFrame) -> None:
  """Time run_test_num_squares on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    assert num_squares(int(row["input"])) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run num_squares is", end_time - start_time)


def run_test_rotten_oranges(df: pd.DataFrame) -> None:
  """Time run_test_rotten_oranges on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    assert oranges_rotting(arr) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to rotten_oranges is", end_time - start_time)


def run_test_encode_decode_string(df: pd.DataFrame) -> None:
  """Time encode_decode on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = json.loads(row["input"])
    codec = Codec()
    encoded_string = codec.encode(arr)
    assert encoded_string == str(row["output"])
    assert codec.decode(encoded_string) == arr
  end_time = timeit.default_timer()
  print("The time took to run encode_decode is", end_time - start_time)


def run_test_decode_ways(df: pd.DataFrame) -> None:
  """Time run_test_decode_ways on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    assert num_decodings(str(row["input"])) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to decode_ways is", end_time - start_time)


def run_test_paint_house(df: pd.DataFrame) -> None:
  """Time run_test_paint_house on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    assert min_cost(json.loads(row["input"])) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run_test_paint_house is", end_time - start_time)


def run_test_appeal_sum(df: pd.DataFrame) -> None:
  """Time run_test_appeal_sum on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    assert appeal_sum(str(row["input"])) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run appeal_sum is", end_time - start_time)


def run_test_bulls_cows(df: pd.DataFrame) -> None:
  """Time run_test_bulls_cows on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    assert get_hint(str(arr[0]), str(arr[1])) == str(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run bulls_cows is", end_time - start_time)


def run_test_confusing_number(df: pd.DataFrame) -> None:
  """Time run_test_confusing_number on sample inputs."""
  start_time = timeit.default_timer()
  df["output"] = df["output"].map({"True": True, "False": False})
  for _, row in df.iterrows():
    assert confusing_number(int(row["input"])) == row["output"]
  end_time = timeit.default_timer()
  print("The time took to run confusing_number is", end_time - start_time)


def run_test_k_distinct_string(df: pd.DataFrame) -> None:
  """Time run_test_k_distinct_string on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = json.loads(row["input"])
    output = row["output"]
    if pd.isna(output):
      output = ""
    assert kth_distinct(arr[:-1], int(arr[-1])) == str(output)
  end_time = timeit.default_timer()
  print("The time took to run k distinct string is", end_time - start_time)


def run_test_non_decreasing_subsequence(df: pd.DataFrame) -> None:
  """Time run_test_non_decreasing_subsequence on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    output = np.array(json.loads(row["output"]), dtype=object)
    assert compare_two_lists_nested(find_sequence(arr), list(output))
  end_time = timeit.default_timer()
  print("The time took to run non_decreasing_subsequence is", end_time - start_time)


def run_test_ransom_note(df: pd.DataFrame) -> None:
  """Time run_test_ransom_note on sample inputs."""
  start_time = timeit.default_timer()
  df["output"] = df["output"].map({"True": True, "False": False})
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=str)
    assert can_construct(arr[0], arr[1]) == row["output"]
  end_time = timeit.default_timer()
  print("The time took to run ransom_note is", end_time - start_time)


def run_test_top_k_frequent_element(df: pd.DataFrame) -> None:
  """Time run_test_top_k_frequent_element on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    output = np.array(json.loads(row["output"]), dtype=int)
    assert compare_two_lists(top_k_frequent(arr[:-1], arr[-1]), output)
  end_time = timeit.default_timer()
  print("The time took to run top_k_frequent_element is", end_time - start_time)


def run_test_remove_nth_node(df: pd.DataFrame) -> None:
  """Time run_test_remove_nth_node on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    output = np.array(json.loads(row["output"]), dtype=int)
    assert compare_two_linked_list(
      remove_nth_from_end(python_list_to_linked_list(arr[:-1]), int(arr[-1])),
      python_list_to_linked_list(output),
      len(output),
    )
  end_time = timeit.default_timer()
  print("The time took to run remove_nth_node is", end_time - start_time)


def run_test_move_zeroes(df: pd.DataFrame) -> None:
  """Time remove_zeroes on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = json.loads(row["input"])
    output = json.loads(row["output"])
    move_zeroes(arr)
    assert arr == output
  end_time = timeit.default_timer()
  print("The time took to move_zeroes is", end_time - start_time)


def run_test_sort_colors(df: pd.DataFrame) -> None:
  """Time run_test_sort_colors on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = json.loads(row["input"])
    output = json.loads(row["output"])
    sort_colors(arr)
    assert arr == output
  end_time = timeit.default_timer()
  print("The time took to sort_colors is", end_time - start_time)


def run_test_wiggle_sort(df: pd.DataFrame) -> None:
  """Time wiggle_sort on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = json.loads(row["input"])
    wiggle_sort(arr)
    assert check_wiggle_sort(arr)
  end_time = timeit.default_timer()
  print("The time took to wiggle_sort is", end_time - start_time)


def run_test_remove_k_digits(df: pd.DataFrame) -> None:
  """Time run_test_remove_k_digits on sample inputs."""
  start_time = timeit.default_timer()
  for _, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    assert remove_k_digits(str(arr[0]), arr[1]) == str(row["output"])
  end_time = timeit.default_timer()
  print("The time took to remove_k_digits is", end_time - start_time)


if __name__ == "__main__":
  df = pd.read_csv("data.csv", names=["function", "input", "output"])
  # basic_operations
  run_test_reverse_integer(df[df["function"] == "reverse_integer"])
  # binary_search
  run_test_find_min_rotated_sorted_array(df[df["function"] == "find_min_rotated_sorted_array"])
  run_test_ugly_number_three(df[df["function"] == "nth_ugly_number"])
  run_test_square_root(df[df["function"] == "square_root"])
  # bit_manipulation
  run_test_add_binary(df[df["function"] == "add_binary"])
  run_test_gray_code(df[df["function"] == "gray_code"])
  # design
  run_test_encode_decode_string(df[df["function"] == "encode_decode"])
  # breadth_first_search
  run_test_find_farmland(df[df["function"] == "find_farmland"])
  run_test_num_squares(df[df["function"] == "num_squares"])
  run_test_rotten_oranges(df[df["function"] == "rotten_oranges"])
  # dynamic_programming
  run_test_decode_ways(df[df["function"] == "num_decodings"])
  run_test_paint_house(df[df["function"] == "paint_house"])
  # general counting
  run_test_appeal_sum(df[df["function"] == "appeal_sum"])
  # hashmap
  run_test_bulls_cows(df[df["function"] == "bulls_and_cows"])
  run_test_confusing_number(df[df["function"] == "confusing_number"])
  run_test_k_distinct_string(df[df["function"] == "k_distinct_string"])
  run_test_non_decreasing_subsequence(df[df["function"] == "non_decreasing_subsequence"])
  run_test_ransom_note(df[df["function"] == "ransom_note"])
  # heap
  run_test_top_k_frequent_element(df[df["function"] == "top_k_frequent"])
  # linked_list
  run_test_remove_nth_node(df[df["function"] == "remove_nth_from_end"])
  # list
  run_test_move_zeroes(df[df["function"] == "move_zeroes"])
  # sorting
  run_test_sort_colors(df[df["function"] == "sorting_algo_one"])
  run_test_wiggle_sort(df[df["function"] == "wiggle_sort"])
  # stack
  run_test_remove_k_digits(df[df["function"] == "remove_k_digits"])
