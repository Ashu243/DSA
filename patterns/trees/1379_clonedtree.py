# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def getTargetCopy(self, original: TreeNode, cloned: TreeNode, target: TreeNode) -> TreeNode:
        result = None
        def recursion(node):
            nonlocal result
            if not node:
                return
            if node.val == target.val:
                result = node
                return
            recursion(node.left)
            recursion(node.right)
        recursion(cloned)
        return result