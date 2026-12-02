# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        sublists = self.levelOrder(root)
        res = []
        for sublist in sublists:
            res.append(sublist[-1])
        return res

    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # Modified BFS: Pop all elements in the queue and process before
        # appending children into the queue, level-based processing
        if root is None:
            return []
        queue = deque([root])
        res = []
        while queue:
            level_res = []
            for i in range(len(queue)):
                curr = queue.popleft()
                level_res.append(curr.val)
                if curr.left is not None:
                    queue.append(curr.left)
                if curr.right is not None:
                    queue.append(curr.right)
            res.append(level_res)
        return res