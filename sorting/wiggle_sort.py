# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""280. Wiggle Sort (Added Dec 28 2026).

Given an integer array nums, reorder it such that nums[0] <= nums[1] >= nums[2] <= nums[3].

You may assume the input array always has a valid answer.

Example 1:
Input: nums = [3,5,2,1,6,4]
Output: [3,5,1,6,2,4]
Explanation: [1,6,2,5,3,4] is also accepted.

Example 2:
Input: nums = [6,6,5,6,3,8]
Output: [6,6,5,6,3,8]

Constraints:
- 1 <= nums.length <= 5 * 10^4
- 0 <= nums[i] <= 10^4
- It is guaranteed that there will be an answer for the given input nums.
"""


def wiggle_sort(nums: list[int]) -> None:
  """Do not return anything, modify nums in-place instead."""
  for idx in range(len(nums) - 1):
    a, b = nums[idx], nums[idx + 1]
    if (a > b and not idx % 2) or (a < b and idx % 2):
      nums[idx], nums[idx + 1] = b, a


def check_wiggle_sort(nums: list[int]) -> bool:
  """Return True if nums satisfies nums[0] <= nums[1] >= nums[2] <= nums[3] ..."""
  return all(nums[idx] <= nums[idx + 1] if idx % 2 == 0 else nums[idx] >= nums[idx + 1] for idx in range(len(nums) - 1))


if __name__ == "__main__":
  nums_one = [3, 5, 2, 1, 6, 4]
  wiggle_sort(nums_one)
  assert check_wiggle_sort(nums_one)
  nums_two = [6, 6, 5, 6, 3, 8]
  wiggle_sort(nums_two)
  assert check_wiggle_sort(nums_two)

"""
Time complexity: O(n)
Space complexity: O(1)
"""
