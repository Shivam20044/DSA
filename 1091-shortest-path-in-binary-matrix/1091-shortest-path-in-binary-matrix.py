from collections import deque


class Solution(object):
    def shortestPathBinaryMatrix(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        row = len(grid)
        col = len(grid[0])

        if grid[0][0] == 1 or grid[row - 1][col - 1] == 1:
            return -1

        distance = [[float("inf")] * col for _ in range(row)]
        distance[0][0] = 1
        queue = deque([(1, 0, 0)])
        directions = [
            (0, 1), (1, 1), (1, 0), (1, -1),
            (0, -1), (-1, -1), (-1, 0), (-1, 1),
        ]

        while queue:
            dis, i, j = queue.popleft()
            if i == row - 1 and j == col - 1:
                return dis
            for u, v in directions:
                new_i, new_j = i + u, j + v
                if new_i < 0 or new_j < 0 or new_i == row or new_j == col:
                    continue
                if grid[new_i][new_j] == 1:
                    continue
                new_dis = dis + 1
                if new_dis < distance[new_i][new_j]:
                    distance[new_i][new_j] = new_dis
                    queue.append((new_dis, new_i, new_j))

        return -1
