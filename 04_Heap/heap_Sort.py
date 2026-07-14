
def heapify(arr, size, i):
    left = i * 2 + 1
    right = i * 2 + 2
    largest = i

    if left < size and arr[left] > arr[largest]:
        largest = left

    if right < size and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, size, largest)

def heapSort(arr):
    n = len(arr)

    # create max heap
    # the first index of a non-leaf element is in the index of n//2 -1
    # srarts from the last non-leaf node down to 0
    for i in range(n//2 -1, -1, -1):
        heapify(arr, n, i)
    
    # extract element from the heap
    for i in range(n-1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    

if __name__ == "__main__":
    arr = [20, 10, 5, 3, 30, 25, 21, 12, 11, 3]
    heapSort(arr)
    print("Sorted array elements are : ", end="")
    for i in arr:
        print(i, end=", ")


    # Best Time complexity - O(N Log N)
    # Worst Time complexity - O(N Log N)
    # Average Time complexity - O(N Log N)
    # Space Complexity : O(1)