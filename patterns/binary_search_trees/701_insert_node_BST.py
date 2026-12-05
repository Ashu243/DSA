# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if not root:
            return TreeNode(val)
        def recursion(node, last):
            if not node:
                return TreeNode(val)

            if node.val > val:
                left = recursion(node.left, node)
                if left:
                    node.left = left
            else:
                right =recursion(node.right, node)
                if right:
                    node.right = right
        recursion(root, None)
        return root