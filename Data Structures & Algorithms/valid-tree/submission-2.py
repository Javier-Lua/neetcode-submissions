class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # Valid tree -> Fully connected and no cycles
        # check for connection with bfs/dfs, if all visited nodes == n
        # check for cycles with dfs with cycle detection, i.e. hit a node
        # that is visited before and is NOT a parent of the node (undirected)
        stack = []
        visited = set()
        # let first node be 0, does not have to be root node, no parent so -1
        stack.append((0, -1)) 
        visited.add(0)
        adj_list = [[] for _ in range(n)]
        for a, b in edges:
            adj_list[a].append(b)
            adj_list[b].append(a)
        while stack:
            curr, parent = stack.pop()
            neighbours = adj_list[curr]
            for neighbour in neighbours:
                if neighbour in visited:
                    if neighbour == parent:
                        continue
                    else:
                        return False
                else:
                    stack.append((neighbour, curr))
                    visited.add(neighbour)
        return len(visited) == n