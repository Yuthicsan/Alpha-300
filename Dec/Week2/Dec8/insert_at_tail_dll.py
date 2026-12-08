class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Solution:
    def insertAtTail(self, head, x):
        new_node = Node(x)

        if head is None:
            return new_node

        curr = head
        while curr.next is not None:
            curr = curr.next

        curr.next = new_node
        new_node.prev = curr

        return head