# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int], \
        prerange=None, inrange=None, mapping=None) -> Optional[TreeNode]:
        if mapping is None:
            mapping = {}
            for i, val in enumerate(inorder):
                mapping[val] = i
        if prerange is None:
            prerange = (0, len(preorder) - 1)
        if inrange is None:
            inrange = (0, len(inorder) - 1)
        if (prerange[0] > prerange[1]) or (inrange[0] > inrange[1]):
            return None
        else:
            root = TreeNode(preorder[prerange[0]])
            root_ind_inord = mapping[root.val]
            left_inrange, right_inrange = (inrange[0], root_ind_inord - 1), (root_ind_inord + 1, inrange[1])
            left_prerange, right_prerange = (prerange[0] + 1, prerange[0] + root_ind_inord - inrange[0]), (prerange[0] + root_ind_inord - inrange[0] + 1, prerange[1])
            root.left = self.buildTree(preorder, inorder, left_prerange, left_inrange, mapping)
            root.right = self.buildTree(preorder, inorder, right_prerange, right_inrange, mapping)
            return root
