# Quicksort
# Time complexity: O(n log n)
# Space complexity: O(log n)
from turtledemo.sorting_animate import partition


# Pythonic Implementation
# Time complexity: O(n log n) (Average), O(n^2) (Worst)
# Space complexity: O(n)
def quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quicksort(left) + middle + quicksort(right)

nums = [5, 3, 2, 1, 4]
print(quicksort(nums))

# In-place Implementation uses less memory - o(log n)


