# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        sum = 0
        def recursion(node, numbers):
            nonlocal sum
            if not node:
                return
            numbers += f"{node.val}"
            if not node.left and not node.right:
                sum += int(numbers)
                return

            recursion(node.left, numbers)
            recursion(node.right, numbers)
        
        recursion(root, '')
        return sum