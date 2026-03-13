#time complexity O(nxm)

def findMergeNode(head1, head2):
    up,down = head1,head2
    while up:
        while down:
            if up == down:
                return up.data
            down = down.next
        up = up.next
        down = head2

#time complexity O(n+m)

def findMergeNode(head1, head2):
    pointer1, pointer2 = head1, head2

    while pointer1 != pointer2:
        pointer1 = pointer1.next if pointer1 else head2
        pointer2 = pointer2.next if pointer2 else head1

    return pointer1.data
