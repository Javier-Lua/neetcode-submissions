# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from math import inf

class Solution:
    def isValidBST(self, root: Optional[TreeNode], bound=(-inf, inf)) -> bool:
        if root is None:
            return True
        else:
            return self.isValidBST(root.left, (bound[0], root.val)) and self.isValidBST(root.right, (root.val, bound[1])) and bound[0] < root.val < bound[1]
            