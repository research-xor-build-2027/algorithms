# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""347. Top K Frequent Elements (Added Dec 15 2026).

Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any
order.

Example 1:
Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]

Example 2:
Input: nums = [1], k = 1
Output: [1]

Example 3:
Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2
Output: [1,2]

Constraints:
- 1 <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4
- k is in the range [1, the number of unique elements in the array].
- It is guaranteed that the answer is unique.

Follow up: Your algorithm's time complexity must be better than O(n log n), where n is the array's size.
"""

import sys
from heapq import heappop
from heapq import heappush
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _general import compare_two_lists


def top_k_frequent(nums: list[int], k: int) -> list[int]:
  """Return the k most frequent elements of nums."""
  counter = {}
  for num in nums:
    counter[num] = counter[num] + 1 if num in counter else 1

  heap_creation, result = [], []
  for key, value in counter.items():
    heappush(heap_creation, (-value, key))

  while k > 0:
    result.append(heappop(heap_creation)[1])
    k -= 1
  return result


if __name__ == "__main__":
  assert top_k_frequent([1, 2, 3, 4, 5, 5], 1) == [5]
  assert compare_two_lists(top_k_frequent([1, 2, 3, 4, 4, 5, 5, 5], 2), [4, 5])


"""
Time complexity : O(N+Nlogk) if k < N and O(1) in the particular case of N=k. That ensures time complexity to be better
than O(NlogN).
Space complexity : O(N+k) to store the hash map with not more N elements and a heap with k elements.
"""
