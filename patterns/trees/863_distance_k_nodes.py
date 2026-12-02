# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

# Approach: make graph of binary tree and then use bfs
class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int):
        parent_dict = {}
        target_node = None

        def inOrder(node):
            nonlocal target_node
            if not node:
                return
            if node == target:
                target_node = node
            if node.left:
                parent_dict[node.left] = node
                inOrder(node.left)
            if node.right:
                parent_dict[node.right] = node
                inOrder(node.right)
        inOrder(root)
        visited_set = set()
        def result_func(root, k, result):
            queue = [root]

            while queue:
                if k == 0:
                    break
                for _ in range(len(queue)):
                    node = queue.pop(0)
                    visited_set.add(node)
                    if node.left and node.left not in visited_set:
                        queue.append(node.left)
                    if node.right and node.right not in visited_set:
                        queue.append(node.right)
                    if node in parent_dict and parent_dict[node] not in visited_set:
                        queue.append(parent_dict[node])
                
                k -= 1
            while queue:
                result.append(queue.pop(0).val)

            return result
        return result_func(target_node, k, [])

