from collections import Counter, deque

class Solution:
    # From Kahn's algorithm
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Return true if the courses map to a DAG
        # prerequisites[i] = [a, b] == b -> a
        in_degree = Counter({i: 0 for i in range(numCourses)}) # (r, c) -> num, makes sure
        # vertices not in prerequisites are also in in_degree
        res = []
        neighbours = {}
        queue = deque()
        for a, b in prerequisites:
            in_degree[a] += 1
            if b in neighbours:
                neighbours[b].append(a)
            else:
                neighbours[b] = [a]
        for v, num in in_degree.items():
            if num == 0:
                queue.append(v)
                res.append(v)
        visited = 0
        while queue:
            u = queue.popleft()
            visited += 1
            for v in neighbours.get(u, []):
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    queue.append(v)
                    res.append(v)
        return res if len(res) == numCourses else []