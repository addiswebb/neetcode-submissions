# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        a,b = head, head.next
        length = 1 if head else 0
        while b:
            length+=1
            a = a.next
            b = b.next
            if not b:
                break
            length+=1
            b = b.next
        if length==n:
            return head.next

        # Nth -> Nth+2 (skip Nth+1)
        nth = head
        
        for i in range(length-n-1):
            nth = nth.next
        if nth: 
            print(nth.val)
            end = nth.next.next if nth.next else None
            nth.next = end
        return head
