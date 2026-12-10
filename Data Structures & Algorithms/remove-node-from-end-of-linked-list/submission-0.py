# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        root = ListNode(0, head)

        curr = root
        removal = root
        i = 0
        while curr.next:
            curr = curr.next
            i += 1
            if i > n:
                removal = removal.next
        
        removal.next = removal.next.next

        return root.next
