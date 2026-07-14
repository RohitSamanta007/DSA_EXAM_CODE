class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

class Stack:
    def __init__(self):
        self.head = None

    def display_stack(self):
        if self.head is None:
            print("Stack is empty")
        else:
            temp = self.head
            print("Stack elements are : ", end="")
            while temp:
                print(temp.data, end=", ")
                temp = temp.next
            print()
    
    def top(self):
        if self.head is None:
            return -1
        else:
            return self.head.data
        
    def isEmpty(self):
        if self.head is None:
            return True
        else:
            return False
        
    def push(self, data):
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
        else:
            newNode.next = self.head
            self.head = newNode
    
    def pop(self):
        if self.head is None:
            return -1
        else:
            temp = self.head
            self.head = self.head.next
            deletedValue = temp.data
            temp.next = None
            del temp
            return deletedValue
        

if __name__ == "__main__":
    st = Stack()
    st.push(10)
    st.push(20)
    st.push(30)
    st.push(40)
    st.display_stack()
    print(st.top())
    print(st.pop())
    st.display_stack()
    print(st.isEmpty())
    print(st.top())
    st.pop()
    st.pop()
    print(st.top())
    st.display_stack()