# Binary Search
# Time complexity - o(log n)
# Space complexity - o(1) (iterative approach)

def binary_search(arr, target):
    low,high = 0,len(arr)-1

    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]

        if guess == target:
            return mid
        elif guess > target:
            high = mid - 1
        else:
            low = mid + 1
    return -1

# Usage

numbers = [1,2,3,4,5,6,7,8,9,10] # Array must be sorted
print(binary_search(numbers, 5))
print(binary_search(numbers, 11))


# Production code
import bisect


def fast_binary_search(arr, target):
    index =  bisect.bisect_left(arr, target)

    if index < len(arr) and arr[index] == target:
        return index
    return -1

numbers = [1,2,3,4,5,6,7,8,9,10]
print(fast_binary_search(numbers, 5))
print(fast_binary_search(numbers, 11))
