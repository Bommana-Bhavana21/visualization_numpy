"--Built in Functions"
        # These are the functions which are already available in python, these are the functions help us to perform a specific action without code for it.
# There are different types of functions:

"--> Number Functions: "
            # These are used to perform basic no. of operations

"--Factorial of number"
import math
# print(math.factorial(5))  #120

"--Sqaure root of a number"
# print(math.isqrt(81))   # 9

"--Round of anumber: "
        #--> round(): It rounds a number to its nearest whole number
# print(round(3.16))   # 3  --> no need to import math
# print(round(3.5))    # 4
# print(round(3.8))    # 4
# print(round(34.567,2))  # 34.57

"--Power: "
        #--> pow(x,y) ==> x**y
# print(pow(4,2))   #16
# print(math.pow(4,2))   #16.0  ==>float value
# print(type(math.pow(4,2)))   # <class 'float'>

"--Divmod(): "
        # takes two numbers
        # It returns a tuple of quotient amd remainder of a division operation
# print(divmod(16,4))    # (4,0)  4--> quotient  0-->rem

"--Min() and Max()"
# print(min(34,56,98,45))  #34
# print(max(34,56,78,97))  #97
# lis=[56,56,45,87]
# print(max(lis))   #87
# print(min(lis))   #45

# lis1=["Bhav","Anni","Dhee","Cherry"]
# print(max(lis1))   #Dhee
# print(min(lis1))   #Anni

# lis2=[2,"Bha","56",89]
# print(min(lis2))        #--> '<' not supported between instances of 'str' and 'int'
# print(max(lis2))  #--> '>' not supported between instances of 'str' and 'int'


"--> Math Functions"
                # Math Functions are stored in math module. We get this module into our program through importing.
                # To import a module in to our program, we must access it using "import" keyword.

import math

"--Sqaure root of a number"
# print(math.sqrt(81))   # 9.0 --> returns a floating-point number (decimal), even if the result is a perfect square.
# print(math.isqrt(81))  # 9   --> returns the integer square root of x

"--Ceil Function"
# print(math.ceil(3.16))  # 4

"--Floor Function"
# print(math.floor(3.16))  # 3

"--Factorial of number"
# print(math.factorial(5))  #120

"--Constant"
# print(math.pi)  # 3.141592653589793

# print(math.e)  # 2.718281828459045

lis=[3,5,7,8]
rev=[]
for i in lis:
    rev.insert(0,i)
print(rev)

lis.clear()
print(lis)