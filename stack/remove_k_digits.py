# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""402. Remove K Digits (Added Dec 16 2026).

Given string num representing a non-negative integer num, and an integer k, return the smallest possible integer after
removing k digits from num.

Example 1:
Input: num = "1432219", k = 3
Output: "1219"
Explanation: Remove the three digits 4, 3, and 2 to form the new number 1219 which is the smallest.

Example 2:
Input: num = "10200", k = 1
Output: "200"
Explanation: Remove the leading 1 and the number is 200. Note that the output must not contain leading zeroes.

Example 3:
Input: num = "10", k = 2
Output: "0"
Explanation: Remove all the digits from the number and it is left with nothing which is 0.

Constraints:
- 1 <= k <= num.length <= 10^5
- num consists of only digits.
- num does not have any leading zeros except for the zero itself.
"""


def remove_k_digits(num: str, k: int) -> str:
  """Return the smallest number left after removing k digits from num."""
  if k == len(num):
    return "0"
  stack = []
  for char in num:
    while k and stack and stack[-1] > char:
      stack.pop()
      k -= 1
    stack.append(char)
  stack = stack[:-k] if k else stack
  result = "".join(stack).lstrip("0")
  return result or "0"


if __name__ == "__main__":
  assert remove_k_digits("1432219", 3) == "1219"
  assert remove_k_digits("120836125209383484562351250483275623", 9) == "9383484562351250483275623"
"""
Time complexity : O(N). Although there are nested loops, the inner loop is bounded to be run at most k times globally.
Space complexity : O(N). We have a stack which would hold all the input digits in the worst case.
"""
