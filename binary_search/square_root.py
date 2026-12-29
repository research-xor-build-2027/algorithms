# Copyright (c) 2026 Greg Soh. All rights reserved.

"""69. Sqrt(x) (Added Dec 29 2026).

Given a non-negative integer x, return the square root of x rounded down to the nearest integer. The returned integer should be non-negative as well.

You must not use any built-in exponent function or operator.

For example, do not use pow(x, 0.5) in c++ or x ** 0.5 in python.

Example 1:
Input: x = 4
Output: 2
Explanation: The square root of 4 is 2, so we return 2.

Example 2:
Input: x = 8
Output: 2
Explanation: The square root of 8 is 2.82842..., and since we round it down to the nearest integer, 2 is returned.

Constraints:
0 <= x <= 2**31 - 1
"""


def square_root(x: int) -> int:
  """Finds the square root.

  Returns:
    The maximum value such that the power is less than or equal than x.
  """
  low, high = 0, x // 2 + 1
  while low < high:
      mid = low + (high - low) // 2
      if mid * mid < x:
          low = mid + 1
      else:
          high = mid
  return low if low * low == x else low - 1


if __name__ == "__main__":
  expected_one = 1
  assert square_root(3) == expected_one
  expected_two = 2
  assert square_root(4) == expected_two
  expected_three = 2
  assert square_root(5) == expected_three
  expected_four = 3
  assert square_root(10) == expected_four
"""
Time complexity : O(logN).
Space complexity: O(1)
"""
