class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class Solution:
    def deleteLastNode(self, head: Node, tail: Node) -> Node:
        if head.next is tail:
            return None

        lru = tail.prev
        lru.prev.next = tail
        tail.prev = lru.prev

        lru.prev = None
        lru.next = None
        return lru