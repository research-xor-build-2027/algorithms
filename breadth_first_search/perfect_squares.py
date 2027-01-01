# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""279. Perfect Squares (Added Dec 18 2026).

Given an integer n, return the least number of perfect square numbers that sum to n.

A perfect square is an integer that is the square of an integer; in other words, it is the product of some integer with
itself. For example, 1, 4, 9, and 16 are perfect squares while 3 and 11 are not.

Example 1:
Input: n = 12
Output: 3
Explanation: 12 = 4 + 4 + 4.

Example 2:
Input: n = 13
Output: 2
Explanation: 13 = 4 + 9.

Constraints:
- 1 <= n <= 10^4
"""


def num_squares(n: int) -> int:
  """Return the least number of perfect squares that sum to n."""
  min_number = 0
  queue = {n}
  while queue:
    min_number += 1
    queue_copy = queue.copy()
    for remainder in queue_copy:
      for element in range(1, int(remainder**0.5) + 1, 1):
        square_element = element**2
        if remainder == square_element:
          return min_number
        if remainder < square_element:
          break
        queue.add(remainder - square_element)
  return min_number


if __name__ == "__main__":
  expected_one = 3
  assert num_squares(12) == expected_one
  expected_two = 2
  assert num_squares(26) == expected_two
  expected_three = 2
  assert num_squares(50) == expected_three
  expected_four = 3
  assert num_squares(54) == expected_four
"""
def isSquare(self, n: int) -> bool:
    sq = int(math.sqrt(n))
    return sq*sq == n

def numSquares(self, n: int) -> int:
    # four-square and three-square theorems
    while (n & 3) == 0:
        n >>= 2      # reducing the 4^k factor from number
    if (n & 7) == 7: # mod 8
        return 4

    if self.isSquare(n):
        return 1
    # check if the number can be decomposed into sum of two squares
    for i in range(1, int(n**(0.5)) + 1):
        if self.isSquare(n - i*i):
            return 2
    # bottom case from the three-square theorem
    return 3
"""
