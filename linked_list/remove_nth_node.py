# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""19. Remove Nth Node From End of List (Added Dec 13 2026).

Given the head of a linked list, remove the nth node from the end of the list and return its head.

Example 1:
Input: head = [1,2,3,4,5], n = 2
Output: [1,2,3,5]

Example 2:
Input: head = [1], n = 1
Output: []

Example 3:
Input: head = [1,2], n = 1
Output: [1]

Constraints:
- The number of nodes in the list is sz.
- 1 <= sz <= 30
- 0 <= Node.val <= 100
- 1 <= n <= sz
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _general import ListNode
from _general import compare_two_linked_list


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
  """Return the head of the list after removing its nth node from the end."""
  count = 0
  curr = head
  while curr:
    count += 1
    curr = curr.next
  index = count - n

  if index == 0:
    return head.next or None

  curr_new = head
  for _ in range(index - 1):
    curr_new = curr_new.next
  curr_new.next = curr_new.next.next
  return head


if __name__ == "__main__":
  example_two = ListNode(2)
  example_two_result = None
  example_three_node_2 = ListNode(2)
  example_three_node_1 = ListNode(1, example_three_node_2)
  example_three_result = ListNode(1)
  assert remove_nth_from_end(example_two, 1) == example_two_result
  assert compare_two_linked_list(remove_nth_from_end(example_three_node_1, 1), example_three_result, 1)

"""
Time complexity : O(L).
The algorithm makes two traversal of the list, first to calculate list length L and second to find the (L-n) th node.
There are 2L-n operations and time complexity is O(L).

Space complexity : O(1).
We only used constant extra space.

Note: The one-pass algorithm uses two pointers.
"""
