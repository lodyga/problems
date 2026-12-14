class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        """
        Time complexity: O(n2)
        Auxiliary space complexity: O(n2)
        Tags:
            DS: array (matrix)
            A: dfs, recursion
        """
        ROWS = len(grid)
        COLS = len(grid[0])
        DIRECTIONS = ((-1, 0), (1, 0), (0, -1), (0, 1))
        visited = grid.copy()

        def dfs(row, col):
            if (
                row == -1 or row == ROWS or
                col == -1 or col == COLS or
                visited[row][col] == 0
            ):
                return

            visited[row][col] = 0

            for (dr, dc) in DIRECTIONS:
                (r, c) = (row + dr, col + dc)
                dfs(r, c)

        for row in range(ROWS):
            for col in range(COLS):
                if (
                    (row in (0, ROWS - 1) or col in (0, COLS - 1)) and
                    visited[row][col] == 1
                ):
                    dfs(row, col)

        return sum(sum(val for val in row) for row in visited)


print(Solution().numEnclaves([[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]) == 3)
print(Solution().numEnclaves([[0, 1, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 0]]) == 0)
print(Solution().numEnclaves([[0, 0, 0, 1, 1, 1, 0, 1, 0, 0], [1, 1, 0, 0, 0, 1, 0, 1, 1, 1], [0, 0, 0, 1, 1, 1, 0, 1, 0, 0], [0, 1, 1, 0, 0, 0, 1, 0, 1, 0], [0, 1, 1, 1, 1, 1, 0, 0, 1, 0], [0, 0, 1, 0, 1, 1, 1, 1, 0, 1], [0, 1, 1, 0, 0, 0, 1, 1, 1, 1], [0, 0, 1, 0, 0, 1, 0, 1, 0, 1], [1, 0, 1, 0, 1, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 1, 0, 0, 0, 1]]) == 3)
