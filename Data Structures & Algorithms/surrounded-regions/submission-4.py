from collections import deque

class Solution:
    def isRegionAndSurrounded(self, board, pos, visited):
        # Returns list of coordinates in that region, if false, return []
        queue = deque()
        queue.append(pos)
        visited.add(pos)
        res = [pos]
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        surrounded = True
        while queue:
            r, c = queue.popleft()
            # Guaranteed to be "O" for r, c
            if r == 0 or r == len(board) - 1 or c == 0 or c == len(board[0]) - 1:
                surrounded = False
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if not (nr, nc) in visited:
                    if 0 <= nr < len(board) and 0 <= nc < len(board[0]):
                        if board[nr][nc] == "O":
                            res.append((nr, nc))
                            queue.append((nr, nc))
                            visited.add((nr, nc))
        return res if surrounded else [] # Finish the BFS to mark all nodes as visited before
        # terminating, so use surrounded boolean instead of instantly returning [] when hit
        # a border

    def solve(self, board: List[List[str]]) -> None:
        visited = set()
        for r in range(len(board)):
            for c in range(len(board[0])):
                if not (r, c) in visited:
                    cell = board[r][c]
                    if cell == "O":
                        for nr, nc in self.isRegionAndSurrounded(board, (r, c), visited):
                            board[nr][nc] = "X"
                            visited.add((nr, nc))
                    visited.add((r, c))
            