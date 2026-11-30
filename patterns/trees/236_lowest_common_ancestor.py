# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        def recursion(node, p, q):
            if not node:
                return
            if node == p or node == q:
                return node
            leftn = recursion(node.left, p, q)
            rightn = recursion(node.right, p, q)

            if leftn and rightn:
                return node
            if leftn:
                return leftn
            if rightn:
                return rightn
        return recursion(root, p, q)