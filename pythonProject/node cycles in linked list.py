def has_cycle(head):
    node_list = []
    current = head
    while current:
        if current in node_list:
            return 1
        node_list.append(current)
        current = current.next
    return 0


def has_cycle(head):
    if not head or not head.next:
        return False

    slow = head
    fast = head.next

    while fast != slow:
        if not fast or not fast.next:
            return False
        slow = slow.next
        fast = fast.next.next

    return True