# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # in-order DFS traversal of BST
        stack = []
        curr = root
        counter = 0
        while stack or curr:
            while curr is not None:
                stack.append(curr)
                curr = curr.left
            node = stack.pop()
            counter += 1
            if counter == k:
                return node.val
            if node.right is not None:
                curr = node.right
            