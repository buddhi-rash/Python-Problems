def mergeLists(head1, head2):
    cur1, cur2 = head1, head2

    if cur1.data <= cur2.data:
        nh = cur1
        cur1 = cur1.next
    else:
        nh = cur2
        cur2 = cur2.next

    head = nh

    while cur1 and cur2:
        if cur1.data <= cur2.data:
            nh.next = cur1
            cur1 = cur1.next
        else:
            nh.next = cur2
            cur2 = cur2.next
        nh = nh.next

    if cur1:
        nh.next = cur1
    else:
        nh.next = cur2

    return head