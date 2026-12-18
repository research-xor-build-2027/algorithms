import timeit
import csv
import pandas as pd
import numpy as np
import json


from binary_search.ugly_number_three import nth_ugly_number
from binary_search.find_minimum_rotated_sorted_array import find_min
from hash_map.bulls_cows import get_hint
from hash_map.non_decreasing_subsequence import find_sequence
from hash_map.ransom_note import can_construct
from heap.top_k_frequent_elements import top_k_frequent
from linked_list.remove_nth_node import remove_nth_from_end
from bit_manipulation.add_binary import add_binary
from bit_manipulation.gray_code import gray_code
from breadth_first_search.find_all_groups import find_farmland
from breadth_first_search.perfect_squares import num_squares
from stack.remove_k_digits import remove_k_digits
from dynamic_programming.decode_ways import num_decodings

try:
  from ._general import ListNode, compare_two_linked_list, compare_two_lists, compare_two_lists_nested
except ImportError:
  from _general import ListNode, compare_two_linked_list, compare_two_lists, compare_two_lists_nested


def run_test_ugly_number_three(df: pd.DataFrame) -> None:
  start_time = timeit.default_timer()
  for idx, row in df.iterrows():
    arr = np.array(json.loads(row["input"]), dtype=int)
    assert nth_ugly_number(arr[0], arr[1], arr[2], arr[3]) == int(row["output"])
  end_time = timeit.default_timer()
  print("The time took to run nth_ugly_number is", end_time - start_time)


def run_test_find_min():
  start_time = timeit.default_timer()
  assert find_min([11, 13, 15, 17]) == 11
  end_time = timeit.default_timer()
  print("The time took to run find_min is", end_time - start_time)


def run_test_bulls_cows():
  start_time = timeit.default_timer()
  assert get_hint("1123", "0111") == "1A1B"
  end_time = timeit.default_timer()
  print("The time took to run bulls_cows is", end_time - start_time)


def run_non_decreasing_subsequence():
  start_time = timeit.default_timer()
  assert (
    compare_two_lists_nested(
      find_sequence([4, 6, 7, 7]), [[7, 7], [4, 6], [4, 7, 7], [6, 7], [6, 7, 7], [4, 6, 7], [4, 6, 7, 7], [4, 7]]
    )
    == True
  )
  end_time = timeit.default_timer()
  print("The time took to run non_decreasing_subsequence is", end_time - start_time)


def run_test_ransom_note():
  start_time = timeit.default_timer()
  assert can_construct("abcdefghijkabcdefgh", "abcdefghijkabcdefg") == False
  end_time = timeit.default_timer()
  print("The time took to run ransom_note is", end_time - start_time)


def run_test_top_k_frequent_element():
  start_time = timeit.default_timer()
  assert top_k_frequent([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2) == [1, 2]
  end_time = timeit.default_timer()
  print("The time took to run top_k_frequent_element is", end_time - start_time)


def run_test_remove_nth_node():
  start_time = timeit.default_timer()
  example_two = ListNode(2)
  example_two_result = None
  assert remove_nth_from_end(example_two, 1) == example_two_result
  end_time = timeit.default_timer()
  print("The time took to run remove_nth_node is", end_time - start_time)


def run_test_add_binary():
  start_time = timeit.default_timer()
  assert add_binary("1010", "1011") == "10101"
  end_time = timeit.default_timer()
  print("The time took to run add_binary is", end_time - start_time)


def run_test_gray_code():
  start_time = timeit.default_timer()
  assert gray_code(2) == [0, 1, 3, 2]
  end_time = timeit.default_timer()
  print("The time took to run gray_code is", end_time - start_time)


def run_test_find_farmland():
  start_time = timeit.default_timer()
  assert find_farmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]) == [[0, 0, 0, 0], [1, 1, 2, 2]]
  end_time = timeit.default_timer()
  print("The time took to run find_farmland is", end_time - start_time)


def run_test_num_squares():
  start_time = timeit.default_timer()
  assert num_squares(12) == 3
  end_time = timeit.default_timer()
  print("The time took to run num_squares is", end_time - start_time)


def run_test_remove_k_digits():
  start_time = timeit.default_timer()
  assert remove_k_digits("120836125209383484562351250483275623", 9) == "9383484562351250483275623"
  end_time = timeit.default_timer()
  print("The time took to remove_k_digits is", end_time - start_time)


def run_test_decode_ways():
  start_time = timeit.default_timer()
  assert num_decodings("226") == 3
  end_time = timeit.default_timer()
  print("The time took to decode_ways is", end_time - start_time)


if __name__ == "__main__":
  df = pd.read_csv("data.csv", names=["function", "input", "output"])
  run_test_ugly_number_three(df[df["function"] == "nth_ugly_number"])
  run_test_find_min()
  run_test_bulls_cows()
  run_non_decreasing_subsequence()
  run_test_ransom_note()
  run_test_remove_nth_node()
  run_test_top_k_frequent_element()
  run_test_add_binary()
  run_test_gray_code()
  run_test_find_farmland()
  run_test_num_squares()
  run_test_remove_k_digits()
  run_test_decode_ways()
