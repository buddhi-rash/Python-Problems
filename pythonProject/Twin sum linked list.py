#time complexity 327ms (81.18%)
#space complexity 38.11mb (68.19%)
#Linked Lists

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def pairSum(self, head: [ListNode]) -> int:
        # slice the linked list in half
        slow, fast = head, head.next
        while fast.next:
            fast = fast.next.next
            slow = slow.next
        second_head = slow.next
        slow.next = None

        # reverse the second_half
        previous = None
        current = second_head
        while current:
            next_next = current.next
            current.next = previous
            previous = current
            current = next_next

        first_current, second_current = head, previous
        return_sum = 0
        while first_current:
            summ = first_current.val + second_current.val
            return_sum = max(return_sum, summ)
            first_current, second_current = first_current.next, second_current.next

        return return_sum

