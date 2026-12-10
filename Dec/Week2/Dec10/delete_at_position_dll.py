""" Structure of a Doubly Linked List Node
class Node:
    def __init__(self, d):
        self.data = d
        self.prev = None
        self.next = None
"""

class Solution:
    def delPos(self, head, k):
        if head is None or k <= 0:
            return head
        curr = head
        for _ in range(1, k):
            if curr is None:
                return head
            curr = curr.next
        if curr is None:
            return head
        if curr.prev is not None:
            curr.prev.next = curr.next
        if curr.next is not None:
            curr.next.prev = curr.prev
        if head == curr:
            head = curr.next
        del curr
        return head