class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def display(self):
        if self.head is None:
            print("Linked list empty")
        else:
            print("Linked list elements are : ", end="")
            temp = self.head
            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next
            print()
    
    def insert(self, data):
        newNode = Node(data)
        if self.head is None:
            self.head = self.tail = newNode
        else:
            self.tail.next = newNode
            self.tail = newNode

def marge_two_sorted_list(l1, l2):
    result = Node(0)
    tail = result
    while l1 and l2:
        if l1.data < l2.data:
            tail.next = l1
            tail = tail.next
            l1 = l1.next
        else:
            tail.next = l2
            tail = tail.next
            l2 = l2.next
    while l1:
        tail.next = l1
        tail = tail.next
        l1 = l1.next
    while l2:
        tail.next = l2
        tail = tail.next
        l2 = l2.next
    return result.next

if __name__ == "__main__":
    l1 = LinkedList()
    l1.insert(10)
    l1.insert(30)
    l1.insert(50)
    l1.insert(70)
    l1.display()

    l2 = LinkedList()
    l2.insert(20)
    l2.insert(40)
    l2.insert(60)
    l2.insert(80)
    l2.insert(100)
    l2.display()

    l3 = LinkedList()
    l3.head = marge_two_sorted_list(l1.head, l2.head)
    l3.display()