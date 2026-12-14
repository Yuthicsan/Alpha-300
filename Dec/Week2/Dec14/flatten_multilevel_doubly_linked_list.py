class Node:
    def __init__(self, val, prev=None, next=None, child=None):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child


class Solution:
    def flatten(self, head: Node) -> Node:
        if head is None:
            return None

        stack = []
        curr = head

        while curr is not None:
            if curr.child is not None:
                if curr.next is not None:
                    stack.append(curr.next)

                curr.next = curr.child
                curr.child.prev = curr
                curr.child = None

            if curr.next is None and len(stack) > 0:
                nxt = stack.pop()
                curr.next = nxt
                nxt.prev = curr

            curr = curr.next

        return head