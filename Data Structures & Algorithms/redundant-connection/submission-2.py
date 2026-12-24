class UnionFind:
    def __init__(self, edges):
        self.parent = [i for i in range(len(edges) + 1)] # N-1 edges and N nodes in a tree
        self.size = [1 for _ in range(len(edges) + 1)]
    
    def find(self, node):
        if self.parent[node] == node:
            return node
        else:
            return self.find(self.parent[node])

    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)
        if p1 != p2:
            if self.size[p1] < self.size[p2]:
                self.parent[p1] = p2
                self.size[p2] += self.size[p1]
            else:
                self.parent[p2] = p1
                self.size[p1] += self.size[p2]

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # Use Union-Find
        UF = UnionFind(edges)
        for a, b in edges:
            if UF.find(a) == UF.find(b):
                # Already has a path, so adding this edge will give a cycle
                # There is only one cycle, and this gives the last in the input edges
                # because this is the last processed edge in the cycle before it becomes a cycle
                return [a, b]
            else:
                UF.union(a, b)