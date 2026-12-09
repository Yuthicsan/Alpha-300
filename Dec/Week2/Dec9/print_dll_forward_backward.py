class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Solution:
    def printForwardAndBackward(self, head):
        if head is None:
            return

        curr = head
        tail = None
        while curr is not None:
            print(curr.data, end=" ")
            tail = curr
            curr = curr.next
        print()
        curr = tail
        while curr is not None:
            print(curr.data, end=" ")
            curr = curr.prev
        print()