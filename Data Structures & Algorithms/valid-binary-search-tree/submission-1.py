# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        if root is None:
            return True
        
        def find(root,l,r):
            if root is None:
                return True
            if root.val<=l or root.val>=r:
                return False

            return find(root.left,l,root.val) and find(root.right,root.val,r)
        
        return find(root.left,float('-inf'),root.val) and find(root.right,root.val,float('inf'))
