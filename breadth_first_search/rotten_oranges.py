# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""994. Rotten Oranges (Added Dec 29 2026).

You are given an m x n grid where each cell can have one of three values:

0 representing an empty cell,
1 representing a fresh orange, or
2 representing a rotten orange.
Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.

Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return
-1.

Example 1:
Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
Output: 4

Example 2:
Input: grid = [[2,1,1],[0,1,1],[1,0,1]]
Output: -1
Explanation: The orange in the bottom left corner (row 2, column 0) is never rotten, because rotting only happens
4-directionally.

Example 3:
Input: grid = [[0,2]]
Output: 0
Explanation: Since there are already no fresh oranges at minute 0, the answer is just 0.

Constraints:
m == grid.length
n == grid[i].length
1 <= m, n <= 10
grid[i][j] is 0, 1, or 2.
"""


def oranges_rotting(grid: list[list[int]]) -> int:
  """Return the number of steps required for all oranges to be rotten."""
  fresh, rotten = 1, 2
  rows, cols = len(grid), len(grid[0])
  queue = [(0, idx, idx2) for idx in range(rows) for idx2 in range(cols) if grid[idx][idx2] == rotten]
  latest_time_stamp = 0
  while queue:
    time_stamp, x, y = queue.pop(0)
    for item in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
      x_delta, y_delta = item
      new_x, new_y = x + x_delta, y + y_delta
      if 0 <= new_x < rows and 0 <= new_y < cols and grid[new_x][new_y] == fresh:
        grid[new_x][new_y] = rotten
        queue.append((time_stamp + 1, new_x, new_y))
    if len(queue) == 0:
      latest_time_stamp = time_stamp
  return -1 if any(fresh in row for row in grid) else latest_time_stamp


if __name__ == "__main__":
  expected_one = 4
  assert oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]) == expected_one
  expected_two = -1
  assert oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == expected_two
  expected_three = 0
  assert oranges_rotting([[0, 2]]) == expected_three

"""
Time Complexity: O(NM), where NxM is the size of the grid.

Space complexity: Space Complexity: O(NM), where N is the size of the grid.
In the worst case, the grid is filled with rotten oranges. As a result, the queue would be initialized with all the cells in the grid.
"""
