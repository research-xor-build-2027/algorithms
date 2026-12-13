import timeit

from binary_search.ugly_number_three import nth_ugly_number

if __name__ == "__main__":
  start_time  = timeit.default_timer()
  assert nth_ugly_number(1000, 24, 120, 60) == 19992
  end_time  = timeit.default_timer()
  print("The time took to run nth_ugly_number is", end_time - start_time)

