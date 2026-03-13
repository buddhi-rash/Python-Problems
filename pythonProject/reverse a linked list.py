def reverse(llist):
    # Write your code here
    prev = None
    current = llist
    while current:
        next_one = current.next
        current.next = prev
        prev = current
        current = next_one

    return prev
