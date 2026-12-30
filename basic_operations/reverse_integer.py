# Copyright (c) 2026 Greg Soh. All rights reserved.

"""7. Reverse Integer (Added Dec 30).
Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range [-231, 231 - 1], then return 0.

Assume the environment does not allow you to store 64-bit integers (signed or unsigned).

Example 1:
Input: x = 123
Output: 321

Example 2:
Input: x = -123
Output: -321

Example 3:
Input: x = 120
Output: 21

Constraints:
-231 <= x <= 231 - 1
"""


def reverse_integer(x: int) -> int:
  """Return the reverse of a string."""
  sign = -1 if x < 0 else 1
  reverse, x = 0, abs(x)
  while x > 0:
      digit = x % 10
      x //= 10
      if reverse > (2**31 - 1 - digit) / 10:
          return 0
      reverse = reverse * 10 + digit
  return sign * reverse


if __name__ == "__main__":
  assert reverse_integer("1432219") == "9122341"
  assert reverse_integer("224") == "422"

"""
Time Complexity: O(log(x)).
Space Complexity: O(1).
"""
