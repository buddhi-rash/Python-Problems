# time complexity 62ms (18.66%) [O(max(N,M)]
#space complexity 16.58 mb (74.65%)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next




class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        node1,node2 = l1,l2
        d1,d2 = 0,0
        fac = 1
        while node1:
            d1 += fac*node1.val
            fac *= 10
            node1 = node1.next
        fac = 1
        while node2:
            d2 += fac*node2.val
            fac *= 10
            node2 = node2.next

        newvalue = d1 + d2
        new_head = ListNode(newvalue % 10)
        current = new_head
        newvalue //= 10
        while newvalue > 0:
            current.next = ListNode(newvalue % 10)
            current = current.next
            newvalue //= 10

        return new_head

#Time Complexity 48ms (88.29%)
#space complexity 16.47mb (96.02%)
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        node1, node2 = l1, l2
        d1, d2 = '', ''
        while node1:
            d1 = str(node1.val) + d1
            node1 = node1.next
        while node2:
            d2 = str(node2.val) + d2
            node2 = node2.next

        num = list(str(int(d1) + int(d2)))
        newhead = ListNode()
        current = newhead
        while num:
            current.next = ListNode(num.pop())
            current = current.next

        return newhead.next
