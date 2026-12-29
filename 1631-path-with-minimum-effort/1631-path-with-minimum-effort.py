import heapq


class Solution:
    def minimumEffortPath(self, heights):
        row = len(heights)
        col = len(heights[0])

        distance = [[float("inf")] * col for _ in range(row)]
        distance[0][0] = 0
        pri_queue = [(0, 0, 0)]
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        while pri_queue:
            eff, i, j = heapq.heappop(pri_queue)
            if eff > distance[i][j]:
                continue
            if i == row - 1 and j == col - 1:
                return eff

            for u, v in directions:
                new_i, new_j = i + u, j + v
                if 0 <= new_i < row and 0 <= new_j < col:
                    diff = abs(heights[new_i][new_j] - heights[i][j])
                    new_eff = max(eff, diff)
                    if new_eff < distance[new_i][new_j]:
                        distance[new_i][new_j] = new_eff
                        heapq.heappush(pri_queue, (new_eff, new_i, new_j))

        return 0