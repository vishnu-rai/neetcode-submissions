# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        m=float('-inf')
        
        def find(root,m):
            if root is None:
                return 0
            n=l=r=0
            if root.val>=m:
                n=1
            m=max(m,root.val)

            return n+find(root.left,m)+find(root.right,m)
        return find(root,m)