class Stack:
    def __init__(self, size):
        self.top = -1
        self.size = size
        self.array = [0] * size

    def push(self, val):
        if self.top == self.size -1:
            print("Stack is full")
        else:
            self.top += 1
            self.array[self.top] = val
    
    def pop(self):
        if self.top == -1:
            print("Stack is empty")
        else:
            value = self.array[self.top]
            self.top -= 1
            return value
    
    def getTop(self):
        if(self.top == -1):
            print("Stack is empty")
        else:
            return self.array[self.top]

    def isEmpty(self):
        return self.top == -1
    
if __name__ == "__main__":
    st = Stack(10)
    print(st.isEmpty())
    st.push(10)
    st.push(20)
    st.push(30)

    print(st.isEmpty())
    print(st.getTop())

    print(st.pop())
    print(st.pop())
    
    print(st.isEmpty())
    print(st.getTop())