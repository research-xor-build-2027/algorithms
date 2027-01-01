# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""2262. Total Appeal of A String (Added Dec 22 2026).

The appeal of a string is the number of distinct characters found in the string.

For example, the appeal of "abbca" is 3 because it has 3 distinct characters: 'a', 'b', and 'c'.

Given a string s, return the total appeal of all of its substrings.

A substring is a contiguous sequence of characters within a string.

Example 1:
Input: s = "abbca"
Output: 28
Explanation: The following are the substrings of "abbca":
- Substrings of length 1: "a", "b", "b", "c", "a" have an appeal of 1, 1, 1, 1, and 1 respectively. The sum is 5.
- Substrings of length 2: "ab", "bb", "bc", "ca" have an appeal of 2, 1, 2, and 2 respectively. The sum is 7.
- Substrings of length 3: "abb", "bbc", "bca" have an appeal of 2, 2, and 3 respectively. The sum is 7.
- Substrings of length 4: "abbc", "bbca" have an appeal of 3 and 3 respectively. The sum is 6.
- Substrings of length 5: "abbca" has an appeal of 3. The sum is 3.
The total sum is 5 + 7 + 7 + 6 + 3 = 28.

Example 2:
Input: s = "code"
Output: 20
Explanation: The following are the substrings of "code":
- Substrings of length 1: "c", "o", "d", "e" have an appeal of 1, 1, 1, and 1 respectively. The sum is 4.
- Substrings of length 2: "co", "od", "de" have an appeal of 2, 2, and 2 respectively. The sum is 6.
- Substrings of length 3: "cod", "ode" have an appeal of 3 and 3 respectively. The sum is 6.
- Substrings of length 4: "code" has an appeal of 4. The sum is 4.
The total sum is 4 + 6 + 6 + 4 = 20.

Constraints:
- 1 <= s.length <= 10^5
- s consists of lowercase English letters.
"""


def appeal_sum(s: str) -> int:
  """Returns number of distinct characters found in various substrings."""
  last = [-1] * 26
  answer = 0
  for idx in range(len(s)):
    char = ord(s[idx]) - ord("a")
    answer += (idx - last[char]) * (len(s) - idx)
    last[char] = idx
  return answer


if __name__ == "__main__":
  expected_abbca = 28
  assert appeal_sum("abbca") == expected_abbca
  expected_code = 20
  assert appeal_sum("code") == expected_code
  expected_teststring = 175
  assert appeal_sum("teststring") == expected_teststring
  expected_helloworld = 171
  assert appeal_sum("helloworld") == expected_helloworld

"""
Let n be the length of s, and let character_set=26 be the size of the character set.
Time complexity: O(n).

We traverse the string once.
Space complexity: O(character_set).
The array last stores the previous index of each character.
"""
