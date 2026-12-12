class Node: 
    def __init__(self):
        self.data = None
        self.prev = None
        self.next = None

def countTriplets( head, x):

    ptr1 = head
    ptr2 = None
    ptr3 = None
    count = 0

    while (ptr1 != None ):
        ptr2 = ptr1.next
        while ( ptr2 != None ):
            ptr3 = ptr2.next
            while ( ptr3 != None ):
                if ((ptr1.data + ptr2.data + ptr3.data) == x):

                    count = count + 1
                ptr3 = ptr3.next
            ptr2 = ptr2.next
        ptr1 = ptr1.next

    return count
def insert(head, data):
    temp = Node()
    temp.data = data
    temp.next = temp.prev = None

    if ((head) == None):
        (head) = temp
    else :
        temp.next = head
        (head).prev = temp
        (head) = temp
    return head