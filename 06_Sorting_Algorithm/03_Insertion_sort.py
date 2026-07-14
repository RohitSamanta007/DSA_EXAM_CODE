
def insertionSort(arr):
    n = len(arr)
    
    for i in range(1, n):
        key = arr[i]
        j = i-1
        while j>=0 and arr[j]>key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key

if __name__ == "__main__":
    arr = [877,97,904,64,321,300,198,70,9,31,6406,4984,2679,7046,94,684,681,35]
    insertionSort(arr)
    print("Sorted array elements are : ", arr)
