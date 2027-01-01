# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""91. Decode Ways (Added Dec 16 2026).

You have intercepted a secret message encoded as a string of numbers. The message is decoded via the following mapping:
- "1" -> 'A'
- "2" -> 'B'
- ...
- "25" -> 'Y'
- "26" -> 'Z'

However, while decoding the message, you realize that there are many different ways you can decode the message because
some codes are contained in other codes ("2" and "5" vs "25").

For example, "11106" can be decoded into:
- "AAJF" with the grouping (1, 1, 10, 6)
- "KJF" with the grouping (11, 10, 6)
- The grouping (1, 11, 06) is invalid because "06" is not a valid code (only "6" is valid).

Note: there may be strings that are impossible to decode.

Given a string s containing only digits, return the number of ways to decode it. If the entire string cannot be decoded
in any valid way, return 0.

The test cases are generated so that the answer fits in a 32-bit integer.

Example 1:
Input: s = "12"
Output: 2
Explanation: "12" could be decoded as "AB" (1 2) or "L" (12).

Example 2:
Input: s = "226"
Output: 3
Explanation: "226" could be decoded as "BZ" (2 26), "VF" (22 6), or "BBF" (2 2 6).

Example 3:
Input: s = "06"
Output: 0
Explanation: "06" cannot be mapped to "F" because of the leading zero ("6" is different from "06"). In this case, the
string is not a valid encoding, so return 0.

Constraints:
- 1 <= s.length <= 100
- s contains only digits and may contain leading zero(s).
"""

import string


def num_decodings(s: str) -> int:
  """Return the number of ways to decode the digit string s."""
  num_alpha = {str(i): letter for i, letter in enumerate(string.ascii_uppercase, start=1)}
  array = [0 for _ in range(len(s))]
  if s[0] in num_alpha:
    array[0] = 1
  for idx in range(1, len(s), 1):
    if s[idx : idx + 1] in num_alpha:
      array[idx] = array[idx - 1]
    if s[idx - 1 : idx + 1] <= "26" and s[idx - 1 : idx + 1] >= "10":
      array[idx] += 1 if idx == 1 else array[idx - 2]
  return array[-1]


if __name__ == "__main__":
  expected_one = 3
  assert num_decodings("226") == expected_one

"""
Time Complexity: O(N), where N is length of the string. We iterate the length of dp array which is N+1.

Space Complexity: O(N). The length of the DP array.
"""
