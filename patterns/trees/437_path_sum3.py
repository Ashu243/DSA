# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        if not root:
            return 0
        sum_dict = {0: 1}
        result = 0

        def recursion(node, sum):
            nonlocal result
            if not node:
                return
            sum += node.val
            if sum-targetSum in sum_dict:
                result += sum_dict[sum-targetSum]
            
            sum_dict[sum] = sum_dict.get(sum, 0) + 1
            recursion(node.left, sum)
            recursion(node.right, sum)
            sum_dict[sum] -= 1
            if sum_dict[sum] == 0:
                del sum_dict[sum]

        recursion(root, 0)
        return result