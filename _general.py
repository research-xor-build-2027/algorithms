from collections import Counter


class ListNode:
  def __init__(self, val=0, next=None):
    self.val = val
    self.next = next


def compare_two_linked_list(one: ListNode | None, two: ListNode | None, n: int) -> bool:
  curr_one, curr_two = one, two
  if not curr_one and not curr_two:
    return True
  for _ in range(n):
    if curr_one.val != curr_two.val:
      return False
    curr_one = curr_one.next
    curr_two = curr_two.next
  return True


def compare_two_lists(one: list, two: list, check_duplicates: bool = False) -> bool:
  if check_duplicates:
    return Counter(one) == Counter(two)  # duplicates matter
  else:
    return set(one) == set(two)  # duplicates do not matter


def compare_two_lists_nested(one: [list], two: [list]) -> bool:
  is_equal = Counter(map(tuple, one)) == Counter(map(tuple, two))
  return is_equal
