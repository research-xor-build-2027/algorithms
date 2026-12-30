# Copyright (c) 2026 Greg Soh. All rights reserved.

"""2053. Kth Distinct String in an Array.
A distinct string is a string that is present only once in an array.

Given an array of strings arr, and an integer k, return the kth distinct string present in arr. If there are fewer than k distinct strings, return an empty string "".

Note that the strings are considered in the order in which they appear in the array.

Example 1:
Input: arr = ["d","b","c","b","c","a"], k = 2
Output: "a"
Explanation:
The only distinct strings in arr are "d" and "a".
"d" appears 1st, so it is the 1st distinct string.
"a" appears 2nd, so it is the 2nd distinct string.
Since k == 2, "a" is returned.

Example 2:
Input: arr = ["aaa","aa","a"], k = 1
Output: "aaa"
Explanation:
All strings in arr are distinct, so the 1st string "aaa" is returned.

Example 3:
Input: arr = ["a","b","a"], k = 3
Output: ""
Explanation:
The only distinct string is "b". Since there are fewer than 3 distinct strings, we return an empty string "".

Constraints:
1 <= k <= arr.length <= 1000
1 <= arr[i].length <= 5
arr[i] consists of lowercase English letters.
"""


def kth_distinct(arr: list[str], k: int) -> str:
  """Return k distinct string."""
  counter = {}
  array = []
  for element in arr:
      if element in counter:
          if counter[element] == 1:
              array.remove(element)
          counter[element] += 1
      else:
          counter[element] = 1
          array.append(element)
  return array[k - 1] if len(array) >= k else ""


if __name__ == "__main__":
  assert kth_distinct(["d", "b", "c", "b", "c", "a"], 2) == "a"
  empty_string = ""
  assert kth_distinct(["a", "b", "a"], 3) == empty_string

"""
Time complexity: O(N)
Space complexity: O(N)
"""
