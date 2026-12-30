# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        nodes = []
        while head:
            nodes.append(head)
            head = head.next
        
        dummy = ListNode()
        tail = dummy
        length = int(len(nodes))
        for i in range((length+1)//2):
            tail.next = nodes[i]
            tail = tail.next
            tail.next = nodes[length-1-i]
            tail = tail.next
        tail.next = None


        