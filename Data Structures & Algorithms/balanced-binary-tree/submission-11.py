# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        flag = True
        
        def balanced(root):
            nonlocal flag

            if not root or not flag:
                return 0
            
            left_depth = balanced(root.left)
            right_depth = balanced(root.right)

            if abs(right_depth - left_depth) > 1:
                flag = False
            
            return max(left_depth, right_depth) + 1
        
        balanced(root)
        return flag