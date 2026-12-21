# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        if p.val<=root.val and root.val<=q.val or q.val<=root.val and root.val<=p.val:
            return root
        
        stack=deque([root])

        while stack:
            n=len(stack)
            for i in range(n):
                node=stack.popleft()
                if p.val<=node.val and node.val<=q.val or q.val<=node.val and node.val<=p.val:
                    return node
                if node.left:
                    stack.append(node.left)
                if node.right:
                    stack.append(node.right)
        return root