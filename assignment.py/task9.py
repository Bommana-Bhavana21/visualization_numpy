"-- Convert a floating number 12.56 into an integer using int() and print the result."
# num=12.56
# res=int(num)
# print(res)     # 12

"--Convert the string '45' into a float and print the result using float()."
# str="45"
# print(float(str))   #45.0

"--Write a program to calculate the absolute value of -89."
# print(abs(-89))   #89

"--Round the number 3.7654 to 2 decimal places using round() and print the result."
# print(round(3.7654,2))   #3.77

"--Create a complex number using complex(4, 5) and print its real and imaginary parts."
# print(complex(4,5))   # (4+5j)
# z=complex(4,5)
# print(z.real)     # 4.0
# print(z.imag)     # 5.0

"--Use pow() to calculate 7^3 and print the result."
# print(pow(7,3))  # 343

"--Write a program to get the quotient and remainder when 29 is divided by 4 using divmod()."
# print(divmod(29,4))     # (7,1)

"-- Find and print the smallest number among 21, 45, 9, 0, -5 using min()."
# print(min(21,45,9,0,-5))    # -5

"--Find and print the largest number among the list [10, 22, 5, 13] using max()."
# lis=[10,22,5,13]
# print(max(lis))      # 22

"--. Convert the number 19 into binary, octal, and hexadecimal formats using bin(), oct(), and hex()."
# print(bin(19))   # 0b10011
# print(oct(19))    # 0o23
# print(hex(19))    # 0x13

"--Write a program that accepts a number from the user and prints True if it's a valid int, otherwise False using isinstance()."
# num=eval(input("Enter: "))
# print("True") if isinstance(num,int)  else print("False")
# Enter: 56
# True

# Enter: 67.0   / Enter: "bahvaa"  --> need to give in "".   --> for eval(input())
# False         / False

# Enter: [7.8,9]   /   Enter: (6,89,0,56)  --> need to give in [], ().
# False            /   False

# n=eval(input())         # ty --> NameError: name 'tyui' is not defined
# print(n)             # "tyui"
                     # tyui

"""
The isinstance() function in Python is a built-in function used for type checking. 
It determines whether an object is an instance of a specified class or any of its subclasses. 

-->isinstance(object, classinfo)
object: The object whose type is to be checked.
classinfo: The class or a tuple of classes to check against.

-->The isinstance() function returns:
True if the object is an instance of classinfo (or any of its subclasses if classinfo is a class, or one of the types in the tuple if classinfo is a tuple of types).
False otherwise.

# Checking against a single class
x = 10
print(isinstance(x, int))  # Output: True

y = "hello"
print(isinstance(y, str))  # Output: True

z = 3.14
print(isinstance(z, float)) # Output: True

# Checking against a tuple of classes
my_list = [1, 2, 3]
print(isinstance(my_list, (list, tuple))) # Output: True

my_tuple = (4, 5)
print(isinstance(my_tuple, (list, tuple))) # Output: True

# With custom classes and inheritance
class Animal:
    pass

class Dog(Animal):
    pass

my_dog = Dog()
print(isinstance(my_dog, Dog))    # Output: True
print(isinstance(my_dog, Animal)) # Output: True (due to inheritance)
"""
#--------------------------------------------------------
"--Use format() to print the float number 3.1415926535 rounded to 3 decimal places."
# print(format(3.1415926535,'.3f'))    #3.142

"--Print the Boolean value of these: 0, 5, 0.0, -4 using bool()."
# print(bool(0,5,0.0,-4))   # TypeError: bool expected at most 1 argument, got 4

# print(bool(0))           #  False
# print(bool(5))           #  True
# print(bool(0.0))         #  False
# print(bool(-4))            #  True
# print(bool(0.00001))       # True
# print(bool(100))           # True
# print(bool(0.1))           # True
# print(bool(-0))            # False

"--Check whether a given number is of type float or int using type() and print the result."
# num=input("Enter: ")
# print(type(num))

"--Create a list of 5 numbers and print the minimum and maximum values using min() and max()."
# lis=[6,8,5,9,23]
# print(min(lis))    # 5
# print(max(lis))    # 23

"--Write a program to check whether the remainder of a division is zero using divmod() and print a custom message."
# x=int(input("Enter: "))
# y=int(input("Enter: "))
# print(divmod(x,y))     # (9,0)

"--Input two integers and print their power and modulo power using pow(x, y, z)."
"--> pow(base,exponent,modulus) ==> x^y = some value divided by z == 'remainder' is the answer"
# z=int(input("Enter: "))
# print(pow(x,y))       # 5**6 = 15625
# print(pow(x,y,z))     # 5**6 = 15625%3 = 1

"--Use ascii() to show the ASCII-safe version of a float or int."


# Using ascii() with an integer
# integer_value = 12345
# ascii_integer = ascii(integer_value)
# print(f"Original integer: {integer_value}")
# print(f"ASCII representation: {ascii_integer}")

# Using ascii() with a float
# float_value = 3.14159
# ascii_float = ascii(float_value)
# print(f"\nOriginal float: {float_value}")
# print(f"ASCII representation: {ascii_float}")

# Using ascii() with a negative integer
# negative_integer = -789
# ascii_negative_integer = ascii(negative_integer)
# print(f"\nOriginal negative integer: {negative_integer}")
# print(f"ASCII representation: {ascii_negative_integer}")

# Using ascii() with a large float in scientific notation
# large_float = 1.23e-5
# ascii_large_float = ascii(large_float)
# print(f"\nOriginal large float: {large_float}")
# print(f"ASCII representation: {ascii_large_float}")

"--Get the id() of three different numbers and observe whether they are the same or different."
# print(id(3))
# print(id(5.6))
# print(id("bha"))

"--Write a function that accepts a number and returns its absolute value and binary representation."
# def abs_bin(num):
    # return abs(num), bin(num)
# print(abs_bin(6))     # (6, '0b110')
    
"--Take a float input from the user and convert it to integer and string. Display their types."
# flt=float(input("Enter: "))
# print(str(flt))
# print(type(str(flt)))
# print(int(flt))
# print(type(int(flt)))

"""-- Accept a number and use format() to show it in:
    - Fixed point (2 decimals)
    - Scientific notation
    - Binary and hexadecimal
"""
# num=eval(input("Enter: "))
# print(format(num,'.2f'))
# print(format(num,'.2e'))
# print(hex(num))           # --> gives o/p only for integers

"--Create a program that accepts a string and checks whether it can be converted to int or float. If yes, convert it."
# str=input("Enter: ")
# print(int(str))       # --> gives o/p if integer is given as input, can't give if float or str 
# print(float(str))      #  --> can't takes string

"""--Write a function that takes a list of numbers, and returns a tuple of: 
- Smallest number (min)"
- Largest number (max)
- Rounded average to 2 decimal places
"""
lis=[3,78,9,3,6,43]
# tup=tuple(lis)
print(min(lis),max(lis))     # 3  78
print(min(tup))
# print(max(tup))     # 78
# print(round(tup))   # 