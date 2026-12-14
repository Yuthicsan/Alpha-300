class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Solution:
    def mergeSortDLL(self, head):
        if head is None or head.next is None:
            return head

        slow = head
        fast = head
        while fast.next is not None and fast.next.next is not None:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None
        if second is not None:
            second.prev = None

        left = self.mergeSortDLL(head)
        right = self.mergeSortDLL(second)

        dummy = Node(0)
        tail = dummy

        while left is not None and right is not None:
            if left.data <= right.data:
                tail.next = left
                left.prev = tail
                left = left.next
            else:
                tail.next = right
                right.prev = tail
                right = right.next
            tail = tail.next

        rem = left if left is not None else right
        if rem is not None:
            tail.next = rem
            rem.prev = tail

        new_head = dummy.next
        if new_head is not None:
            new_head.prev = None
        return new_head