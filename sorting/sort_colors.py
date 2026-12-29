# Copyright (c) 2026 Greg Soh. All rights reserved.

"""75. Sort Colors (Added Dec 27 2026).

Given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are
adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.

Example 1:
Input: nums = [2,0,2,1,1,0]
Output: [0,0,1,1,2,2]
Explanation: The array has two 0s, two 1s, and two 2s. Sorting them in-place places all 0s first, then all 1s, then all
2s.

Example 2:
Input: nums = [2,0,1]
Output: [0,1,2]
Explanation: The array has one each of 0, 1, and 2, arranged in-place in the order 0, 1, 2.

Constraints:
- n == nums.length
- 1 <= n <= 300
- nums[i] is either 0, 1, or 2.
"""


def sort_colors(nums: list[int]) -> None:
    """Sorting colors in-place."""
    p0 = curr = 0
    p2 = len(nums) - 1
    value_two = 2

    while curr <= p2:
      if nums[curr] == 0:
          nums[p0], nums[curr] = nums[curr], nums[p0]
          p0 += 1
          curr += 1
      elif nums[curr] == value_two:
          nums[curr], nums[p2] = nums[p2], nums[curr]
          p2 -= 1
      else:
          curr += 1


if __name__ == "__main__":
  nums_one = [0, 1, 2, 2, 1, 0]
  sort_colors(nums_one)
  assert nums_one == [0, 0, 1, 1, 2, 2]
  nums_two = [0, 0, 1, 1, 1, 2, 2, 0]
  sort_colors(nums_two)
  assert nums_two == [0, 0, 0, 1, 1, 1, 2, 2]
'''
Time complexity : O(N) since it's one pass along the array of length N.

Space complexity : O(1) since it's a constant space solution.
'''
