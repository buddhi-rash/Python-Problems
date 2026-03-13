#time complexity 30ms (91.41%)
#space complexity 16.38mb (95.76%)


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def removeNthFromEnd(self, head: [ListNode], n: int) -> [ListNode]:

        if not head:
            return None

        dummy = ListNode(0)
        dummy.next = head
        first, second = dummy, dummy

        for _ in range(n):
            if second.next:
                second = second.next
            else:
                return None

        while second.next:
            first = first.next
            second = second.next

        if first.next:
            first.next = first.next.next

        return dummy.next


class Solution:
    def removeNthFromEnd(self, head: [ListNode], n: int) -> [ListNode]:
        first = last = head
        for i in range(1, n):
            first = first.next

        remaining = first.next
        while remaining and remaining.next:
            last = last.next
            remaining = remaining.next

        if not remaining:
            return head.next
        else:
            last.next = last.next.next

        return head





