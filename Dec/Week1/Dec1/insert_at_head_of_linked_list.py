class Solution:
    def insertAtFront(self, head, x):
        new_node = Node(x)
        new_node.next = head
        return new_node