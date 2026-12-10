# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        ans = True
        def recursion(node, left, right):
            nonlocal ans
            if not node:
                return
            if left < node.val < right:
                recursion(node.left, left, node.val)
                recursion(node.right, node.val, right)
            else:
                ans = False
                return
        recursion(root, float('-inf'), float('inf'))
        return ans