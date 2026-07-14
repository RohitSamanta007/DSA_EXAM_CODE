
def bubbleSort(arr):
    n = len(arr)

    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        
        if swapped == False:
            break

if __name__ == "__main__":
    arr = [877,97,904,64,321,300,198,70,9,31,6406,4984,2679,7046,94,684,681,35]
    bubbleSort(arr)
    print("Sorted array elements are : ", arr)

# Time complexity : 
    # Best case (array is already sorted) : O(N)
    # Average : O(N^2)
    # Worst Case (array is inversly sorted ) : O(N^2)
# Sc - O(1)