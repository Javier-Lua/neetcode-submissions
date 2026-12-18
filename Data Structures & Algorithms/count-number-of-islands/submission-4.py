class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        # Good simplification of backtrack function
        def backtrack(row, col):
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

            for dr, dc in directions:
                r, c = row + dr, col + dc

                if (0 <= r < len(grid) and
                    0 <= c < len(grid[0]) and
                    grid[r][c] == "1"):

                    grid[r][c] = "0"
                    backtrack(r, c)

        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                cell = grid[i][j]
                if cell == "1":
                    backtrack(i, j)
                    count += 1
        return count