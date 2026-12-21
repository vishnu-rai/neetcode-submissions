# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        if root==None:
            return True

        def height(root):
            if root==None:
                return 0
            l=1+height(root.left)
            r=1+height(root.right)
            return max(l,r)

        l=height(root.left) if root.left else 0
        r=height(root.right) if root.right else 0
        if abs(height(root.left)-height(root.right))>1:
            return False

        return self.isBalanced(root.left) and self.isBalanced(root.right)