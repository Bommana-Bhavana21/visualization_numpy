"--Find the square root of 143"
import math
# print(math.sqrt(143))  # 11.958260743101398
# print(math.isqrt(143))  # 11

"--Round math.pi to 3 decimals"
# print(round(math.pi,3)) # 3.142

"--Find the factorial of a number entered by the user"
# n=int(input("Enter: "))
# print(math.factorial(n))

"--Calculate the floor and ceiling of 5.89"
# print(math.floor(5.89))  # 5
# print(math.ceil(5.89))   # 6

"--Convert 60 degrees to radians"
# print(math.radians(60))

"--Find the Greatest Common Divisor(GCD) of two numbers"
# print(math.gcd(12,4))   # 4

"--Find the LCM of two numbers using GCD"

"--Calculate the logarithm (base 10) of 1000"
# print(math.log10(1000))   # 3.0

"--Calculate sine,coseine and tangent of 30 degrees"
# print(math.sin(30))
# print(math.cos(30))
# print(math.tan(30))

"--Find the absolute difference between math.pow(2,5) and math.sqrt(400)"
# print(math.pow(2,5))    # 32.0
# print(math.sqrt(400))   # 20.0

"--Write a program to calculate compound interest using math.pow()"

"--Create a function that computes "

"--Create a list of 5 fruits and print it"
lis=["Mango","Apple","Banana","Grapes","Guava"]
# print(lis)

"--Append a new fruit to the list"
# lis.append("Orange")
# print(lis)

"--Remove the second item from the list"
# lis.remove("Apple")
# print(lis)

"--Find the length of the list"
# print(len(lis))

"--Sort the list in ascending or desceding order"
# lis.sort()
# print(lis)

# lis.sort(reverse=True)
# print(lis)

# list1=[2,5,7,2,4,5]
# list1.sort()
# print(list1)

"--print the min and max of list"
# print(max(lis))   # Mango
# print(min(lis))   # Apple

"--Count the occurences of a particular item in the list"
# print(lis.count('Grapes'))

"--Reverse a list without using slicing"
# lis.reverse()
# print(lis)

"--Merge two lists into one using + and .extend()"
# lis=lis+["Jamun"]
# print(lis)   # ['Mango', 'Apple', 'Banana', 'Grapes', 'Guava', 'Jamun', 'Blueberry']

# lis.extend("Blueberry")  # ['Mango', 'Apple', 'Banana', 'Grapes', 'Guava', 'Jamun', 'B', 'l', 'u', 'e', 'b', 'e', 'r', 'r', 'y']

# lis.extend(["Blueberry"]) # ['Mango', 'Apple', 'Banana', 'Grapes', 'Guava', 'Jamun']
# print(lis)

"--Remove all duplicates from a list"
# lis=["Bha","Megg","Cha","Rak","Megg"]
# lis=list(set(lis))
# print(lis)          # ['Cha', 'Bha', 'Megg', 'Rak']

"--Accept numbers until -1 is entered. store and print them"
# n=input("Enter: ")
# while n!='-1':
#     print(n)
#     n=input("Enter: ")   # for this we have take numbers as strings 
#                        # if not it will print -1 also instead of stop
# print(n)    # this print -1 also, cause this line is outside loop 
                    
# m=[]
# while True:
#     n=int(input("Enter: "))
#     if n== -1:
#         break
#     m.append(n)
# print(m)        # [567, 567890] --> storing them 

# numbers = []
# n = int(input("Enter a number (-1 to stop): "))

# while n != -1:
#     numbers.append(n)  
#     n=int(input("Enter: "))
# print(numbers)               # [657890, 6789]

"--Find the second largest and second smallest in the list"
# lis=[2,6,3,1,2,6,8,6]
# lis=list(set(lis))
# lis.sort()
# print(lis)      # [1, 2, 3, 6, 8]
# print(lis[1])   # 2
# print(lis[-2])  # 6

"--Create a nested list and acess it's elements"
# lis=["Grapes",[2,5,4],"Cha",(5,8,3)]
# print(lis[1])   # [2,5,4]
# x=lis[1]
# print(x[2])   # 4
# print(lis[3][1])  # 8

"--Implement bubble sort on a list without using .sort()"


"--Create a tuple of 5 colors and print it"
tup=('Green','Yellow','White','Grey','Pink','Red')
# print(tup)

"--Print the length of the tuple"
# print(len(tup))    # 6

"--Access the third element of the tuple"
# print(tup[2])   # white

"--Use slicing to print the first three elements"
# print(tup[:3])    # 0 to 3-1 = 2 -->('Green', 'Yellow', 'White')

"--Check if a value exists in a tuple"
# x='Yellow'
# if x in tup:
#     print("Yes")
# else:
#     print("No")

"--Find the index of an element in the tuple"
# print(tup.index("Pink"))   #  4

"--Count how many times an element appears in a list"
# print(tup.count("Grey"))   # 1

"--Covert a list to a tuple using tuple()"
# lis=[1,4,78,3,8]
# tup=tuple(lis)
# print(tup)       # (1, 4, 78, 3, 8)

"--Convert a tuple to a list and modify an element"
# lis=list(tup)
# lis[3]="Blue"
# print(lis)     # ['Green', 'Yellow', 'White', 'Blue', 'Pink', 'Red']

"--Unpack a tuple into multiple variables"
