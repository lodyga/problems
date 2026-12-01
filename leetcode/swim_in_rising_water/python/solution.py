import heapq


class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        """
        Time complexity: O(n2logn)
        Auxiliary space complexity: O(n2)
        Tags:
            DS: heap, array (matrix)
            A: greedy, Dijkstra
        """
        ROWS = len(grid)
        COLS = len(grid[0])
        DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))

        visited = [[False] * COLS for _ in range(ROWS)]
        res = grid[0][0]

        water_heap = []
        # heap((water_level, row, col))
        heapq.heappush(water_heap, (res, 0, 0))
        visited[0][0] = True

        while water_heap:
            water_level, row, col = heapq.heappop(water_heap)
            res = max(res, water_level)

            if (row, col) == (ROWS - 1, COLS - 1):
                return res

            for (dr, dc) in DIRECTIONS:
                r = row + dr
                c = col + dc

                if (
                    r in (-1, ROWS)
                    or c in (-1, COLS)
                    or visited[r][c]
                ):
                    continue

                heapq.heappush(water_heap, (grid[r][c], r, c))
                visited[r][c] = True

        return -1


print(Solution().swimInWater([[0, 2], [1, 3]]) == 3)
print(Solution().swimInWater([[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]]) == 16)
print(Solution().swimInWater([[3, 2], [0, 1]]) == 3)
