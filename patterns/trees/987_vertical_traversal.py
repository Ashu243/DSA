# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        nodes = []
        def recursion(node, row, col):
            nonlocal nodes
            if not node:
                return
            nodes.append((row, col, node.val))
            recursion(node.left, row+1, col-1)
            recursion(node.right, row+1, col+1)
        recursion(root, 0, 0)

        def sortnodes(node):
            return node
        
        nodes.sort(key=sortnodes)
        result = {}
        for node in nodes:
            result.setdefault(node[1], []).append(node[2])
        sorted_result = dict(sorted(result.items()))
        return list(value for key, value in sorted_result.items())

