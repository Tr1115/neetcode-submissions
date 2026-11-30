class ListNode:
    def __init__(self, key, val, next=None, prev=None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self.hm = {}
        self.head = None
        self.tail = None
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key not in self.hm:
            return -1 

        node = self.hm[key]
        if node == self.tail:
            return node.val

        p = node.prev
        n = node.next

        if p:
            p.next = n
        else:
            self.head = n
        n.prev = p

        self.tail.next = node
        node.prev = self.tail
        node.next = None
        self.tail = node

        return node.val

    def put(self, key: int, value: int) -> None:
        if key not in self.hm:
            node = ListNode(key, value)
            if not self.head:
                self.head = node
                self.tail = node
            else:
                self.tail.next = node
                node.prev = self.tail
                self.tail = node
            
            self.hm[key] = node
        else:
            self.get(key)
            self.hm[key].val = value

        if len(self.hm) > self.capacity:
            del self.hm[self.head.key]
            self.head = self.head.next
            # if not self.head:
            #     self.tail = None
            self.head.prev = None
