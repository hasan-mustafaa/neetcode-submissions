# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def same(p, q):

            if not p and not q:
                return True
            
            if not p or not q or p.val != q.val:
                return False
            
            return same(p.left, q.left) and same(p.right, q.right)
        

        def traversal(root):

            if not root:
                return False
            
            return same(root, subRoot) or traversal(root.left) or traversal(root.right)
    

        return traversal(root)
            

