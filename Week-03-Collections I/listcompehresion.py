
# ============================================================
# CONSISTENCY.AI - WEEK 03
# COLLECTIONS I - PYTHON LISTS
# TOPICS: 1.7 TO 1.10
# ============================================================


# ============================================================
# 1.7 - LIST COMPREHENSIONS
# ============================================================

# A comprehension is a short way to create a new list.
# Syntax: [expression for item in iterable if condition]


# Example 1: Squares
squares = [x * x for x in range(6)]
print("Squares:", squares)

# Example 2: Even numbers
evens = [x for x in range(10) if x % 2 == 0]
print("Even numbers:", evens)

# Example 3: Odd numbers
odds = [x for x in range(10) if x % 2 != 0]
print("Odd numbers:", odds)

# Example 4: Even and odd labels
labels = ["even" if x % 2 == 0 else "odd" for x in range(4)]
print("Labels:", labels)

# Example 5: Flatten a nested list
nested = [[1, 2], [3, 4]]
flatten = [v for row in nested for v in row]
print("Flatten:", flatten)

# Example 6: Generate pairs
pairs = [(i, j) for i in range(2) for j in range(2)]
print("Pairs:", pairs)

# Example 7: Create a 2D matrix
matrix = [[r * c for c in range(3)] for r in range(3)]
print("Matrix:", matrix)

# Example 8: Convert names to uppercase
names = ["santhosh", "ravi", "asha"]
upper_names = [name.upper() for name in names]
print("Uppercase:", upper_names)

# IMPORTANT:
# Filter condition goes at the END.
# [x for x in nums if condition]
#
# Conditional expression goes at the FRONT.
# [a if condition else b for x in nums]


# ============================================================
# 1.8 - COPY SEMANTICS AND ALIASING
# ============================================================

# Example 1: Assignment creates an alias
a = [1, 2, 3]
b = a

b.append(4)

print("Original list:", a)
print("Alias list:", b)

# Both variables refer to the same list.


# Example 2: Copy using slicing
a = [1, 2, 3]
c = a[:]

c.append(9)

print("Original:", a)
print("Copied:", c)


# Example 3: Copy using copy()
a = [10, 20, 30]
b = a.copy()

b.append(40)

print("Original:", a)
print("Copied:", b)


# Example 4: Shallow copy with nested lists
grid = [[1, 2], [3, 4]]
shallow = grid.copy()

shallow[0][0] = 99

print("Original after shallow copy:", grid)
print("Shallow copy:", shallow)


# Example 5: Deep copy
import copy

grid = [[1, 2], [3, 4]]
deep = copy.deepcopy(grid)

deep[0][0] = 99

print("Original after deep copy:", grid)
print("Deep copy:", deep)


# Example 6: Mutable default argument - WRONG method

def wrong_add(item, bucket=[]):
    bucket.append(item)
    return bucket

print("Wrong method 1:", wrong_add(1))
print("Wrong method 2:", wrong_add(2))


# Example 7: Mutable default argument - CORRECT method

def correct_add(item, bucket=None):
    if bucket is None:
        bucket = []

    bucket.append(item)
    return bucket

print("Correct method 1:", correct_add(1))
print("Correct method 2:", correct_add(2))


# ============================================================
# 1.9 - LIST PITFALL CHECKLIST
# ============================================================

# Pitfall 1: sort() returns None

nums = [30, 10, 20]
result = nums.sort()

print("sort() result:", result)
print("Sorted original list:", nums)

# Correct alternative: sorted()
nums = [30, 10, 20]
result = sorted(nums)

print("Original:", nums)
print("Sorted copy:", result)


# Pitfall 2: Shared rows in a 2D list

wrong = [[0] * 3] * 3
wrong[0][0] = 9

print("Shared rows:", wrong)

# Correct method
correct = [[0] * 3 for i in range(3)]
correct[0][0] = 9

print("Separate rows:", correct)


