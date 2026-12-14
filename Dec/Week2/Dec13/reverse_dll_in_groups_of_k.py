class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class Solution:
    def reverseKGroup(self, head, k):
        if head is None or head.next is None or k <= 1:
            return head

        curr = head
        new_head = None
        prev_group_tail = None

        while curr is not None:
            group_first = curr
            group_last = None
            count = 0

            while curr is not None and count < k:
                nxt = curr.next
                curr.next = group_last
                curr.prev = nxt
                group_last = curr
                curr = nxt
                count += 1

            if new_head is None:
                new_head = group_last
                new_head.prev = None
            else:
                prev_group_tail.next = group_last
                group_last.prev = prev_group_tail

            prev_group_tail = group_first

        return new_head