class Node:
    def __init__(self, x):
        self.data = x
        self.prev = None
        self.next = None
def isPalindrome(head):
    if head is None:
        return True
    left = head
    right = head
    while right.next is not None:
        right = right.next
    while left != right and left.prev != right:
        if left.data != right.data:
            return False
        left = left.next
        right = right.prev
    
    return True