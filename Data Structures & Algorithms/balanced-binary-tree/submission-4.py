# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def height(root):
            if root is None:
                return (True,0)

            left_ok ,left_height=height(root.left)
            if not left_ok:
                return (False,0)

            right_ok,right_height=height(root.right)
            if not right_ok:
                return (False,0)

            bal=abs(left_height-right_height)<=1
            return (bal,1+max(left_height,right_height))


        return height(root)[0]