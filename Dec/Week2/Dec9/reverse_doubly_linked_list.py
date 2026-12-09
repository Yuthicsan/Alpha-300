class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
class Solution:
    def reverse(self, head):
        if head is None or head.next is None:
            return head
        curr = head
        new_head = None
        while curr is not None:
            temp = curr.prev
            curr.prev = curr.next
            curr.next = temp
            new_head = curr
            curr = curr.prev
        return new_head