# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        a,b = list1,list2
        start = ListNode()
        head = start
        while a and b:
            add = None
            if a.val < b.val:
                head.next = a
                a = a.next
            else:
                head.next = b
                b = b.next
            head = head.next
        if a:
            head.next = a
        if b:
            head.next = b

        return start.next
