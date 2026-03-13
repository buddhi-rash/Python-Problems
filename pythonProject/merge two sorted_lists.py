#time complexity 34ms (81.90%)
#space complexity 16.47mb (77.82%)


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: [ListNode], list2: [ListNode]) -> [ListNode]:
        if not list1:
            return list2
        if not list2:
            return list1

        top_current, bottom_current = list1, list2

        if top_current.val <= bottom_current.val:
            new_head = top_current
            top_current = top_current.next
        else:
            new_head = bottom_current
            bottom_current = bottom_current.next

        current = new_head

        while top_current and bottom_current:
            if top_current.val <= bottom_current.val:
                current.next = top_current
                top_current = top_current.next
            else:
                current.next = bottom_current
                bottom_current = bottom_current.next

            current = current.next

        if top_current:
            current.next = top_current
        elif bottom_current:
            current.next = bottom_current

        return new_head


#using a dummy Node

class Solution:
    def mergeTwoLists(self, list1: [ListNode], list2: [ListNode]) -> [ListNode]:

        dummy = ListNode()
        current = dummy

        top_current, bottom_current = list1, list2

        while top_current and bottom_current:
            if top_current.val <= bottom_current.val:
                current.next = top_current
                top_current = top_current.next
            else:
                current.next = bottom_current
                bottom_current = bottom_current.next

            current = current.next

        if top_current:
            current.next = top_current
        elif bottom_current:
            current.next = bottom_current

        return dummy.next









