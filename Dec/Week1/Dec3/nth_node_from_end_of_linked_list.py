class Solution:
    def getKthFromLast(self, head, k):
        fast = head
        slow = head
        for _ in range(k):
            if fast is None:
                return -1
            fast = fast.next
        while fast is not None:
            slow = slow.next
            fast = fast.next

        return slow.data