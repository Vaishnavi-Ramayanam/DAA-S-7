def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = [5, 3, 7, 2, 9]
target = 7

index = linear_search(arr, target)
print("Found at index:", index)
