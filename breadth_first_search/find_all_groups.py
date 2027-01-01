# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""1992. Find All Groups of Farmland (Added Dec 14 2026).

You are given a 0-indexed m x n binary matrix land where a 0 represents a hectare of forested land and a 1 represents a
hectare of farmland.

To keep the land organized, there are designated rectangular areas of hectares that consist entirely of farmland. These
rectangular areas are called groups. No two groups are adjacent, meaning farmland in one group is not four-directionally
adjacent to another farmland in a different group.

land can be represented by a coordinate system where the top left corner of land is (0, 0) and the bottom right corner
of land is (m-1, n-1). Find the coordinates of the top left and bottom right corner of each group of farmland. A group
of farmland with a top left corner at (r1, c1) and a bottom right corner at (r2, c2) is represented by the 4-length
array [r1, c1, r2, c2].

Return a 2D array containing the 4-length arrays described above for each group of farmland in land. If there are no
groups of farmland, return an empty array. You may return the answer in any order.

Example 1:
Input: land = [[1,0,0],[0,1,1],[0,1,1]]
Output: [[0,0,0,0],[1,1,2,2]]
Explanation:
The first group has a top left corner at land[0][0] and a bottom right corner at land[0][0].
The second group has a top left corner at land[1][1] and a bottom right corner at land[2][2].

Example 2:
Input: land = [[1,1],[1,1]]
Output: [[0,0,1,1]]
Explanation: The first group has a top left corner at land[0][0] and a bottom right corner at land[1][1].

Example 3:
Input: land = [[0]]
Output: []
Explanation: There are no groups of farmland.

Constraints:
- m == land.length
- n == land[i].length
- 1 <= m, n <= 300
- land consists of only 0's and 1's.
- Groups of farmland are rectangular in shape.
"""

directions = [(-1, 0), (0, -1), (0, 1), (1, 0)]


def within_farm(x: int, y: int, n: int, m: int) -> bool:
  """Return whether (x, y) lies inside an n x m grid."""
  return 0 <= x < n and 0 <= y < m


def bfs(q: list[()], land: list[list[int]], visited: list[list[bool]]) -> tuple:
  """Return the last cell visited while flood-filling a farmland group from q."""
  curr = (0, 0)
  while q:
    curr = q.pop(0)
    x, y = curr

    for dx, dy in directions:
      new_x, new_y = x + dx, y + dy
      if within_farm(new_x, new_y, len(land), len(land[0])) and not visited[new_x][new_y] and land[new_x][new_y] == 1:
        visited[new_x][new_y] = True
        q.append((new_x, new_y))
  return curr


def find_farmland(land: list[list[int]]) -> list[list[int]]:
  """Return the top-left and bottom-right corners of each farmland group."""
  visited = [[False] * len(land[0]) for _ in range(len(land))]
  solution = []

  for row1 in range(len(land)):
    for col1 in range(len(land[0])):
      if land[row1][col1] == 1 and not visited[row1][col1]:
        q = [(row1, col1)]
        visited[row1][col1] = True
        last = bfs(q, land, visited)
        solution.append([row1, col1, last[0], last[1]])
  return solution


if __name__ == "__main__":
  assert find_farmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]) == [[0, 0, 0, 0], [1, 1, 2, 2]]
  assert find_farmland([[1, 1], [1, 1]]) == [[0, 0, 1, 1]]
  assert find_farmland([[0]]) == []

"""
Time complexity: O(M⋅N)
We will iterate over each cell in the matrix at most once because of the visited array. All other helper functions like
isWithinFarm are O(1). Hence, the total time complexity is O(M⋅N).

Space complexity: O(M⋅N)
The array visited is of size M⋅N, also there will be space consumed by the queue that can be equal to M*N if all cells
are 1 in the matrix. Apart from this, there is also array ans, but the space used to store the result isn't considered
as part of the space complexity. Hence, the total space complexity is O(M⋅N)
"""
