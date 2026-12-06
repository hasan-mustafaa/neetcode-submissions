class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # Base case: an empty spot, or we hit p or q.
        # Return it. If this is p or q, the other target is either below it
        # (so this node is the answer) or somewhere else (and gets found higher up).
        if root is None or root is p or root is q:
            return root

        # Ask each side whether it contains p or q
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # Nothing on the left, so whatever the right found (a target, the answer, or None) passes up
        if left is None:
            return right

        # Nothing on the right, so pass up what the left found
        if right is None:
            return left

        # Both sides found something: p and q are on different sides of this node,
        # so this is the lowest node that has both below it
        return root