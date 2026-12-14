class Solution:
    def rotateDLL(self, head, p):
        if head is None or head.next is None or p == 0:
            return head

        n = 1
        tail = head
        while tail.next is not None:
            tail = tail.next
            n += 1

        p = p % n
        if p == 0:
            return head
            
        tail.next = head
        head.prev = tail

        new_head = head
        for _ in range(p):
            new_head = new_head.next

        new_tail = new_head.prev
        new_tail.next = None
        new_head.prev = None
        return new_head