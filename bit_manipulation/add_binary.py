# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""67. Add Binary (Added Dec 15 2026).

Given two binary strings a and b, return their sum as a binary string.

Example 1:
Input: a = "11", b = "1"
Output: "100"

Example 2:
Input: a = "1010", b = "1011"
Output: "10101"

Constraints:
- 1 <= a.length, b.length <= 10^4
- a and b consist only of '0' or '1' characters.
- Each string does not contain leading zeros except for the zero itself.
"""


def add_binary(a: str, b: str) -> str:
  """Return the sum of two binary strings using digit-by-digit addition."""
  a_reverse, b_reverse = a[::-1], b[::-1]
  longer, shorter = a_reverse, b_reverse
  if len(b) > len(a):
    longer, shorter = b_reverse, a_reverse
  carry, new_sum = 0, ""
  for idx in range(len(longer)):
    total = int(longer[idx]) if idx >= len(shorter) else int(longer[idx]) + int(shorter[idx])
    new_sum = new_sum + "0" if (total + carry) % 2 == 0 else new_sum + "1"
    carry = 0 if total + carry <= 1 else 1
  new_sum += "1" if carry == 1 else ""
  return new_sum[::-1]


def add_binary_alternative(a: str, b: str) -> str:
  """Return the sum of two binary strings using bitwise operations."""
  x, y = int(a, 2), int(b, 2)
  while y:
    answer = x ^ y
    carry = (x & y) << 1
    x, y = answer, carry
  return f"{x:b}"


if __name__ == "__main__":
  assert add_binary("1010", "1011") == "10101"
  assert add_binary("11", "1") == "100"
  assert add_binary_alternative("1010", "1011") == "10101"
  assert add_binary_alternative("11", "1") == "100"

"""
Complexity Analysis
For the first solution:
Time complexity: O(max(N,M)), where N and M are lengths of the input strings a and b.
Space complexity: O(max(N,M)) to keep the answer.

For the second solution:
Time complexity: O(N+M), where N and M are lengths of the input strings a and b.
Space complexity: O(max(N,M)) to keep the answer.
"""
