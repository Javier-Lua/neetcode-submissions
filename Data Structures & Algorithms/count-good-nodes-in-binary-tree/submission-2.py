# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # max_val is set to -100 as lower bound is -100 for a node value
    def goodNodes(self, root: TreeNode, max_val=-100) -> int:
        # Keep the max value at every path
        # Recursively search
        if root is None:
            return 0
        else:
            if root.val >= max_val:
                max_val = root.val
                return 1 + self.goodNodes(root.left, max_val) + self.goodNodes(root.right, max_val)
            return self.goodNodes(root.left, max_val) + self.goodNodes(root.right, max_val)
        