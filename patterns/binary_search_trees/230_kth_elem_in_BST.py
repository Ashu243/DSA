# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        ans = None
        step = 0
        def recursion(node, k):
            nonlocal ans, step
            if not node:
                return
            recursion(node.left, k)
            step += 1
            if step == k:
                ans = node.val
                return
            recursion(node.right, k)
        recursion(root, k)
        return ans