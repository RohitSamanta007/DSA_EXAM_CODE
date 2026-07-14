
def merge(arr, start, mid, end):
    s1 = mid - start + 1
    s2 = end -mid

    left = [0] * s1
    right = [0] * s2

    for i in range(s1):
        left[i] = arr[start+i]

    for i in range(s2):
        right[i] = arr[mid+1+i]

    i = j = 0
    k = start

    while i<s1 and j<s2:
        if left[i]<right[j]:
            arr[k] = left[i]
            i += 1
            k +=1
        else:
            arr[k] = right[j]
            j += 1
            k += 1
    while i<s1:
        arr[k] = left[i]
        i += 1
        k += 1
    while j<s2:
        arr[k] = right[j]
        j += 1
        k += 1

def solve(arr, start, end):
    if start >= end:
        return
    mid = (start + end) // 2
    solve(arr, start, mid)
    solve(arr, mid+1, end)
    merge(arr, start, mid, end)

def MergeSort(arr):
    n = len(arr)
    solve(arr, 0, n-1)

if __name__ == "__main__":
    arr = [877,97,904,64,321,300,198,70,9,31,6406,4984,2679,7046,94,684,681,35]
    MergeSort(arr)
    print("Sorted array elements are : ", arr)
