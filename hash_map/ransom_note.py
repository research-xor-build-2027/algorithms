"""
383. Ransom Note (Added Dec 15 2026)
Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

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
1 <= ransomNote.length, magazine.length <= 105
ransomNote and magazine consist of lowercase English letters.
"""


def can_construct(ransomNote: str, magazine: str) -> bool:
  counter = {}
  for char in ransomNote:
    counter[char] = counter[char] + 1 if char in counter else 1
  for key, values in counter.items():
    if key not in magazine or (
      key in magazine and values > magazine.count(key)
    ):
      return False
  return True


if __name__ == "__main__":
  assert can_construct("a", "b") == False
  assert can_construct("aa", "ab") == False
  assert can_construct("aa", "aab") == True
  assert (
    can_construct("abcdefghijkabcdefghijk", "abcdefghijkabcdefghijkabc") == True
  )
  assert can_construct("abcdefghijkabcdefgh", "abcdefghijkabcdefg") == False
