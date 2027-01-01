# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""283. Move Zeroes (Added Dec 24 2026).

Given an integer array nums, move all 0's to the end of it while maintaining the relative order of the non-zero
elements.

Note that you must do this in-place without making a copy of the array.

Example 1:
Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]

Example 2:
Input: nums = [0]
Output: [0]

Constraints:
- 1 <= nums.length <= 10^4
- -2^31 <= nums[i] <= 2^31 - 1
"""


def move_zeroes(nums: list[int]) -> None:
  """Move all zeros to the end of nums in-place."""
  last = 0
  for idx in range(len(nums)):
    if nums[idx] != 0:
      nums[last], nums[idx] = nums[idx], nums[last]
      last += 1


if __name__ == "__main__":
  nums_one = [0, 1, 0, 3, 12]
  move_zeroes(nums_one)
  assert nums_one == [1, 3, 12, 0, 0]
  nums_two = [0, 4, 2, 3, 4, 1, 0, 0, 8]
  move_zeroes(nums_two)
  assert nums_two == [4, 2, 3, 4, 1, 8, 0, 0, 0]

"""
Space Complexity : O(1). Only constant space is used.

Time Complexity: O(n).
"""
