# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""299. Bulls and Cows (Added Dec 15 2026).

You are playing the Bulls and Cows game with your friend.

You write down a secret number and ask your friend to guess what the number is. When your friend makes a guess, you
provide a hint with the following info:
- The number of "bulls", which are digits in the guess that are in the correct position.
- The number of "cows", which are digits in the guess that are in your secret number but are located in the wrong
  position. Specifically, the non-bull digits in the guess that could be rearranged such that they become bulls.

Given the secret number secret and your friend's guess guess, return the hint for your friend's guess.

The hint should be formatted as "xAyB", where x is the number of bulls and y is the number of cows. Note that both
secret and guess may contain duplicate digits.

Example 1:
Input: secret = "1807", guess = "7810"
Output: "1A3B"
Explanation: Bulls are connected with a '|' and cows are underlined:
"1807"
  |
"7810"

Example 2:
Input: secret = "1123", guess = "0111"
Output: "1A1B"
Explanation: Bulls are connected with a '|' and cows are underlined:
"1123"        "1123"
  |      or     |
"0111"        "0111"
Note that only one of the two unmatched 1s is counted as a cow since the non-bull digits can only be rearranged to allow
one 1 to be a bull.

Constraints:
- 1 <= secret.length, guess.length <= 1000
- secret.length == guess.length
- secret and guess consist of digits only.
"""


def get_hint(secret: str, guess: str) -> str:
  """Return the bulls-and-cows hint for guess against secret."""
  bulls = sum(a == b for a, b in zip(secret, guess, strict=True))
  total_count = sum(min(secret.count(x), guess.count(x)) for x in set(secret))
  cows = total_count - bulls
  return f"{bulls}A{cows}B"


if __name__ == "__main__":
  assert get_hint("1123", "0111") == "1A1B"
  assert get_hint("1807", "7810") == "1A3B"

"""
Time complexity: O(N)
Space complexity: O(1)
"""
