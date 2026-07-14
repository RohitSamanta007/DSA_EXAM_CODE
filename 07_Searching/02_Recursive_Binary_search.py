
def solve(arr, start, end, target):
    if start > end:
        return -1
    
    mid = start + (end - start) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return solve(arr, start, mid-1, target)
    else:
        return solve(arr, mid+1, end, target)

def binarySearch(arr, target):
    return solve(arr, 0, len(arr)-1, target)

if __name__ == "__main__":
    arr = [3, 5, 6, 8, 9, 10, 12, 25, 30, 42, 56]
    result = binarySearch(arr, 42)
    if result == -1:
        print("Not found")
    else:
        print("Found on index : ", result)