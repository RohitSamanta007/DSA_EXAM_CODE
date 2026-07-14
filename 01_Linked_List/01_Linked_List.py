class Node: 
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def print(self):
        if self.head is None:
            print("Linked list is empty")
            return
        
        temp = self.head
        print("Linked list elements are : ", end=" ")
        while temp:
            print(str(temp.data), end=" -> ")
            temp = temp.next
        print()
    
    def get_length(self):
        count = 0
        temp = self.head
        while temp:
            count += 1
            temp = temp.next
        return count
    
    def insert_at_begining(self, data):
        newNode = Node(data)
        newNode.next = self.head
        self.head = newNode
    
    def insert_at_end(self, data):
        newNode = Node(data)
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = newNode
    
    def insert_at_index(self, data, index):
        length = self.get_length()
        if(index < 0 or index>length):
            return
        
        if index == 0:
            self.insert_at_begining(data)
            return
        
        count = 0
        temp = self.head
        while temp and count<index-1 :
            temp = temp.next
            count += 1
        
        newNode = Node(data)
        newNode.next = temp.next
        temp.next = newNode


    def remove_from_begining(self):
        if self.head is None:
            return
        temp = self.head
        self.head = self.head.next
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
        if index<0 or index>=self.get_length():
            return
        count = 0
        temp = self.head
        while temp and count<index-1:
            temp = temp.next
            count += 1

        tempNext = temp.next
        if tempNext.next:
            temp.next = tempNext.next
        else:
            temp.next = None

    def remove_value(self, value):
        if self.head is None: 
            return
        if self.head.data == value:
            self.remove_from_begining()
            return
        
        prevNode = None
        temp = self.head
        while temp and temp.data != value:
            prevNode = temp
            temp = temp.next
        
        prevNode.next = temp.next
        temp.next = None
        del temp
        

if __name__ == "__main__":
    l1 = LinkedList()
    l1.insert_at_begining(10)
    l1.insert_at_begining(20)
    l1.insert_at_begining(30)
    l1.print()
    l1.insert_at_end(40)
    l1.insert_at_end(50)
    l1.print()
    l1.insert_at_index(100, 2)
    l1.insert_at_index(110, 3)
    l1.print()
    l1.remove_at_index(2)
    l1.print()
    l1.remove_at_index(5)
    l1.print()
    l1.remove_from_begining()
    l1.print()
    l1.remove_from_end()
    l1.print()
    l1.remove_value(110)
    l1.print()
    l1.remove_value(10)
    l1.print()
    l1.remove_value(20)
    l1.print()
    l1.insert_at_index(100, 0)
    l1.print()
    l1.insert_at_index(200, 1)
    l1.print()
