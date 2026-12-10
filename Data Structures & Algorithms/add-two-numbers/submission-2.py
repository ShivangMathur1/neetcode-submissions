# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l3 = ListNode(0, None)
        curr = l3
        carry = 0

        # while l1 and l2:
        #     val = l1.val + l2.val + carry
        #     carry = int(val / 10)
        #     val %= 10

        #     curr.next = ListNode(val, None)
        #     curr = curr.next
        #     l1 = l1.next
        #     l2 = l2.next
        
        while l1 or l2 or carry:
            val = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
            carry = int(val / 10)
            val %= 10

            curr.next = ListNode(val, None)
            curr = curr.next

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None  
        
        return l3.next