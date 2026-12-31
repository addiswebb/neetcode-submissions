"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        tmp = head
        new_head = Node(-1)
        tail = new_head
        refs = dict()
        while head:
            tail.next = Node(head.val, random=head.random)
            refs[head] = tail.next
            head = head.next
            tail = tail.next
        
        tmp = new_head.next
        while tmp:
            if tmp.random is not None:
                tmp.random = refs[tmp.random]
            tmp = tmp.next
        return new_head.next
        
