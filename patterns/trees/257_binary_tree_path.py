# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        result = []
        def recursion(node, path):
            if not node:
                return
            if not node.left and not node.right:
                path += f"{node.val}"
                result.append(path)
                return
            path += f"{node.val}->"
            recursion(node.left, path)
            recursion(node.right, path)
        recursion(root, '')
        return result