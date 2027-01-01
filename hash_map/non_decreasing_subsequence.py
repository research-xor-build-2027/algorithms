# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""491. Non-decreasing Subsequences (Added Dec 17 2026).

Given an integer array nums, return all the different possible non-decreasing subsequences of the given array with at
least two elements. You may return the answer in any order.

Example 1:
Input: nums = [4,6,7,7]
Output: [[4,6],[4,6,7],[4,6,7,7],[4,7],[4,7,7],[6,7],[6,7,7],[7,7]]

Example 2:
Input: nums = [4,4,3,2,1]
Output: [[4,4]]

Constraints:
- 1 <= nums.length <= 15
- -100 <= nums[i] <= 100
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _general import compare_two_lists_nested


def find_sequence(nums: list[int]) -> list[list[int]]:
  """Return all non-decreasing subsequences of nums with at least two elements."""
  dictionary, result = {}, [[]]
  for num in nums:
    start = dictionary.get(num, 0)
    dictionary[num] = len(result)
    result += [result[idx] + [num] for idx in range(start, len(result)) if not result[idx] or num >= result[idx][-1]]
  return [element for element in result if len(element) > 1]


if __name__ == "__main__":
  assert compare_two_lists_nested(
    find_sequence([4, 6, 7, 7]), [[7, 7], [4, 6], [4, 7, 7], [6, 7], [6, 7, 7], [4, 6, 7], [4, 6, 7, 7], [4, 7]]
  )
  assert compare_two_lists_nested(find_sequence([4, 4, 3, 2, 1]), [[4, 4]])
  assert compare_two_lists_nested(
    find_sequence([4, 5, 23, 2, 4, 43]),
    [
      [4, 5],
      [4, 23],
      [5, 23],
      [4, 5, 23],
      [4, 4],
      [2, 4],
      [4, 43],
      [5, 43],
      [4, 5, 43],
      [23, 43],
      [4, 23, 43],
      [5, 23, 43],
      [4, 5, 23, 43],
      [2, 43],
      [4, 4, 43],
      [2, 4, 43],
    ],
  )

"""
Note: This can also be resolved using back_tracking or bitmask.
  def find_subsequences_alternative_one(nums: List[int]) -> List[List[int]]:
    result = set()
    sequence = []

    def backtrack(index):
        # if we have checked all elements
        if index == len(nums):
            if len(sequence) >= 2:
                result.add(tuple(sequence))
            return
        # if the sequence remains increasing after appending nums[index]
        if not sequence or sequence[-1] <= nums[index]:
            # append nums[index] to the sequence
            sequence.append(nums[index])
            # call recursively
            backtrack(index + 1)
            # delete nums[index] from the end of the sequence
            sequence.pop()
        # call recursively not appending an element
        backtrack(index + 1)
    backtrack(0)
    return [list(x) for x in result]

  def find_subsequnces_alternative_two(nums: List[int]) -> List[List[int]]:
    n = len(nums)
    result = set()
    for bitmask in range(1, 1 << n):
        # build the sequence
        sequence = [nums[i] for i in range(n) if (bitmask >> i) & 1]
        # check if its length is at least 2, and it is increasing
        if len(sequence) >= 2 and all([sequence[i] <= sequence[i + 1]
                                      for i in range(len(sequence) - 1)]):
            result.add(tuple(sequence))
    return [list(x) for x in result]
"""
