
# Problem #91
# Define global scope vs local scope in your own words.

# Global variable: Created outside a function and can be accessed
# inside functions.
# Local variable: Created inside a function and can be used
# only inside that function.

# Example:
college = "Engineering College"  # Global variable

def display_college():
    student = "Santhosh"  # Local variable
    print("College:", college)
    print("Student:", student)

display_college()


# Problem #92
# Show a function reading a global variable.

college_name = "PSCMR"

def show_college():
    print(college_name)  # Reading global variable

show_college()


# Problem #93
# Explain why increment without global fails.

# When we assign a value to a variable inside a function,
# Python treats it as a local variable by default.
# So Python cannot read the global variable before assigning
# a local value to it.

# Example (do not run):
# count = 10
# def increment():
#     count = count + 1
#     print(count)
#
# increment()  # UnboundLocalError


# Problem #94
# Fix a counter function using the global keyword.

count = 0

def increment():
    global count
    count = count + 1
    print("Count:", count)

increment()
increment()


# Problem #95
# Explain 'local variable referenced before assignment'.

# This error occurs when Python treats a variable as local
# but we try to use it before assigning a value to it.
#
# Example:
# x = 10
# def show():
#     print(x)
#     x = 20
#
# show()  # UnboundLocalError


# Problem #96
# State the LEGB lookup order.

# LEGB stands for:
# L - Local: Inside the current function.
# E - Enclosing: Inside the outer function.
# G - Global: At the module level.
# B - Built-in: Python's built-in names.


# Problem #97
# Show a local variable is invisible outside its function.

def show_name():
    name = "Santhosh"  # Local variable
    print(name)

show_name()

# print(name)  # NameError because name is local to show_name()


# Problem #98
# Explain why parameters/returns beat globals.

# Parameters pass data into a function.
# Return values send results back.
# They make functions easier to understand, test and reuse.
# They also avoid unexpected changes to global variables.

def add(a, b):
    return a + b

result = add(10, 20)
print("Sum:", result)


# Problem #99
# Create an int, float, and complex number; print each type.

a = 10
b = 10.5
c = 2 + 3j

print(a, type(a))
print(b, type(b))
print(c, type(c))


# Problem #100
# Show Python ints have no overflow (2**100).

number = 2 ** 100
print(number)

# Python integers can store very large numbers.
# They are not limited to a fixed 32-bit or 64-bit size.


# Problem #101
# Use underscores as digit separators in a large int.

large_number = 1_000_000_000
print(large_number)

# Underscores improve readability.
# Python ignores underscores when reading numeric values.


# Problem #102
# Predict 7/2, 7//2, 7%2, 7**2.

print(7 / 2)   # 3.5 - Normal division
print(7 // 2)  # 3 - Floor division
print(7 % 2)   # 1 - Remainder
print(7 ** 2)  # 49 - Power


# Problem #103
# Explain why 0.1 + 0.2 != 0.3.

print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)

# Some decimal numbers cannot be represented exactly
# in binary floating-point format.
# This causes small precision differences.


# Problem #104
# Check if a number is even using %.

number = 12

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# If the remainder is 0, the number is even.


# Problem #105
# Get real and imaginary parts of 2+3j.

number = 2 + 3j

print("Real part:", number.real)
print("Imaginary part:", number.imag)

# In a complex number, j represents the imaginary part.


# Problem #106
# Write a string with an apostrophe two different ways.

text1 = "It's a beautiful day"
text2 = 'It\'s a beautiful day'

print(text1)
print(text2)

# We can use double quotes around a string containing
# an apostrophe, or escape the apostrophe using \.


# Problem #107
# Write a 3-line string using triple quotes.

message = """Python is easy.
I am learning Python.
Practice makes me better."""

print(message)

# Triple quotes allow multi-line strings.


# Problem #108
# Index first and last character of a string.

language = "Python"

print("First character:", language[0])
print("Last character:", language[-1])

# Index 0 gives the first character.
# Index -1 gives the last character.


# Problem #109
# Slice first three characters of 'Python'.

language = "Python"

print(language[:3])

# Slicing extracts a part of a string.
# The ending index is not included.


# Problem #110
# Get length of a string.

language = "Python"

print(len(language))

# len() returns the number of characters in a string.


# Problem #111
# Concatenate and repeat strings.

first = "Hello"
second = "Python"

print(first + " " + second)  # Concatenation
print(first * 3)             # Repetition

# + joins strings.
# * repeats a string.


# Problem #112
# Uppercase, lowercase, and strip a string.

message = "  Hello Python  "

print(message.upper())
print(message.lower())
print(message.strip())

# upper() converts to uppercase.
# lower() converts to lowercase.
# strip() removes spaces from both ends.


# Problem #113
# Split 'a,b,c' on commas.

text = "a,b,c"

result = text.split(",")

print(result)

# split() divides a string into a list using the separator.


# Problem #114
# Explain why strings are immutable.

# Strings are immutable because their characters
# cannot be changed after the string is created.
#
# Example:
# name = "Python"
# name[0] = "J"  # TypeError
#
# We must create a new string instead of changing
# an existing string.


# Problem #115
# Produce booleans from four comparisons.

print(10 > 5)   # True
print(10 < 5)   # False
print(10 == 10) # True
print(10 != 5)  # True

# Comparisons return either True or False.


# Problem #116
# List all falsy values in Python.

# Common falsy values:
# False
# None
# 0
# 0.0
# 0j
# ""
# []
# ()
# {}
# set()

# These values are treated as False in conditions.


# Problem #117
# Predict bool(0), bool('hi'), bool([]), bool(None).

print(bool(0))      # False
print(bool("hi"))   # True
print(bool([]))     # False
print(bool(None))   # False

# Empty values and zero are generally falsy.
# Non-empty strings are truthy.


# Problem #118
# Count Trues in a list using sum().

values = [True, False, True, True, False]

count_true = sum(values)

print("Number of True values:", count_true)

# In Python, True is treated as 1 and False as 0.
# Therefore, sum() counts the True values.


# Problem #119
# Create a None variable and test it with is None.

result = None

print(result is None)

# None represents the absence of a value.
# is None checks whether a variable is None.


# Problem #120
# Show a function with no return gives None.

def greet():
    print("Hello!")

result = greet()

print("Return value:", result)

# A function without a return statement
# automatically returns None.


# Problem #121
# Explain why 'is None' is preferred over '== None'.

# is checks object identity.
# == checks value equality.
# Use 'is None' to check whether a value is None.
#
# Example:
result = None

if result is None:
    print("No value available")


# Problem #122
# Compute average of three test scores and print with 2 decimals.

mark1 = 85
mark2 = 90
mark3 = 80

average = (mark1 + mark2 + mark3) / 3

print(f"Average marks: {average:.2f}")

# The average is the sum of all marks divided by 3.
# :.2f displays the result with exactly two decimal places.
