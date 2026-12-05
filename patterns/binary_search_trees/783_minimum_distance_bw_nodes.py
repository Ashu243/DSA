# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def minDiffInBST(self, root: TreeNode | None) -> int:
        prev = None
        min_diff = float('inf')
        def recursion(node):
            nonlocal prev, min_diff
            if not node:
                return
            recursion(node.left)
            if prev is not None:
                min_diff = min(min_diff, abs(node.val - prev))
            prev = node.val
            recursion(node.right)
        recursion(root)
        return min_diff