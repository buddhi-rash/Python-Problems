def compare_lists(llist1, llist2):
    def length(llist):
        l = 0
        current = llist
        while current:
            current = current.next
            l += 1
        return l

    if length(llist1) != length(llist2):
        return 0

    cur1, cur2 = llist1, llist2

    while cur1:
        if cur1.data != cur2.data:
            return 0
        cur1 = cur1.next
        cur2 = cur2.next

    return 1