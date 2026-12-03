# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        pre_idx = 0
        inorder_dict = {}
        n = len(inorder)

        for i in range(n):
            inorder_dict[inorder[i]] = i

        def build(left, right):
            nonlocal pre_idx
            if left > right:
                return None
            root_val = preorder[pre_idx]
            pre_idx += 1

            mid = inorder_dict[root_val]

            root = TreeNode(root_val)
            root.left = build(left, mid-1)
            root.right = build(mid+1, right)

            return root
        return build(0, n-1)