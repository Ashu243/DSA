

def zigzag_traversal(root):
    if not root:
        return []
    result = []
    queue = [root]
    zigzag = False
    while queue:
        arr = []
        for _ in range(len(queue)):
            node = queue.pop(0)
            arr.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        if zigzag:
            arr.reverse()
        result.append(arr)
        zigzag = not zigzag
    return result

