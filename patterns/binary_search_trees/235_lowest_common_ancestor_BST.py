# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def recursion(node):
            left, right = None, None
            if not node:
                return
            if node.val == p.val or node.val == q.val:
                return node
            if node.val > p.val and node.val > q.val:
                left = recursion(node.left)
            elif node.val < p.val and node.val < q.val:
                right = recursion(node.right)
            else:
                left = recursion(node.left)
                right = recursion(node.right)

            
            if left and right:
                return node
            if left:
                return left
            return right
        return recursion(root)