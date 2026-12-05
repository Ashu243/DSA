# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# inorder of binary search tree is always sorted
class Solution:
    def getMinimumDifference(self, root) -> int:
        mini_diff = float('inf')
        prev = None
        def recursion(node):
            nonlocal mini_diff, prev
            if not node:
                return
            left = recursion(node.left)
            if prev is not None:
                mini_diff = min(mini_diff, abs(prev-node.val))
            prev = node.val
            right = recursion(node.right)

            return node.val
        recursion(root)
        return mini_diff