
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def rotateRight(self, head: [ListNode], k: int) -> [ListNode]:
        def length(head):
            lenn = 0
            current = head
            while current:
                lenn += 1
                current = current.next
            return lenn

        def rotation(head):
            current = head
            while current.next.next:
                current = current.next

            new_head = current.next
            current.next = None
            new_head.next = head

            return new_head

        if not head:
            return
        elif not head.next:
            return head

        lenn = length(head)
        iterations = k % lenn
        for i in range(iterations):
            head = rotation(head)
            print(head)
        return head