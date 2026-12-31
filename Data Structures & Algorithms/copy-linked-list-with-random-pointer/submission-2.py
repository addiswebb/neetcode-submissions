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
        if not head:
            return None
        indices = dict()
        tmp = head
        i = 0
        while tmp:
            indices[tmp] = i
            i+=1
            tmp = tmp.next

        new_head = Node(-1)
        tail = new_head
        randoms = []
        refs = []
        while head:
            tail.next = Node(head.val)
            randoms.append(indices[head.random] if head.random else None)
            refs.append(tail.next)
            head = head.next
            tail = tail.next

        tmp = new_head.next
        for r in randoms:
            if r is not None:
                tmp.random = refs[r]
            
            tmp = tmp.next

        return new_head.next

