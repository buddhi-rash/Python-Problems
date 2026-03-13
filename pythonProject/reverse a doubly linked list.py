def reverse(llist):
    # Write your code here
    current = llist
    newhead = None

    while current:
        current.prev, current.next = current.next, current.prev

        newhead = current

        current = current.prev

    return newhead