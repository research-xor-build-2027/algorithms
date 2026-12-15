import timeit

from binary_search.ugly_number_three import nth_ugly_number
from hash_map.bulls_cows import get_hint
from hash_map.ransom_note import can_construct
from heap.top_k_frequent_elements import top_k_frequent
from linked_list.remove_nth_node import remove_nth_from_end
from bit_manipulation.add_binary import add_binary

try:
  from ._general import ListNode, compare_two_linked_list, compare_two_lists
except ImportError:
  from _general import ListNode, compare_two_linked_list, compare_two_lists


def run_test_ugly_number_three():
  start_time = timeit.default_timer()
  assert nth_ugly_number(1000, 24, 120, 60) == 19992
  end_time = timeit.default_timer()
  print("The time took to run nth_ugly_number is", end_time - start_time)


def run_test_remove_nth_node():
  start_time = timeit.default_timer()
  example_two = ListNode(2)
  example_two_result = None
  assert remove_nth_from_end(example_two, 1) == example_two_result
  end_time = timeit.default_timer()
  print("The time took to run remove_nth_node is", end_time - start_time)


def run_test_bulls_cows():
  start_time = timeit.default_timer()
  assert get_hint("1123", "0111") == "1A1B"
  end_time = timeit.default_timer()
  print("The time took to run bulls_cows is", end_time - start_time)


def run_test_top_k_frequent_element():
  start_time = timeit.default_timer()
  assert top_k_frequent([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2) == [1, 2]
  end_time = timeit.default_timer()
  print("The time took to run top_k_frequent_element is", end_time - start_time)


def run_test_ransom_note():
  start_time = timeit.default_timer()
  assert can_construct("abcdefghijkabcdefgh", "abcdefghijkabcdefg") == False
  end_time = timeit.default_timer()
  print("The time took to run ransom_note is", end_time - start_time)


def run_test_add_binary():
  start_time = timeit.default_timer()
  assert add_binary("1010", "1011") == "10101"
  end_time = timeit.default_timer()
  print("The time took to run add_binary is", end_time - start_time)


if __name__ == "__main__":
  run_test_ugly_number_three()
  run_test_remove_nth_node()
  run_test_bulls_cows()
  run_test_top_k_frequent_element()
  run_test_ransom_note()
  run_test_add_binary()
