class Solution:
    def addOne(self, head):
        prev = None
        curr = head
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        rev_head = prev

        curr = rev_head
        carry = 1
        while curr is not None and carry > 0:
            total = curr.data + carry
            curr.data = total % 10
            carry = total // 10

            if curr.next is None and carry > 0:
                curr.next = Node(carry) # type: ignore
                carry = 0
                break
            curr = curr.next
        prev = None
        curr = rev_head
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev