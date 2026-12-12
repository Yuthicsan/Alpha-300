class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class Solution:
    def moveToFront(self, head: Node, node: Node) -> None:
        if node is None or head.next is node:
            return

        node.prev.next = node.next
        node.next.prev = node.prev
        first = head.next
        node.prev = head
        node.next = first
        head.next = node
        first.prev = node