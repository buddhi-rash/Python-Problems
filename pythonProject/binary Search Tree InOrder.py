def inOrder(root):
    # Write your code here
    if not root:
        return

    inOrder(root.left)
    print(root.info, end=" ")
    inOrder(root.right)
