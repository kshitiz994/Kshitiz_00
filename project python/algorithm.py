def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
numbers = [1,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59] 
target = 37                            
result = binary_search(numbers, target)
if result != -1:
    print(f"Found {target} at index {result}")
else:
    print("Target not found")