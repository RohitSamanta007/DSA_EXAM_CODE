class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class Circular_Linked_List:
    def __init__(self):
        self.head = None

    def display(self):
        if self.head is None:
            print("Empty linked list")
            return
        
        temp = self.head.next
        print("Linked list elements are : ", end="")
        while True:
            print(temp.data, end=" -> ")
            if temp == self.head:
                break
            else:
                temp = temp.next
        print()
    
    def get_length(self):
        if self.head is None:
            return 0
        else:
            count = 0
            temp = self.head.next
            while True:
                count = count + 1
                if temp == self.head:
                    break
                else:
                    temp = temp.next
            return count

    def insert_at_begining(self, data):
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
            newNode.next = newNode
        else:
            newNode.next = self.head.next
            self.head.next = newNode

    def insert_at_end(self, data):
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
            newNode.next = newNode
        else:
            newNode.next = self.head.next
            self.head.next = newNode
            self.head = newNode
    
    def insert_at_index(self, data, index):
        if index<0 or index>self.get_length():
            return
        if index == 0:
            self.insert_at_begining(data)
        elif index == self.get_length():
            self.insert_at_end(data)
        else:
            count = 0
            temp = self.head.next
            while temp != self.head and count < index-1:
                count += 1
                temp = temp.next
            newNode = Node(data)
            newNode.next = temp.next
            temp.next = newNode

    def remove_from_begining(self):
        if self.head is None:
            return
        
        if self.head.next == self.head:
            temp = self.head
            self.head = None
            del temp
        else:
            temp = self.head.next
            self.head.next = temp.next
            temp.next = None
            del temp

    def remove_from_end(self):
        if self.head is None:
            return
        
        if self.head.next == self.head:
            temp = self.head
            self.head = None
            del temp
        else:
            temp = self.head.next
            while temp.next != self.head:
                temp = temp.next
            temp.next = self.head.next
            curr = self.head
            self.head = temp
            curr.next = None
            del curr


if __name__ == "__main__":
    c1 = Circular_Linked_List()
    c1.insert_at_begining(10)
    c1.insert_at_begining(20)
    c1.insert_at_begining(30)
    c1.display()
    c1.insert_at_end(40)
    c1.insert_at_end(50)
    c1.insert_at_end(60)
    c1.display()
    c1.insert_at_index(100, 1)
    c1.display()
    c1.insert_at_index(200, 6)
    c1.display()
    c1.insert_at_index(300, 8)
    c1.display()
    c1.remove_from_begining()
    c1.display()
    c1.remove_from_end()
    c1.display()
    print(c1.get_length())