# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:

        def backtrack(p, q):
            if not p and not q:
                return True
            if not p or not q:
                return False
            if p.val != q.val:
                return False

            return backtrack(p.left, q.left) and backtrack(p.right, q.right)


        def recursion(node):
            if not node:
                return False
            if node.val == subRoot.val:
                if backtrack(node, subRoot):
                    return True
            
            return recursion(node.left) or recursion(node.right)
        return recursion(root)


                