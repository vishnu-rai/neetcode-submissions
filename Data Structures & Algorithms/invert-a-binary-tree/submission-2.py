# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        def invert(root):
            if not root:
                return 
            if root.left and root.right:
                t=root.left
                root.left=root.right
                root.right=t
            elif root.left and not root.right:
                root.right=root.left
                root.left=None
            elif root.right and not root.left:
                root.left=root.right
                root.right=None
                
            invert(root.left)
            invert(root.right)

        invert(root)
        return root