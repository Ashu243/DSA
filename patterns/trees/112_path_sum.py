# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root:
            return False
        def recursion(node, sum):
            if not node:
                return False
            sum += node.val
            if not node.left and not node.right:
                if sum == targetSum:
                    return True
                return False
            
            return recursion(node.left, sum) or recursion(node.right, sum)
        return recursion(root, 0)
            