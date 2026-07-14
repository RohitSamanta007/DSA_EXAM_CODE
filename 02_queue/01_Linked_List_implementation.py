class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedListQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        new_node = Node(data)
        
        # If queue is empty, the new node is both front and rear
        if self.rear is None:
            self.front = self.rear = new_node
            return
            
        # Add the new node to the end and update rear
        self.rear.next = new_node
        self.rear = new_node

    def dequeue(self):
        # If the queue is empty, return None
        if self.is_empty():
            print("Queue is empty!")
            return None
            
        # Extract the data from the front node
        temp = self.front
        self.front = temp.next
        
        # If front becomes None, the queue is now empty, so update rear
        if self.front is None:
            self.rear = None
            
        return temp.data

    def peek(self):
        # Return the front item without removing it
        if self.is_empty():
            return None
        return self.front.data