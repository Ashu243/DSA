# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        sum = 0
        def recursion(node):
            nonlocal sum
            if not node:
                return
            if low <= node.val <= high:
                sum += node.val
                recursion(node.left)
                recursion(node.right)
            elif node.val < low:
                recursion(node.right)
            elif node.val > high:
                recursion(node.left)
        recursion(root)
        return sum