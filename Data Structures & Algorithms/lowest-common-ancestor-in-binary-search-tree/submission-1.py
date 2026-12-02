# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # The first split from a node between p and q is the lowest common
        # ancestor. Suppose node is between p and q, traversing the left node
        # would not contain q ever, and traversing the right node would not
        # contain p ever, assuming p < q.
        curr = root
        while curr is not None:
            if curr.val > p.val and curr.val > q.val:
                curr = curr.left
            elif curr.val < p.val and curr.val < q.val:
                curr = curr.right
            else:
                return curr
        return None