# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""17. Letter Combinations of a Phone Number
Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.

A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.

Example 1:
Input: digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]

Example 2:
Input: digits = "2"
Output: ["a","b","c"]

Constraints:
1 <= digits.length <= 4
digits[i] is a digit in the range ['2', '9'].
"""


def letter_combinations(digits: str) -> list[str]:
  """Return the letter combinations."""
  mapping = {
      "2": ["a", "b", "c"],
      "3": ["d", "e", "f"],
      "4": ["g", "h", "i"],
      "5": ["j", "k", "l"],
      "6": ["m", "n", "o"],
      "7": ["p", "q", "r", "s"],
      "8": ["t", "u", "v"],
      "9": ["w", "x", "y", "z"]
  }
  if len(digits) == 0:
      return []

  def backtrack(idx: int, path: str, combinations: list[str]) -> None:
    if len(path) == len(digits):
      combinations.append(path)
      return
    letters = mapping[digits[idx]]
    for letter in letters:
      path += letter
      backtrack(idx + 1, path, combinations)
      path = path[:len(path) - 1]
  combinations = []
  backtrack(0, "", combinations)
  return combinations


if __name__ == "__main__":
  assert letter_combinations("23") == ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
  assert letter_combinations("2") == ["a", "b", "c"]

"""
Time complexity: O(4^N * N), where N is the length of digits.
Space complexity: O(N), where N is the length of digits.
"""
