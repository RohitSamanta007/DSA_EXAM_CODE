
def binarySearch(arr, target):
    start = 0
    end = len(arr) - 1

    while start <= end:
        # mid = (start + end) // 2
        mid = start + (end - start) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            end = mid -1
        else:
            start = mid + 1

    return -1

if __name__ == "__main__":
    arr = [3, 5, 6, 8, 9, 10, 12, 25, 30, 42, 56]
    result = binarySearch(arr, 56)
    if result == -1:
        print("Not found")
    else:
        print("Found on index : ", result)