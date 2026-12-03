# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        n = len(postorder)
        post_idx = n-1
        inorder_map = {}
        for i in range(n):
            inorder_map[inorder[i]] = i
        
        def build(left, right):
            nonlocal post_idx
            if left > right:
                return None
            
            root_val = postorder[post_idx]
            post_idx -= 1

            mid = inorder_map[root_val]

            root = TreeNode(root_val)
            root.right = build(mid+1, right)
            root.left = build(left, mid-1)

            return root
        return build(0, n-1)