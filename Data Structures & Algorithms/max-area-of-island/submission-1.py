# FIRST TRY LET'S GO! NO HELP

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maximum = 0
        def area(row, col):
            if grid[row][col] == 0:
                return 0
            else:
                directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
                curr = 1
                grid[row][col] = 0
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    # Valid r and c
                    if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
                        curr += area(r, c)
                return curr
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                maximum = max(maximum, area(r, c))
        return maximum
                