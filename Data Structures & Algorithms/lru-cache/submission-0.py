class Node:
    def __init__(self, key: int = -1, val: int = 0):
        self.key = key
        self.val = val
        self.prev: Node | None = None
        self.next: Node | None = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache:dict[int,Node]={}
        self.cap=capacity
        self.tail=Node()
        self.head=Node()
        self.head.next=self.tail
        self.tail.prev=self.head

    def remove(self,node:Node):
        prev_node=node.prev
        next_node=node.next
        prev_node.next=next_node
        next_node.prev=prev_node

    def insert(self,node:Node):
        node.prev=self.head
        node.next=self.head.next
        self.head.next.prev=node
        self.head.next=node

    def get(self, key: int) -> int:
        n=self.cache.get(key)
        if not n:
            return -1
        self.remove(n)
        self.insert(n)
        return n.val

    def put(self, key: int, value: int) -> None:
        if self.cap==0:
            return
        
        if key in self.cache:
            node=self.cache[key]
            node.val=value
            self.remove(node)
            self.insert(node)
            return

        if len(self.cache)==self.cap:
            lru=self.tail.prev
            self.remove(lru)
            del self.cache[lru.key]

        node=Node(key,value)
        self.cache[key]=node
        self.insert(node)
            
