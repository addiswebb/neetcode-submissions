# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail=dummy
        carry =0
        while l1 or l2:
            n1 = l1.val if l1 else 0
            n2 = l2.val if l2 else 0
            n = n1+n2+carry
            carry=0
            if n > 9:
                carry = 1
                n %=10
            tail.next = ListNode(n)
            tail = tail.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        if carry==1:
            tail.next=ListNode(1)
        return dummy.next