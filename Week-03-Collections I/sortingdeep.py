# Week 03 - Day 01 (Monday)
# Topic: 1.6 - Sorting Deep Dive

# 1. Sorting using sort()
nums = [40, 10, 30, 20]
nums.sort()
print("Ascending order:", nums)

# 2. Descending order
nums.sort(reverse=True)
print("Descending order:", nums)

# 3. Sorting without changing the original list
nums = [30, 10, 40, 20]
result = sorted(nums)
print("Original list:", nums)
print("Sorted list:", result)

# 4. Sorting strings alphabetically
names = ["Ravi", "Asha", "Kiran", "Balu"]
names.sort()
print("Sorted names:", names)

# 5. Sorting strings by length
words = ["Python", "AI", "Java", "List"]
words.sort(key=len)
print("Sorted by length:", words)

# 6. Sorting negative and positive numbers
nums = [-10, 30, 0, -5, 20]
nums.sort()
print("Sorted numbers:", nums)

# 7. Bubble sort
nums = [40, 10, 30, 20]

for i in range(len(nums) - 1):
    for j in range(len(nums) - 1 - i):
        if nums[j] > nums[j + 1]:
            nums[j], nums[j + 1] = nums[j + 1], nums[j]

print("Bubble sort:", nums)

# 8. Selection sort
nums = [40, 10, 30, 20]

for i in range(len(nums)):
    smallest = i

    for j in range(i + 1, len(nums)):
        if nums[j] < nums[smallest]:
            smallest = j

    nums[i], nums[smallest] = nums[smallest], nums[i]

print("Selection sort:", nums)

# 9. Insertion sort
nums = [40, 10, 30, 20]

for i in range(1, len(nums)):
    key = nums[i]
    j = i - 1

    while j >= 0 and nums[j] > key:
        nums[j + 1] = nums[j]
        j -= 1

    nums[j + 1] = key

print("Insertion sort:", nums)