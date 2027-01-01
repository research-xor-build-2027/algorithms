# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""383. Ransom Note (Added Dec 15 2026).

Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from
magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.

Example 1:
Input: ransomNote = "a", magazine = "b"
Output: false

Example 2:
Input: ransomNote = "aa", magazine = "ab"
Output: false

Example 3:
Input: ransomNote = "aa", magazine = "aab"
Output: true

Constraints:
- 1 <= ransomNote.length, magazine.length <= 10^5
- ransomNote and magazine consist of lowercase English letters.
"""


def can_construct(ransom_note: str, magazine: str) -> bool:
  """Return whether ransom_note can be built from the letters in magazine."""
  counter = {}
  for char in ransom_note:
    counter[char] = counter[char] + 1 if char in counter else 1
  for key, values in counter.items():
    if key not in magazine or (key in magazine and values > magazine.count(key)):
      return False
  return True


if __name__ == "__main__":
  assert not can_construct("a", "b")
  assert not can_construct("aa", "ab")
  assert can_construct("aa", "aab")
  assert can_construct("abcdefghijkabcdefghijk", "abcdefghijkabcdefghijkabc")
  assert not can_construct("abcdefghijkabcdefgh", "abcdefghijkabcdefg")
