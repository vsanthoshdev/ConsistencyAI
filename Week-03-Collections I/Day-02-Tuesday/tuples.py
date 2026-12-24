
# ==========================================
# WEEK 3 - DAY 2 (TUESDAY)
# COLLECTIONS I - TUPLES
# ==========================================


# ------------------------------------------
# 2.1 WHAT IS A TUPLE AND WHY IT EXISTS?
# ------------------------------------------

# A tuple is an immutable ordered collection.
# Immutable means we cannot change its elements
# after creating it.

student = ("Santhosh", 19, "CSE")

print("Student Details:", student)
print("Name:", student[0])
print("Age:", student[1])
print("Branch:", student[2])

# Tuple is ordered
numbers = (10, 20, 30, 40)

print("First Element:", numbers[0])
print("Last Element:", numbers[-1])

# Tuple is immutable
# The following statement gives TypeError:
# numbers[0] = 100

# Tuple can contain different data types
details = ("Python", 100, 95.5, True)

print("Different Data Types:", details)

# Tuple can contain duplicate values
values = (10, 20, 10, 30, 20)

print("Duplicate Values:", values)


# ------------------------------------------
# WHY IMMUTABILITY MATTERS
# ------------------------------------------

# 1. Safety: Values cannot be changed accidentally.
# 2. Hashable: A tuple with hashable elements can
#    be used as a dictionary key or set member.
# 3. Fixed data: Useful for coordinates and records.

coordinates = (10, 20)

print("Coordinates:", coordinates)

# 4. Tuples are generally lighter than lists
#    for fixed collections.


# ------------------------------------------
# 2.2 CREATING TUPLES (MIND THE COMMA)
# ------------------------------------------

# Normal tuple
t = (1, 2, 3)
print("Normal Tuple:", t)
print("Type:", type(t))

# Parentheses are optional
t2 = 1, 2, 3
print("Without Parentheses:", t2)
print("Type:", type(t2))

# Empty tuple
empty = ()
print("Empty Tuple:", empty)
print("Type:", type(empty))

# Single-element tuple
single = (5,)
print("Single Element Tuple:", single)
print("Type:", type(single))

# Not a tuple - just an integer
not_a_tuple = (5)
print("Without Comma:", not_a_tuple)
print("Type:", type(not_a_tuple))

# Creating tuple using tuple()
from_iter = tuple([1, 2, 3])
print("From List:", from_iter)

# Creating tuple from a string
from_str = tuple("abc")
print("From String:", from_str)

# Understanding the single-element trap
print("Type of (5):", type((5)))
print("Type of (5,):", type((5,)))

# Remember:
# A comma makes a single-element tuple,
# not the parentheses.


# ------------------------------------------
# END OF 2.1 AND 2.2
# ------------------------------------------
