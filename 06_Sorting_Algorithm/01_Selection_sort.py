
def selectionSort(arr):
    n = len(arr)

    for i in range(n-1):
        minIndex = i
        for j in range(i+1, n):
            if arr[minIndex] > arr[j]:
                minIndex = j
        arr[minIndex], arr[i] = arr[i], arr[minIndex]

if __name__ == "__main__":
    arr = [877,97,904,64,321,300,198,70,9,31,6406,4984,2679,7046,94,684,681,35]
    selectionSort(arr)
    print("Sorted array elements are : ", arr)


# time complexity -> best, average, worst = O(N^2)