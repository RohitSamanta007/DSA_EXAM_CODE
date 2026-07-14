class MinHeap :
    def __init__(self, capacity):
        self.capacity = capacity
        self.size = 0
        self.arr = [0] * capacity

    # return the parent index of i
    def parent(self, i):
        return (i-1) // 2
    
    # return the left child index of i
    def left(self, i):
        return i*2 + 1
    
    # return the right child index of i
    def right(self, i):
        return i*2 + 2
    
    def insert(self, x):
        if self.size == self.capacity:
            print("Binary Heap Overflow")
            return

        # Place new element at the end
        self.arr[self.size] = x
        k = self.size  # index of inserted element
        self.size += 1

        # Bubble up to fix min-heap property
        while k != 0 and self.arr[self.parent(k)] > self.arr[k]: #  less than for max heap 
            self.arr[self.parent(k)], self.arr[k] = self.arr[k], self.arr[self.parent(k)]
            k = self.parent(k)

    def heapify(self, index):
        left = self.left(index)
        right = self.right(index)
        smallest = index

        if left < self.size and self.arr[left] < self.arr[smallest]:
            smallest = left
        if right < self.size and self.arr[right] < self.arr[smallest]:
            smallest = right

        if smallest != index:
            self.arr[smallest], self.arr[index] = self.arr[index], self.arr[smallest]
            self.heapify(smallest)

    def delete(self, val):
        index = 0
        for i in range(self.size):
            if self.arr[i] == val:
                index = i
                break
        
        # swap the the value with the last element
        self.arr[index], self.arr[self.size-1] = self.arr[self.size-1], self.arr[index]
        self.arr.pop(self.size-1) # remove the last element which is to be deleted
        self.size -= 1

        # run the heapify function if index is not the last 
        if index < self.size:
            self.heapify(index)

    def print(self):
        print("The elements in the heap is : ", end="")
        for i in range(self.size):
            print(self.arr[i], end=", ")
        print()

if __name__ == "__main__":
    h = MinHeap(10)
    h.insert(4)
    h.print()
    h.insert(1)
    h.insert(2)
    h.insert(6)
    h.insert(7)
    h.insert(3)
    h.insert(8)
    h.insert(5)


    h.delete(1)

    h.print()
