class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Solution:
    def insertAtHead(self, head, x):
        new_node = Node(x)
        new_node.next = head

        if head is not None:
            head.prev = new_node

        return new_node