class Queue:
    def __init__(self, size):
        self.size = size
        self.front = -1
        self.rear = -1
        self.arr = [None] * size

    def enqueue(self, data):
        if self.rear == self.size -1:
            print("Queue is full.")
            return
        
        if self.front == self.rear == -1:
            self.front = self.rear = 0
        else:
            self.rear += 1

        self.arr[self.rear] = data
    
    def dequeue(self):
        if self.rear == self.front == -1:
            print("Queue already empty.")
            return
        
        value = self.arr[self.front]
        self.arr[self.front] = None
        
        if self.rear == self.front:
            self.rear = self.front = -1
        else:
            self.front += 1

        return value
    
    def display(self):
        if self.front == self.rear == -1:
            print("Queue is empty")
            return
        
        print("Queue elements are : ", end="")
        for i in range(self.front, self.rear+1):
            print(self.arr[i], end=", ")
        print()