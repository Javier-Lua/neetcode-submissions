from collections import deque

# IMPORTANT: In BFS, the standard practice is to mark a node as visited when you enqueue it, not when you dequeue it.

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # BFS from each treasure chest, track it's distance traversed for every path
        # and update land cells with a larger distance than its current distance.
        treasure_pos = []
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        visited = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    treasure_pos.append((r, c))
        queue = deque()
        for pos in treasure_pos:
            visited.add(pos)
            queue.append([pos, 0]) # ((r, c), distance)
        while queue:
            curr_pos, dist = queue.popleft()
            r, c = curr_pos
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and not (nr, nc) in visited:
                    if grid[nr][nc] != -1: # valid step
                        grid[nr][nc] = dist + 1
                        # To ensure the same cell cannot be 
                        # added multiple times to the queue 
                        # before it is marked as visited
                        visited.add((nr, nc))
                        queue.append(((nr, nc), dist + 1))
        

