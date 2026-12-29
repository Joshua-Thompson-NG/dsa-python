A = [1, 2, 3, 4]

# Append - o(n) on average
A.append(5)
print(A)

# Pop - Deletes the last element o(1)
A.pop()
print(A)

# Insert (not at end of array) - o(n)
A.insert(0, 0)
print(A)

# Accessing elements - o(1)
print(A[0])

# Checking if element exists - o(n)
print(5 in A)

# Slicing - o(k)
print(A[1:3])

# Still o(n)
reverse_A = A[::-1]
print(reverse_A)

