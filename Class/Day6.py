"--Comprehensions--"
data=["hey","You","Okay","Nice"]

# op=[]
# for x in data:
#     print(len(x))    # 3 3 4 4 --> line by line
#     op.append(len(x))
# print(op)            # [3, 3, 4, 4]

"--> [expression/operation iteration]"
    # to perform operation by iterating every element in 
    # list/tuples/sets/dictionaries/strings
    # in short and single line we can use comprehensions

"-->Steps of flow"
    # --> first goes to iteration
    # --> then goes to operation/expression

# op=[len(x) for x in data]
# print(op)       # [3, 3, 4, 4]

"--Multiply each item with 3"
lis=[2,4,6,8,11,5,7,9,21]
# op=[x*3 for x in lis]
# print(op)             # [6, 12, 18, 24, 33, 15, 21, 27, 63]

"--Create a list of numbers from 5 to 10 using comprehensions"
# op=[x for x in range(5,11)]
# print(op)       #[5, 6, 7, 8, 9, 10]

"--Create a list of squares of a numbers from 10 to 20 using comprehensions"
# op=[x**2 for x in range(10,21)]
# print(op)               #  [100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400]

"--Convert every string to upper case and create new list"
lis1=["hi","hello","some","python"]
# op=[x.upper() for x in data]
# print(op)               # ['HEY', 'YOU', 'OKAY', 'NICE']

"""
we can't write more lines of code in comprehensions, only single line is comprehensions
so use Functions
"""

"--Convert every string to uppercase and create new list"
# def caseConversion(x):
#     # for x in lis1:
#         if x.isupper():
#             return (x.lower())
#         else:
#             return (x.upper())
# op=[caseConversion(str) for str in lis1]    # HI HELLO SOME PYTHON (line by line)--> print 4 times
# print(op)                # ['HI', 'HELLO', 'SOME', 'PYTHON']

" # --> so remove line 47"  # --> now got ==> HI HELLO SOME PYTHON --> line by line
" # --> need to return a list not items so use 'RETURN' "

"""
--> first goes to op line and iterates then goes to function and checks each item for given code
"""

"--In single line reverse a string usng slicing"
# op=[x[::-1] for x in lis1]  # --> don't use in interviews until they ask
# print(op)              # ['ih', 'olleh', 'emos', 'nohtyp']

"--Reverse each string in the list"
# def rev(x):
#     revr=""
#     for i in range(len(x)-1,-1,-1):
#         revr+=x[i]
#     return (revr)
# op=[rev(x) for x in lis1]
# print(op)               # ['ih', 'olleh', 'emos', 'nohtyp']

"--observe o/p"
# def rev(x):
#     revr=""
#     for i in range(len(lis1)-1,-1,-1):
#         revr+=lis1[i]
#     return (revr)
# op=[rev(x) for x in lis1]
# print(op)      # ['pythonsomehellohi', 'pythonsomehellohi', 'pythonsomehellohi', 'pythonsomehellohi']

"--observe o/p"
# def rev():
    # revr=""
    # for i in range(len(lis1)-1,-1,-1):
        # revr+=lis1[i]
    # return (revr)
# print(rev())          # pythonsomehellohi

"--[Expression iteration filteration]"
    # 1. Iteration
    # 2. Filteration
    # 3. Expression

"--flow of"    
    # 1. Iteration
    # 2. Expression    by filtering elements

"--Using slicing"
# op4=[x[::-1] for x in lis1 if len(x)>4]
# print(op4)      # ['olleh', 'nohtyp']

"--using func in line 66"
# op4=[rev(x) for x in lis1 if (len(x)>4)]
# print(op4)       # ['olleh', 'nohtyp']

"--Create list of numbers by subtracting 3 from numbers which are even"
lis1=[12,79,5,11,19,23,24,10]
# op=[x-3 for x in lis1 if x%2==0]     # 12-3 = 9, 24-3 = 21, 10-3 = 7 

# op=["hello" for x in lis1 if x%2==0]  # ['hello', 'hello', 'hello']
# print(op)           

"--Checking prime numbers"
# num=12
# isPrime=True
# for i in range(2,num):   # skipping 1 and num itself --> takes from 2 to num-1
#     if num%i==0:        # when it is divisible by 2 it gets isPrime value to False and breaks the loop  
#         isPrime=False
#         break
# if isPrime:
#     print("num is Prime")   
# else:
#     print("num is not Prime")     # num is not Prime
        
"--Print prime numbers from 2 to 50"
# def prime(num):
#     isPrime=True
#     for i in range(2,num):   
#         if num%i==0:          
#             isPrime=False
#             break
#     if isPrime:
#         return True
#     else:
#         return False
# op=[x for x in range(2,51) if (prime(x))]
# print(op)           # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

"--Create a list of first five amstrong numbers, perfect numbers"
"perfect squares, neon numbers and sunny numbers"

