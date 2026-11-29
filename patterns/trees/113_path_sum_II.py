# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        if not root:
            return []
        result = []

        def recursion(node, arr, sum):
            if not node:
                return

            sum += node.val
            arr.append(node.val)

            if not node.left and not node.right:
                if sum == targetSum:
                    result.append(arr.copy())
                arr.pop()
                return

            recursion(node.left, arr, sum)
            recursion(node.right, arr, sum)
            arr.pop()
        recursion(root, [], 0)
        return result
