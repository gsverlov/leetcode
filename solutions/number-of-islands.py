# Number of Islands
# https://leetcode.com/problems/number-of-islands/

from collections import deque
class Solution:
    def bfs(self, grid, matrix, tup):
            queue = deque()
            queue.append(tup)
            while queue:
                node = queue.popleft()
                for x in matrix[node]:
                    if grid[x[0]][x[1]] == "1":
                        queue.append(x)
                        grid[x[0]][x[1]] = "v"
    def numIslands(self, grid: List[List[str]]) -> int:
        matrix = {}

        row = len(grid)
        print(row)
        col = len(grid[0])
        print(col)

        for i in range(row):
            for j in range(col):
                matrix[(i, j)] = []
                if grid[i][j] == "1":
                    if i+1 < row:
                        if grid[i+1][j] == "1":
                            matrix[(i, j)].append((i+1, j))
                    if i-1 >=0:
                        if grid[i-1][j] == "1":
                            matrix[(i, j)].append((i-1, j))
                    if j + 1 <col:
                        if grid[i][j+1] == "1":
                            matrix[(i, j)].append((i, j+1))
                    if j-1 >= 0:
                        if grid[i][j-1] == "1":
                            matrix[(i, j)].append((i, j-1))
        print(matrix)
        count = 0
        for i in range(row):
            for j in range(col):
                if grid[i][j] == "1":
                    count+=1
                    self.bfs(grid, matrix, (i, j))
        return count
