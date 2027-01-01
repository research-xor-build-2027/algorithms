# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""271. Encode and Decode Strings (Added Dec 28 2026).

Design an algorithm to encode a list of strings to a string. The encoded string is then sent over the network and is
decoded back to the original list of strings.

Machine 1 (sender) has the function:

  string encode(vector<string> strs) {
    // ... your code
    return encoded_string;
  }

Machine 2 (receiver) has the function:

  vector<string> decode(string s) {
    //... your code
    return strs;
  }

So Machine 1 does:

  string encoded_string = encode(strs);

and Machine 2 does:

  vector<string> strs2 = decode(encoded_string);

strs2 in Machine 2 should be the same as strs in Machine 1.

Implement the encode and decode methods.

You are not allowed to solve the problem using any serialize methods (such as eval).

Example 1:
Input: dummy_input = ["Hello","World"]
Output: ["Hello","World"]
Explanation:
Machine 1:
Codec encoder = new Codec();
String msg = encoder.encode(strs);
Machine 1 ---msg---> Machine 2

Machine 2:
Codec decoder = new Codec();
String[] strs = decoder.decode(msg);

Example 2:
Input: dummy_input = [""]
Output: [""]

Constraints:
- 1 <= strs.length <= 200
- 0 <= strs[i].length <= 200
- strs[i] contains any possible characters out of 256 valid ASCII characters.

Follow up: Could you write a generalized algorithm to work on any possible set of characters?
"""


class Codec:
  """Encode a list of strings as one string by prefixing each with its length and '#'."""

  @staticmethod
  def encode(strs: list[str]) -> str:
    """Encodes a list of strings to a single string.

    Returns:
    The length-prefixed encoding of strs
    """
    encoded = ""
    for string in strs:
      length = len(string)
      encoded += str(length) + "#" + string
    return encoded

  @staticmethod
  def decode(s: str) -> list[str]:
    """Decodes a single string to a list of strings.

    Returns:
    The list of strings that was encoded into s
    """
    decoded_strings = []
    start = 0
    while start < len(s):
      end = start
      while s[end] != "#":
        end += 1
      number = int(s[start:end])
      end += 1
      decoded_strings.append(s[end : end + number])
      start = end + number

    return decoded_strings


if __name__ == "__main__":
  codec = Codec()
  assert codec.decode(codec.encode(["Hello", "World"])) == ["Hello", "World"]
