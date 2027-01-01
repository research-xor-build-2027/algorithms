# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""Shared helpers used by the algorithm tests."""

from collections import Counter


class ListNode:
  """Singly linked list node."""

  def __init__(self, val: int = 0, next_node: "ListNode | None" = None) -> None:
    """Create a node holding val that points to next_node."""
    self.val = val
    self.next = next_node


def python_list_to_linked_list(arr: list[int]) -> ListNode | None:
  """Create a LinkedList from array.

  Returns:
  Start of the LinkedList
  """
  start = ListNode()
  current = start

  for val in arr:
    current.next = ListNode(val)
    current = current.next
  return start.next


def compare_two_linked_list(one: ListNode | None, two: ListNode | None, n: int) -> bool:
  """Return whether the first n nodes of two linked lists hold equal values."""
  curr_one, curr_two = one, two
  if not curr_one and not curr_two:
    return True
  for _ in range(n):
    if curr_one.val != curr_two.val:
      return False
    curr_one = curr_one.next
    curr_two = curr_two.next
  return True


def compare_two_lists(one: list, two: list, *, check_duplicates: bool = False) -> bool:
  """Return whether two lists hold the same elements, ignoring order."""
  if check_duplicates:
    return Counter(one) == Counter(two)  # duplicates matter
  return set(one) == set(two)  # duplicates do not matter


def compare_two_lists_nested(one: [list], two: [list]) -> bool:
  """Return whether two lists of lists hold the same inner lists, ignoring order."""
  return Counter(map(tuple, one)) == Counter(map(tuple, two))
