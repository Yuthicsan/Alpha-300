''' Structure of Doubly Linked List Node
class Node:
	def __init__(self, data):
		self.data = data
		self.next = None
		self.prev = None

'''
class Solution:
    def insertAtPos(self, head, p, x):
        nodes = []
        curr = head

        while curr is not None:
            nodes.append(curr)
            curr = curr.next
        newNode = Node(x)
        pNode = nodes[p]
        newNode.next = pNode.next
        newNode.prev = pNode

        if pNode.next is not None:
            pNode.next.prev = newNode

        pNode.next = newNode

        return head