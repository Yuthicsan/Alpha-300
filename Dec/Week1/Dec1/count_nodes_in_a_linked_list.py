class Solution:
    def getCount(self, head):
        ans = 0
        curr = head

        while curr is not None:
            ans += 1
            curr = curr.next

        return ans