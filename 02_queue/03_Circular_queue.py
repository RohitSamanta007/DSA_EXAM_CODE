class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = self.rear = -1

    def insert(self, data):
        if (self.rear + 1) % self.size == self.front :
            print("Queue is full.")
            return
        
        if self.front == -1:
            self.front = self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.size
        
        self.queue[self.rear] = data

    def delete(self):
        if self.front == -1:
            return "Queue is empty"
        
        deleted_value = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        return deleted_value
    
    def display(self):
        print("The elements in circular queue is : ", end="")
        for i in self.queue:
            if i is None:
                continue
            print(i, end=", ")
        print()
        


if __name__ == "__main__":
    c1 = CircularQueue(5)
    c1.insert(10)
    c1.insert(20)
    c1.insert(30)
    c1.insert(40)
    c1.insert(50)
    c1.display()
    c1.delete()
    c1.delete()
    c1.display()
