#time complexity 40ms (56.16%)
#space complexity 18.52mb (48.30%)
#Linked Lists

# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution:
    def oddEvenList(self, head: [ListNode]) -> [ListNode]:
        if not head or not head.next:
            return head

        odd_head, even_head = head, head.next
        odd_current, even_current = odd_head, even_head

        current = even_head.next

        i = 3

        while current:

            if i % 2 == 0:
                even_current.next = current
                even_current = even_current.next
            else:
                odd_current.next = current
                odd_current = odd_current.next

            i += 1
            current = current.next

        even_current.next = None

        odd_current.next = even_head

        return odd_head


#we can approach this using heaps