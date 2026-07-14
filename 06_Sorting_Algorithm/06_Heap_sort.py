
def heapify(arr, n, i):
    largest = i
    left = 2*i + 1
    right = 2*i + 2

    if left<n and arr[left] > arr[largest]:
        largest = left

    if right<n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[largest], arr[i] = arr[i], arr[largest]
        heapify(arr, n, largest)

def heapSort(arr):
    n = len(arr)

    # build max heap
    for i in range(n//2 -1, -1, -1):
        heapify(arr, n, i)
    
    # sort 
    for i in range(n-1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

if __name__ == "__main__":
    arr = [877,97,904,64,321,300,198,70,9,31,6406,4984,2679,7046,94,684,681,35]
    heapSort(arr)
    print("Sorted array elements are : ", arr)
