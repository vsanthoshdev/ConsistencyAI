# 59. Create variables for your name, age, height,
# and student status

MAX_LOGIN_ATTEMPTS = 3

name = "Santhosh"
age = 19
height = 5.8
student_status = True
print(name)
print(age)
print(height)
print(student_status)


#Problem #60.
#Why is = called an assignment operator and not an equality operator in Python?
In Python, the `=` symbol is called an assignment operator because it is used to assign a value to a variable. 
When you write `x = 5`, you are assigning the value `5` to the variable `x`.



#problem #61.
#Predict output: x=5; y=x; x=10; print(x,y)
The output will be: 10 5

#problem #62.
#Show a variable changing type from int to str to list
x=58
print(type(x))  # Output: <class 'int'>
x="Hi Santhosh"
print(type(x))  # Output: <class 'str'>
x=[1, 2, 3]
print(type(x))  # Output: <class 'list'>

#problem #63.
# List the five hard rules for naming a variable
#A name may contain letters (a–z, A–Z), digits (0–9), and the underscore _.
#A name must start with a letter or an underscore — never a digit.
#Names are case-sensitive: age, Age, and AGE are different.
#Names cannot contain spaces or symbols like -, +, @, !.
#Names cannot be a Python keyword (reserved words like if, for, class, True).

Apple=True 
x=5
_consistency_ai=True 
apple2=False
y=5


#problem #64.
# Classify 8 names as valid or invalid and explain each
1. student_name : Valid - It follows the rules of variable naming (letters and underscore, starts with a letter).
2. 2marks : Invalid - It starts with a digit.
3. _total : Valid - It starts with an underscore.
4. first-name : Invalid - It contains a hyphen.
5. age2 : Valid - It follows the rules of variable naming (letters and digits, starts with a letter).
6. class : Invalid - It is a Python keyword.
7. StudentName : Valid - It follows the rules of variable naming (letters, starts with a letter).
8. my age : Invalid - It contains a space.



#problem #65.
# Why does 2score = 1 fail but score2 = 1 work?
Because variable names cannot start with a digit. In `2score = 1`, the variable name starts with the digit '2', which is invalid. 
In contrast, `score2 = 1` starts with a letter and is followed by a digit, which is valid.



#problem #66.
# Why does class = 5 fail?
Because `class` is a reserved keyword in Python, used to define classes. You cannot use reserved keywords as variable names,
so `class = 5` will result in a syntax error.



#problem #67.
#Rewrite badly-named variables into descriptive snake_case
student_name="santhosh"
student_age=19
student_height=5.8
is_student_married=False



#problem #68.
#Name a constant for the maximum login attempts
MAX_LOGIN_ATTEMPTS=3



#problem #69.
# List four Python keywords you cannot use as names
if, for, class, True


#problem #70.
#Show that age, Age, and AGE are three different variables
age = 25
Age = 30
AGE = 35
print(age)  # Output: 25
print(Age)  # Output: 30
print(AGE)  # Output: 35



#probnlem #71.
#Give the four naming conventions and what each is for
# 1. snake_case - Variables and functions
student_name = "Santhosh"

# 2. UPPER_CASE - Constants
MAX_SIZE = 100

# 3. PascalCase - Class names
class BankAccount:
    pass

# 4. _leading_underscore - Internal-use variables
_internal = "Private by convention"



#problem #72.
#Create a valid variable name using an underscore prefix
_internal_variable = "This is a valid variable name with an underscore prefix"


#problem #73.
#Assign 1, 2, 3 to x, y, z in one line
x, y, z = 1, 2, 3
print(x, y, z)  # Output: 1 2 3


#problem #74.
#Assign the value 0 to three variables in one line
a=b=c=0
print(a,b,c)  # Output: 0 0 0


#problem #75.
#Swap two variables without a temp variable
x=11
y=22
x,y=y,x
print(x,y)  # Output: 22 11 


#problem #76.
#Unpack a 2-element list into two variables
a,b=[1,2]
print(a,b)  # Output: 1 2


#problem #77.
#Unpack a 3-item list of fruits into three names
fruit1, fruit2, fruit3 = ["apple", "banana", "cherry"]
print(fruit1, fruit2, fruit3)  # Output: apple banana cherry


#problem #78.
# Predict the error: a, b = 1, 2, 3
# This will raise a ValueError because there are 3 values on the right side but only 2 variables on the left side.



#problem #79.
#Assign name and age together from two values
Name,Age="Santhosh",19
print(Name,Age)  # Output: Santhosh 19


#problem #80.
#Print a single variable
Name="Santhosh"
print(Name)  #Output: Santhosh



#problem #81.
# Print three variables comma-separated
name,age,height="Santhosh",19,5.8
print(name,age,height)  # Output: Santhosh 19 5.8


#problem #82.
#Print a sentence mixing text and two variables via f-string
print(f"{'Asha'} is {25} years old")  # Output: Asha is 25 years old


#problem #83.
#Join first and last name variables with +
print("santhosh"+" "+"kumar")  # Output: santhosh kumar


#problem #84.
#Print 'Age: 25' by concatenating with str()
age = 25
print("Age: " + str(age))  # Output: Age: 25


#problem #85.
#Explain why 'Score: ' + 90 fails
 This fails because you cannot concatenate a string and an integer directly. You need to convert the integer to a string first using str().



#problem #86.
#Build a full profile line from four variables using an f-string
name = "Santhosh"
age = 19
college = "PSCMR"
branch = "CSE (AI & ML)"
print(f"My name is {name}, I am {age} years old, studying {branch} at {college}.")


#problem #87.
# Compute area = length * width and print it in a sentence
length = 5
width = 10
area = length * width
print(f"The area of the rectangle is {area}.")  # Output: The area of the rectangle is 50.




#problem #88.
# Swap three variables in a cycle (a->b->c->a)
a = 1
b = 2
c = 3
a, b, c = c, a, b
print(a, b, c)  # Output: 3 1 2


#problem #89.
#Assign multiple values then swap two of them
x, y, z = 1, 2, 3
x, y = y, x
print(x, y, z)  # Output: 2 1 3



#problem #90.
#Predict output of a chained assignment then reassignment
a = b = c = 5
a = 10
print(a, b, c)  # Output: 10 5 5
explanation: In the chained assignment, all three variables a, b, and c are initially assigned the value 5.
When a is reassigned to 10, it does not affect b and c, which remain 5.