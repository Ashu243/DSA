# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if not root:
            return root
        def find_right(node):
            if not node:
                return
            if not node.right:
                return node
            return find_right(node.right)
        def recursion(node, flag, prev):
            nonlocal root
            if not node:
                return
            if node.val == key:
                if not node.left:
                    replacement = node.right
                elif not node.right:
                    replacement = node.left
                else:    
                    right = find_right(node.left)
                    right.right = node.right
                    replacement = node.left
                if not prev:
                    root = replacement
                elif flag == 0:
                    prev.left = replacement
                else:
                    prev.right = replacement
                return
            elif node.val > key:
                recursion(node.left, 0, node)
            else:
                recursion(node.right, 1, node)
        recursion(root, None, None)
        return root

