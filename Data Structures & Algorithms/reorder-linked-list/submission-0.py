# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        end = head.next
        mid = head

        while end and end.next:
            end = end.next.next
            mid = mid.next
        
        prev = None
        curr = None
        next = mid.next
        mid.next = None
        while next:
            prev = curr
            curr = next
            next = next.next
            curr.next = prev
        
        first, second = head, curr
        while second:
            x, y = first.next, second.next
            first.next = second
            second.next = x
            first, second = x, y
