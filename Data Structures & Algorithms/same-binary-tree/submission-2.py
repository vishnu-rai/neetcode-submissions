# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True
        if p is None and q:
                return False
        if q is None and p:
            return False
        if p.val!=q.val:
            return False
        
        def dfs(p,q):
            if p is None and q:
                return False
            if q is None and p:
                return False
            if q and p and p.val!=q.val:
                return False
            if p is None and q is None:
                return True

            if p.left and not q.left:
                return False
            if not p.left and  q.left:
                return False
            l=dfs(p.left,q.left)

            if p.right and not q.right:
                return False
            if not p.right and  q.right:
                return False
            r=dfs(p.right,q.right)
            return l and r

        return dfs(p,q)
        
