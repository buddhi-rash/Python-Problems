def levelOrder(root):
    # Write your code here
    if root is None:
        return

    # Initialize an empty queue and enqueue the root node
    queue = []
    queue.append(root)

    while queue:
        # Dequeue the front node and process it
        current_node = queue.pop(0)
        print(current_node.info, end=" ")

        # Enqueue the left child if it exists
        if current_node.left:
            queue.append(current_node.left)

        # Enqueue the right child if it exists
        if current_node.right:
            queue.append(current_node.right)