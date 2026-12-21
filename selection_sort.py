# Selection Sort
# Time complexity: O(n^2)
# Space complexity: O(1)

def selection_sort(arr: list) -> list:
    n = len(arr)

    for i in range(n):
        min_idx = i

        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# Usage
nums = [5, 3, 2, 1, 4]
print(selection_sort(nums))


# Production code
# Time complexity: O(n log n) worst / O(n) best
# Space complexity: O(1)

# Sort in-place

nums = [5, 3, 2, 1, 4]
nums.sort()
print(nums)

# Create a new sorted-list
nums = [5, 3, 2, 1, 4]
sorted_nums = selection_sort(nums)
print(sorted_nums)

