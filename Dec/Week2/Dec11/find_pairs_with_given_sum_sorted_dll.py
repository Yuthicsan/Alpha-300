# Structure of Doubly Linked List Node
'''
class Node:
    def __init__(self, val):
        self.data = val
        self.next = None
        self.prev = None
'''

class Solution:
    def givenSumPairs(self, head, target):
        ans = []
        if head is None or head.next is None:
            return ans

        left = head
        right = head
        while right.next is not None:
            right = right.next

        while left is not right and right.next is not left:
            curr_sum = left.data + right.data
            if curr_sum == target:
                ans.append([left.data, right.data])
                left = left.next
                right = right.prev
            elif curr_sum < target:
                left = left.next
            else:
                right = right.prev

        return ans