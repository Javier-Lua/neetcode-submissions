# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from math import inf

# Relook

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # A path can either consist of a peak or no peak, i.e.
        # a straight line down from the node to either left or right
        # or going up through the node and down to the other subtree.
        self.max_sum = float('-inf')

        def max_gain(node):
            if not node:
                return 0

            else:

                # max 0 because if both children are negative, might prefer to
                # not take any children at all
                max_left = max(0, max_gain(node.left)) + node.val
                max_right = max(0,max_gain(node.right)) + node.val
                max_peak = max_left + max_right - node.val
            
            self.max_sum = max(self.max_sum, max(max_left, max_right, max_peak))
            return max(max_left, max_right) 
            # don't add max_peak to return because parent may attach to a peaked path

        max_gain(root)
        return self.max_sum
