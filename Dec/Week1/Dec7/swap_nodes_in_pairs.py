class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]: # type: ignore
        dummy = ListNode(0, head) # type: ignore
        prev, cur = dummy, head

        while cur and cur.next:
            npn = cur.next.next
            second = cur.next

            second.next = cur
            cur.next = npn
            prev.next = second

            prev = cur
            cur = npn
        
        return dummy.next