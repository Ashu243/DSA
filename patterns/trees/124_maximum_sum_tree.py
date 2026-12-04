# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        maxi_sum = float('-inf')
        def recursion(node):
            nonlocal maxi_sum
            if not node:
                return 0
            left = recursion(node.left)
            right = recursion(node.right)

            if left < 0:
                left = 0
            if right < 0:
                right = 0
            
            sum = left + right + node.val
            maxi_sum = max(maxi_sum, sum)
            return sum - min(left, right)
        recursion(root)
        return maxi_sum