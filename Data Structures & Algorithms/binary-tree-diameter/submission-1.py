# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Main idea: Longest path passing through any node is
        # the the sum of the left and right subtree heights
        # height calculates height in terms of number of nodes
        # diameter calculates in terms of number of edges
        if root is None:
            return 0
        else:
            diameter = self.height(root.left) + self.height(root.right)
            left_diameter = self.diameterOfBinaryTree(root.left)
            right_diameter = self.diameterOfBinaryTree(root.right)
            return max(diameter, right_diameter, left_diameter)

    def height(self, root):
        if root is None:
            return 0
        else:
            return 1 + max(self.height(root.left), self.height(root.right))

        