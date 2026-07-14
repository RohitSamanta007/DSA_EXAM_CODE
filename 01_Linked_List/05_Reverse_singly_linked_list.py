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
    

    def reverse(self):
        prev = None
        curr = self.head

        while curr:
            nextElement = curr.next
            curr.next = prev
            prev = curr
            curr = nextElement
        self.head = prev
    
if __name__ == "__main__":
    l1 = LinkedList()
    
    for i in range(10, 110, 10):
        l1.insert(i)
    l1.display()
    l1.reverse()
    l1.display()
    l1.reverse()
    l1.display()