# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def findTarget(self, root, k: int) -> bool:
        sum_set = set()
        found = False
        def recursion(node):
            nonlocal found
            if not node:
                return
            ans = k - node.val
            if ans in sum_set:
                found = True
                return
            sum_set.add(node.val)
            
            recursion(node.right)
            recursion(node.left)
        recursion(root)
        return found