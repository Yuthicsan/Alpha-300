class Solution:
    def insertAtFront(self, head, x):
        new_node = Node(x) # type: ignore
        new_node.next = head
        return new_node