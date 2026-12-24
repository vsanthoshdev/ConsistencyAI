

# A list is an ordered and mutable collection.
# It allows duplicate values and different data types.

# Example 1: Creating a list
numbers = [10, 20, 30, 40, 50]
print("Numbers:", numbers)

# Example 2: Duplicate values
duplicates = [10, 20, 10, 30]
print("Duplicates:", duplicates)

# Example 3: Different data types
details = ["Santhosh", 19, 5.8, True]
print("Details:", details)

# Example 4: Accessing elements using positive indexing
print("First element:", numbers[0])
print("Third element:", numbers[2])

# Example 5: Negative indexing
print("Last element:", numbers[-1])
print("Second last element:", numbers[-2])

# Example 6: Modifying a list
numbers[0] = 100
print("Modified list:", numbers)

# Example 7: Finding list length
print("Length:", len(numbers))



# Method 1: Using square brackets
a = [10, 20, 30]
print("Method 1:", a)

# Method 2: Empty list
b = []
print("Empty list:", b)

# Method 3: Using list() constructor
c = list((10, 20, 30))
print("Using list():", c)

# Method 4: Using range()
d = list(range(1, 6))
print("Using range():", d)

# Method 5: Repetition
e = [0] * 5
print("Repetition:", e)

# Method 6: List comprehension
f = [x for x in range(1, 6)]
print("List comprehension:", f)

# Example 7: 2D List
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print("2D List:", matrix)
print("First row:", matrix[0])
print("Element:", matrix[1][2])

# Example 8: Shared reference problem
wrong = [[0] * 3] * 3
wrong[0][0] = 9
print("Shared reference:", wrong)

# Correct method: List comprehension
correct = [[0] * 3 for i in range(3)]
correct[0][0] = 9
print("Separate rows:", correct)




# CREATE

items = [10, 20, 30]
print("Original:", items)

# append() adds one element at the end
items.append(40)
print("After append:", items)

# insert() adds an element at a particular index
items.insert(1, 15)
print("After insert:", items)

# extend() adds multiple elements
items.extend([50, 60])
print("After extend:", items)


# READ

print("First element:", items[0])
print("Last element:", items[-1])

# Membership checking
print("Is 30 present?", 30 in items)

# index() returns the position
print("Index of 40:", items.index(40))

# count() counts occurrences
values = [10, 20, 10, 30, 10]
print("Count of 10:", values.count(10))


# UPDATE

items[0] = 100
print("After updating:", items)

# Updating multiple elements using slice assignment
items[1:3] = [200, 300]
print("After slice update:", items)


# DELETE

# remove() deletes a particular value
items.remove(40)
print("After remove:", items)

# pop() removes and returns an element
removed = items.pop()
print("Removed element:", removed)
print("After pop:", items)

# del deletes an element using its index
del items[0]
print("After del:", items)

# clear() removes all elements
items.clear()
print("After clear:", items)


a = [0, 10, 20, 30, 40, 50]

# Example 1: Basic slicing
print("Basic slicing:", a[1:4])

# Example 2: Starting from index 2
print("From index 2:", a[2:])

# Example 3: Up to index 3
print("Up to index 3:", a[:3])

# Example 4: Copying the list
print("Full list:", a[:])

# Example 5: Step value
print("Step 2:", a[::2])

# Example 6: Negative indexing
print("Negative slicing:", a[-4:-1])

# Example 7: Reverse the list
print("Reverse:", a[::-1])

# Example 8: Reverse from index 4 to index 2
print("Reverse slicing:", a[4:1:-1])

# Example 9: Copy using slicing
copy_list = a[:]
print("Copied list:", copy_list)




values = [40, 10, 30, 20]

# append() - Adds an element at the end
values.append(50)
print("append():", values)

# insert() - Adds an element at a specified position
values.insert(1, 15)
print("insert():", values)

# extend() - Adds multiple elements
values.extend([60, 70])
print("extend():", values)

# remove() - Removes the specified value
values.remove(30)
print("remove():", values)

# pop() - Removes an element by index
values.pop(0)
print("pop():", values)

# sort() - Sorts the list in ascending order
values.sort()
print("sort():", values)

# reverse() - Reverses the list
values.reverse()
print("reverse():", values)

# copy() - Creates a shallow copy
new_list = values.copy()
print("copy():", new_list)

# count() - Counts occurrences
print("count():", values.count(20))

# index() - Finds the index of an element
print("index():", values.index(20))

# clear() - Removes all elements
new_list.clear()
print("clear():", new_list)




# Access by index       : O(1)
# Update by index       : O(1)
# append()              : O(1) amortized
# pop() at end          : O(1)
# insert()              : O(n)
# remove()              : O(n)
# pop(0)                : O(n)
# Searching using 'in'  : O(n)
# index()               : O(n)
# count()               : O(n)
# extend()              : O(k)
# Slicing               : O(k)
# copy()                : O(n)
# reverse()             : O(n)
# sort()                : O(n log n)
# len()                 : O(1)




# Problem 1: Find the sum of all elements

nums = [10, 20, 30, 40, 50]
total = sum(nums)
print("Sum:", total)


# Problem 2: Find the largest element

nums = [15, 45, 25, 60, 10]
largest = max(nums)
print("Largest element:", largest)


# Problem 3: Find the smallest element

nums = [15, 45, 25, 60, 10]
smallest = min(nums)
print("Smallest element:", smallest)


# Problem 4: Remove duplicate elements

nums = [10, 20, 10, 30, 20, 40]
unique = []

for value in nums:
    if value not in unique:
        unique.append(value)

print("Unique elements:", unique)


# Problem 5: Find even and odd numbers

nums = [10, 15, 20, 25, 30, 35]

even = []
odd = []

for value in nums:
    if value % 2 == 0:
        even.append(value)
    else:
        odd.append(value)

print("Even numbers:", even)
print("Odd numbers:", odd)




