#time complexity 655ms (11.82%)
#space complexity 50.46mb (57.5%)
#Linked Lists

# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution:
    def deleteMiddle(self, head: [ListNode]) -> [ListNode]:
        length = 1
        current = head
        while current.next:
            length += 1
            current = current.next
        middle_ind = (length // 2)
        if middle_ind == 0:
            return None
        current = head
        left = 1
        while current.next and left < middle_ind:
            current = current.next
            left += 1
        current.next = current.next.next
        return head



#time complexity 612ms (48.22%)
#space complexity 50.95mb (20.48%)
#Linked List Fast and slow pointers

#Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def deleteMiddle(self, head: [ListNode]) -> [ListNode]:
        length = 1
        current = head
        while current.next:
            length += 1
            current = current.next
        middle_ind = (length // 2)
        if middle_ind == 0:
            return None
        current = head
        left = 1
        while current.next and left < middle_ind:
            current = current.next
            left += 1
        current.next = current.next.next
        return head

