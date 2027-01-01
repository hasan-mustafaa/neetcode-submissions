# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        counter = 0
        res = 0
        flag = False

        def dfs(node):
            nonlocal counter, flag, res

            if not node or flag:
                return
            
            if counter < k:
                dfs(node.left)
                counter += 1
                if counter == k:
                    res = node.val
                    flag = True
                    return 
                dfs(node.right)
        
        dfs(root)
        return res