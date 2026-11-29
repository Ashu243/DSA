
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class Solution:
    def connect(self, root):
        if not root:
            return root
        queue = [root]

        while queue:
            last = None
            for _ in range(len(queue)):
                node = queue.pop(0)
                if last:
                    last.next = node
                last = node

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return root


