class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
    
    def print(self):
        if self.head is None:
            print("Empty Doubly Linked list.")
            return
        
        print("Doubly Linked list elements : ", end="")
        temp = self.head
        while temp:
            print(str(temp.data), end=" -> ")
            temp = temp.next
        print()

    def get_length(self):
        count = 0
        temp = self.head
        while temp:
            temp = temp.next
            count += 1
        return count

    def insert_At_begining(self, data):
        newNode = Node(data)
        newNode.next = self.head
        if(self.head is not None):
            self.head.prev = newNode
        self.head = newNode
    
    def insert_at_end(self, data):
        newNode = Node(data)
        temp = self.head
        while temp.next:
            temp = temp.next
        newNode.prev = temp
        temp.next = newNode
    
    def insert_at_index(self, data, index):
        if index<0 or index>self.get_length():
            return
        if index == 0 :
            self.insert_At_begining(data)
            return
        
        newNode = Node(data)
        count = 0
        temp = self.head
        while temp and count<index-1:
            count += 1
            temp = temp.next

        newNode.next = temp.next
        newNode.prev = temp
        temp.next = newNode
    
    def remove_from_begining(self):
        if self.head is None:
            return
        
        temp = self.head
        self.head = self.head.next
        self.head.prev = None
        temp.next = None
        del temp

    def remove_from_end(self):
        if self.head is None:
            return
        temp = self.head
        prev = None
        while temp.next:
            prev = temp
            temp = temp.next

        prev.next = None
        del temp
        

    def remove_at_index(self, index):
        if self.head is None:
            return
        if index<0 and index>=self.get_length():
            return
        if index == 0:
            self.remove_from_begining()
            return
        if index == self.get_length()-1:
            self.remove_from_end()
            return
        temp = self.head
        count = 0
        while temp.next and count<index:
            temp = temp.next
            count = count + 1
        # print(temp.data)
        prevNode = temp.prev
        nextNode = temp.next
        prevNode.next = nextNode
        if nextNode: 
            nextNode.prev = prevNode
        temp.next = None
        temp.prev = None
        del temp

    def remove_value(self, value):
        if self.head is None:
            return
        if self.head.data == value:
            self.remove_from_begining()
            return
        temp = self.head
        while(temp and temp.data != value):
            temp = temp.next
        prevNode = temp.prev
        nextNode = temp.next
        prevNode.next = nextNode
        if nextNode: 
            nextNode.prev = prevNode
        temp.next = None
        temp.prev = None
        del temp


if __name__ == "__main__":
    d1 = DoublyLinkedList()
    d1.insert_At_begining(10)
    d1.insert_At_begining(20)
    d1.print()
    d1.insert_at_end(30)
    d1.insert_at_end(40)
    d1.print()
    d1.insert_at_index(100, 0)
    d1.insert_at_index(200, 5)
    d1.insert_at_index(300, 5)
    d1.print()
    d1.remove_from_begining()
    d1.print()
    d1.remove_from_end()
    d1.print()
    d1.remove_at_index(2)
    d1.print()
    d1.remove_at_index(2)
    d1.print()
    d1.remove_value(20)
    d1.print()