# Pitfall 3: Deleting while iterating

# Better approach: Create a filtered list
nums = [10, 20, 30, 40, 50]
result = [x for x in nums if x != 30]

print("Filtered list:", result)


# Pitfall 4: Membership checking
nums = [10, 20, 30, 40]

print("30 present:", 30 in nums)

# For repeated membership checks, a set can be faster.
numbers_set = set(nums)
print("30 present in set:", 30 in numbers_set)


# Pitfall 5: append() versus extend()

a = [1, 2]
a.append([3, 4])
print("Using append:", a)

b = [1, 2]
b.extend([3, 4])
print("Using extend:", b)


# ============================================================
# 1.10 - LIST PROBLEMS: COMPANY STYLE
# ============================================================


# Q1. MOVE ALL ZEROS TO THE END
# Difficulty: Medium
# Pattern: Two pointers
# Requirement: In-place modification, O(1) extra space.

def move_zeros(nums):
    pos = 0

    for x in nums:
        if x != 0:
            nums[pos] = x
            pos += 1

    for i in range(pos, len(nums)):
        nums[i] = 0

    return nums


print("Q1:", move_zeros([0, 1, 0, 3, 12]))


# Q2. SECOND LARGEST DISTINCT ELEMENT
# Difficulty: Medium
# Pattern: Single pass
# Requirement: Return None if no second distinct largest exists.

def second_largest(nums):
    first = second = None

    for x in nums:
        if first is None or x > first:
            if first != x:
                second = first
            first = x

        elif x != first and (second is None or x > second):
            second = x

    return second


print("Q2:", second_largest([10, 5, 10, 8, 3]))
print("Q2:", second_largest([10, 10, 10]))


# Q3. ROTATE A LIST TO THE RIGHT BY K POSITIONS
# Difficulty: Medium
# Pattern: Slicing
# Requirement: Modify the original list.

def rotate(nums, k):
    n = len(nums)

    if n == 0:
        return nums

    k = k % n
    nums[:] = nums[-k:] + nums[:-k]

    return nums


print("Q3:", rotate([1, 2, 3, 4, 5], 2))


# Q3 - Alternative: Three-reversal method
# Requirement: O(1) extra space.

def rotate_inplace(nums, k):
    n = len(nums)

    if n == 0:
        return nums

    k = k % n

    def rev(left, right):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1

    rev(0, n - 1)
    rev(0, k - 1)
    rev(k, n - 1)

    return nums


print("Q3 Alternative:", rotate_inplace([1, 2, 3, 4, 5], 2))


# Q4. MERGE TWO SORTED LISTS
# Difficulty: Medium
# Pattern: Two pointers
# Requirement: Do not use sort() or sorted().

def merge_sorted(a, b):
    i = 0
    j = 0
    out = []

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1

    out.extend(a[i:])
    out.extend(b[j:])

    return out


print("Q4:", merge_sorted([1, 3, 5, 7], [2, 4, 6]))


# Q5. MAXIMUM SUM OF CONTIGUOUS SUBARRAY
# Difficulty: Hard
# Pattern: Kadane's Algorithm
# Requirement: The subarray must contain at least one element.

def max_subarray(nums):
    if not nums:
        raise ValueError("List cannot be empty")

    best = cur = nums[0]

    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)

    return best


print("Q5:", max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))


# Q6. PRODUCT OF ARRAY EXCEPT SELF
# Difficulty: Hard
# Pattern: Prefix and suffix products
# Requirement: Do not use division.

def product_except_self(nums):
    n = len(nums)
    out = [1] * n

    left = 1

    for i in range(n):
        out[i] = left
        left *= nums[i]

    right = 1

    for i in range(n - 1, -1, -1):
        out[i] *= right
        right *= nums[i]

    return out


print("Q6:", product_except_self([1, 2, 3, 4]))


# ============================================================
# END OF TOPICS 1.7 TO 1.10
# ============================================================
