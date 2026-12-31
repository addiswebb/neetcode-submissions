# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        n1 = 0
        t1 = l1
        x = 1
        while t1:
            n1+=t1.val*x
            x*=10
            t1 = t1.next
            
        n2 = 0
        t2 = l2
        x=1
        while t2:
            n2+=t2.val*x
            x*=10
            t2 = t2.next
        n = n1+n2
        if n == 0:
            return ListNode(0)
        print(n1,n2,n)
        dummy = ListNode()
        tail = dummy
        while n > 0:
            tail.next = ListNode(n%10)
            n//=10
            tail=tail.next
        return dummy.next