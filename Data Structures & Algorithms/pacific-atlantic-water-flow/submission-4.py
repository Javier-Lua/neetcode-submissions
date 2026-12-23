# DID IT MYSELF, cleaner code version

from collections import deque

class Solution:

    def process(self, queue, r, c, height, water_type, water_mapping):
        queue.append((r, c, height, water_type))
        if (r, c) in water_mapping:
            water_mapping[(r, c)][water_type] = 1
        else:
            water_mapping[(r, c)] = [0, 0]
            water_mapping[(r, c)][water_type] = 1

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        water_mapping = {} 
        # (r, c) -> [pacific 0/1, atlantc 0/1] , pacific (ind 0), atlantic (ind 1)
        #visited = set()
        # Flow in from all sides of the island, and only traverse to cells greater
        # than or equal its current height. Mark the cells as touched by atlantic or pacific
        queue = deque()
        # Add top, left, right, and bottom cells to queue
        for i in range(len(heights[0])):
            self.process(queue, 0, i, heights[0][i], 0, water_mapping)
            self.process(queue, len(heights) - 1, i, \
                heights[len(heights) - 1][i], 1, water_mapping)
        for j in range(len(heights)):
            self.process(queue, j, 0, heights[j][0], 0, water_mapping)
            self.process(queue, j, len(heights[0]) - 1, \
                heights[j][len(heights[0]) - 1], 1, water_mapping)
        while queue:
            r, c, height, water_type = queue.popleft()
            directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < len(heights) and 0 <= nc < len(heights[0]):
                    if height <= heights[nr][nc] and \
                    ((nr, nc) not in water_mapping or \
                    water_mapping[(nr, nc)][water_type] != 1):
                        self.process(queue, nr, nc, heights[nr][nc], \
                            water_type, water_mapping)
        res = []
        for pos, water_types in water_mapping.items():
            if water_types == [1, 1]:
                res.append(list(pos))
        return res