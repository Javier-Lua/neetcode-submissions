# DID IT MYSELF!

from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # BFS from every rotten fruit, every step is one minute
        # Set 1s to 2s when encountered, moving to 0-cell is not
        # a valid step. The min no. of mins == max time of any visited rotten fruit
        # Once BFS is done, look through every cell
        # to check if every fruit is rotten, else -1. Every cell can only
        # be visited once to prevent overwriting on fresh fruit
        queue = deque() # Queue to process positions ((r, c), distance)
        visited = set() # Set of visited positions (r, c)
        # Find all rotten fruits
        rotten_pos = set()
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        distances = {}
        num_fruit = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 2:
                    rotten_pos.add(((r, c), 0))
                if grid[r][c] == 2 or grid[r][c] == 1:
                    num_fruit += 1
        # start the bfs with all rotten pos queued
        for pos in rotten_pos:
            queue.append(pos)
            visited.add(pos)
            distances[pos] = 0
        while queue:
            curr_pos, dist = queue.popleft()
            r, c = curr_pos
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                    if grid[nr][nc] == 1 and not (nr, nc) in visited:
                        visited.add((nr, nc))
                        distances[(nr, nc)] = dist + 1
                        queue.append(((nr, nc), dist + 1))
        if not num_fruit == len(visited):
            return -1
        return max(distances.values()) if distances else 0