class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class Solution:
    def insertionSortDLL(self, head):
        if head is None or head.next is None:
            return head

        dummy = Node(0)
        curr = head

        while curr is not None:
            nxt = curr.next

            pos = dummy
            while pos.next is not None and pos.next.data < curr.data:
                pos = pos.next

            curr.next = pos.next
            if pos.next is not None:
                pos.next.prev = curr
            pos.next = curr
            curr.prev = pos

            curr = nxt

        new_head = dummy.next
        if new_head is not None:
            new_head.prev = None
        return new_head