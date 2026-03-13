def getNode(llist, positionFromTail):
    # Write your code here
    current = llist
    l = 0
    while current:
        current = current.next
        l += 1

    current = llist
    i = 0
    while i != (l - positionFromTail - 1):
        current = current.next
        i += 1

    return current.data


def getNode(llist, positionFromTail):
    # Write your code here
    first = llist
    second = llist

    # Move the `first` pointer `positionFromTail` steps ahead
    for _ in range(positionFromTail):
        if first is not None:
            first = first.next

    # Move both pointers until the `first` pointer reaches the end of the list
    while first and first.next:
        first = first.next
        second = second.next

    # Now `second` pointer is at the desired position from the tail
    return second.data