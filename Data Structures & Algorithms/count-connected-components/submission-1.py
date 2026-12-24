# did it myself

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        count = 0
        adj_list = [[] for _ in range(n)]
        for a, b in edges:
            adj_list[a].append(b)
            adj_list[b].append(a)
        for i in range(n):
            if i in visited:
                continue
            else:
                # run dfs on i and mark visited nodes, then increment count by 1
                stack = [i]
                while stack:
                    curr = stack.pop()
                    neighbours = adj_list[curr]
                    for nb in neighbours:
                        if not nb in visited:
                            stack.append(nb)
                            visited.add(nb)
                count += 1
        return count
