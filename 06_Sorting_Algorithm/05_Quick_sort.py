
def getIndex(arr, start, end):
    count = 0
    for i in range(start+1, end+1):
        if arr[start] >= arr[i]:
            count += 1

    index = start + count
    arr[start], arr[index] = arr[index], arr[start] 

    i = start
    j = end

    while i<index and j>index:
        while arr[i] <= arr[index]:
            i += 1
        while arr[j] > arr[index]:
            j -= 1
        
        if i<index and j>index:
            arr[i], arr[j] = arr[j], arr[i]

    return index

def solve(arr, start, end):
    if start >= end :
        return 
    
    index = getIndex(arr, start, end)
    solve(arr, start, index-1)
    solve(arr, index+1, end)

def quickSort(arr):
    n = len(arr)
    solve(arr, 0, n-1)

if __name__ == "__main__":
    arr = [877,97,904,64,321,300,198,70,9,31,6406,4984,2679,7046,94,684,681,35]
    quickSort(arr)
    print("Sorted array elements are : ", arr)
