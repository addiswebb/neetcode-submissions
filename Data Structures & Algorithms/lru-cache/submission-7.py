class Node:
    def __init__(self,key, val, next=None, prev=None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev
    def __str__(self) -> str:
        i = 0
        n = self
        s = ""
        while i < 10 and n:
            s += f"({n.key}|{n.val})->"
            n = n.next
            i+=1
        return s 
    def rev(self)->str:
        i = 0
        n = self
        s = ""
        while i < 10 and n:
            s += f"){n.key}(-<"
            n = n.prev
            i+=1
            if n.val == -1:
                break

        return s[::-1]

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = dict() # id -> node ref
        self.dummy = Node(-1,-1)
        self.tail = self.dummy
        self.capacity = capacity
        

    def get(self, key: int) -> int:
        if key in self.cache:
            return self._use(key)
        return -1

    def _use(self, key)->val:
        n = self.cache[key]
        # print("USE{",key,str(self.dummy.next) ,"|",self.tail.rev())
        if n != self.tail:
            p = n.prev
            if p is not None:
                p.next = n.next
            n.next.prev = p
            n.next = None
            n.prev = self.tail
            self.tail.next = n
            self.tail =self.tail.next
        # print("USE}",key,str(self.dummy.next) ,"|",self.tail.rev())
        return n.val



    def put(self, key: int, value: int) -> None:

        if key in self.cache:
            self.cache[key].val= value
            self._use(key)
        else:
            if len(self.cache) >= self.capacity:
                # print(f" - Dropping LRU ({self.dummy.next.key})")
                self.cache.pop(self.dummy.next.key)
                self.dummy = self.dummy.next

            n = Node(key,value,next=None, prev=self.tail)
            self.cache[key] = n
            self.tail.next = n
            self.tail = self.tail.next
            # print(f"ADD {key} {str(self.dummy.next)} | {self.tail.rev()}")

        # print(f"PUT: {key}:{value} {str(self.dummy.next)}")

