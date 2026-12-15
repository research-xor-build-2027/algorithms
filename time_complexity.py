import timeit

from linked_list._general import ListNode
from binary_search.ugly_number_three import nth_ugly_number
from hash_map.bulls_cows import get_hint
from linked_list.remove_nth_node import remove_nth_from_end


def run_test_ugly_number_three():
  start_time  = timeit.default_timer()
  assert nth_ugly_number(1000, 24, 120, 60) == 19992
  end_time  = timeit.default_timer()
  print("The time took to run nth_ugly_number is", end_time - start_time)

def run_test_remove_nth_node():
  start_time  = timeit.default_timer()
  example_two = ListNode(2)
  example_two_result = None
  assert remove_nth_from_end(example_two, 1) == example_two_result
  end_time  = timeit.default_timer()
  print("The time took to run remove_nth_node is", end_time - start_time)

def run_test_get_hint():
  start_time  = timeit.default_timer()
  assert get_hint("1123", "0111") == "1A1B"
  end_time  = timeit.default_timer()
  print("The time took to run get_hint is", end_time - start_time)

if __name__ == "__main__":
  run_test_ugly_number_three()
  run_test_remove_nth_node()
  run_test_get_hint()

