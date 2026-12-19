"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
# Relook
from collections import deque

class Solution:
    def cloneGraph(self, nd: Optional['Node']) -> Optional['Node']:
        # BFS, keep a hashmap of original vs cloned nodes, also
        # can be used to check if a node has been processed
        # For easier understanding can create separate hashmaps
        if not nd:
            return None
        queue = deque([nd])
        clones = {}
        while queue:
            curr = queue.popleft()
            if not curr in clones:
                clones[curr] = Node(curr.val, [])
            for node in curr.neighbors:
                clone = clones[curr]
                if node in clones:
                    new_node = clones[node]
                else:
                    # Enqueue for processing when first discover new node
                    new_node = Node(node.val, [])
                    clones[node] = new_node
                    queue.append(node)
                clone.neighbors.append(new_node)
        return clones[nd]