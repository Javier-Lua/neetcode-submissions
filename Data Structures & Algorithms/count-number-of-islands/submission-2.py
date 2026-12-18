class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def backtrack(row, col):
            if 0 < row < len(grid) - 1:
                if grid[row + 1][col] == "1":
                    grid[row + 1][col] = "0"
                    backtrack(row + 1, col)
                if grid[row - 1][col] == "1":
                    grid[row - 1][col] = "0"
                    backtrack(row - 1, col)
            elif row == 0 and len(grid) > 1:
                if grid[row + 1][col] == "1":
                    grid[row + 1][col] = "0"
                    backtrack(row + 1, col)
            else:
                if grid[row - 1][col] == "1" and len(grid) > 1:
                    grid[row - 1][col] = "0"
                    backtrack(row - 1, col)
            if 0 < col < len(grid[0]) - 1:
                if grid[row][col + 1] == "1":
                    grid[row][col + 1] = "0"
                    backtrack(row, col + 1)
                if grid[row][col - 1] == "1":
                    grid[row][col - 1] = "0"
                    backtrack(row, col - 1)
            elif col == 0 and len(grid[0]) > 1:
                if grid[row][col + 1] == "1":
                    grid[row][col + 1] = "0"
                    backtrack(row, col + 1)
            else:
                if grid[row][col - 1] == "1" and len(grid[0]) > 1:
                    grid[row][col - 1] = "0"
                    backtrack(row, col - 1)

        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                cell = grid[i][j]
                if cell == "1":
                    backtrack(i, j)
                    count += 1
        return count