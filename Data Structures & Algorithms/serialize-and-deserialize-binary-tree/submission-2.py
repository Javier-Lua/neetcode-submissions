# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Codec: 
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root is None:
            return ""
        queue = deque([root])
        res = []
        while queue:
            for i in range(len(queue)):
                curr = queue.popleft()
                res.append(str(curr.val) if curr is not None else "null")
                if curr is None:
                    continue
                queue.append(curr.left)
                queue.append(curr.right)
        return ",".join(res)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        str_vals = data.split(",")
        if str_vals[0] == "" or str_vals[0] == "null":
            return None
        root = TreeNode(int(str_vals[0]))
        queue = deque([root])
        i = 1
        while queue or i < len(str_vals):
            node = queue.popleft()
            if str_vals[i] != "null":
                node.left = TreeNode(int(str_vals[i]))
            i += 1
            if str_vals[i] != "null":
                node.right = TreeNode(int(str_vals[i]))
            i += 1
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        return root


