class DLLNode:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None


class MyDoublyLinkedList:
    def __init__(self):
        self.head = DLLNode(0) 
        self.tail = DLLNode(0) 
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1

        if index < self.size // 2:
            curr = self.head.next
            for _ in range(index):
                curr = curr.next
        else:
            curr = self.tail.prev
            for _ in range(self.size - 1 - index):
                curr = curr.prev
        return curr.val

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size:
            return
        if index < 0:
            index = 0

        if index <= self.size // 2:
            succ = self.head.next
            for _ in range(index):
                succ = succ.next
        else:
            succ = self.tail
            for _ in range(self.size - index):
                succ = succ.prev

        pred = succ.prev
        new_node = DLLNode(val)
        new_node.prev = pred
        new_node.next = succ
        pred.next = new_node
        succ.prev = new_node
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return

        if index < self.size // 2:
            target = self.head.next
            for _ in range(index):
                target = target.next
        else:
            target = self.tail.prev
            for _ in range(self.size - 1 - index):
                target = target.prev

        pred = target.prev
        succ = target.next
        pred.next = succ
        succ.prev = pred
        self.size -= 1