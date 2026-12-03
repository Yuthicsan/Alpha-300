class Solution:
    def reverseBetween(self, head: ListNode, left: int, right: int) -> ListNode: # type: ignore
        if head is None or left == right:
            return head

        dummy = ListNode(0) # type: ignore
        dummy.next = head
        prev = dummy
        for _ in range(left - 1):
            prev = prev.next
        curr = prev.next
        for _ in range(right - left):
            temp = curr.next
            curr.next = temp.next
            temp.next = prev.next
            prev.next = temp

        return dummy.next