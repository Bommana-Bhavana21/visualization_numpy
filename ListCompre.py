"--Create a list of numbers from 1 to 10."
# op=[x for x in range(1,11)]
# print(op)           # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# op1=[x+1 for x in range(10)]
# print(op1)       # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

"--Generate a list of even numbers between 1 and 20."
# op3=[x for x in range(1,21) if x%2==0]
# print(op3)              # [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

"--Generate a list of odd numbers between 1 and 20."
# op4=[x for x in range(1,20) if x%2!=0]
# print(op4)          # [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]

"--Create a list of squares of numbers from 1 to 15."
# op5=[x**2 for x in range(1,16)]
# def square(x):
#     return x**2
# op5=[square(x) for x in range(1,16)]
# print(op5)    #  [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225]

"--Generate a list of cubes of numbers from 1 to 10."
# op6=[x**3 for x in range(1,11)]
# print(op6)          # [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]

"--Create a list of numbers divisible by 3 between 1 and 30."
# op7=[x for x in range(1,31) if x%3==0]
# print(op7)    # [3, 6, 9, 12, 15, 18, 21, 24, 27, 30]

"--Make a list of numbers from 1 to 50 that are divisible by both 2 and 5."
# op8=[i for i in range(1,51) if i%2==0 and i%5==0]
# print(op8)    # [10, 20, 30, 40, 50]

"--Create a list where each element is the double of numbers from 1 to 10"
# op9=[i*2 for i in range(1,11)]
# print(op9)          # [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

"--Make a list of the first 10 multiples of 7."
# op10=[i*7 for i in range(1,11)]
# print(op10)   # [7, 14, 21, 28, 35, 42, 49, 56, 63, 70]

"--Create a list of numbers from 1 to 20 but replace each even number with 'even' and odd numbers with odd'."
# op11=["even" if i%2==0 else "odd" for i in range(1,21)]
# print(op11)
# ['odd', 'even', 'odd', 'even', 'odd', 'even', 'odd', 'even', 'odd', 'even', 'odd', 'even', 'odd',
#  'even', 'odd', 'even', 'odd', 'even', 'odd', 'even']

"--Create a list of all characters from the string 'Python'."
# op1=[x for x in 'Python']
# print(op1)    # ['P', 'y', 't', 'h', 'o', 'n']

"--Create a list of all uppercase characters from 'Learning List Comprehensions'."
# op2=[i for i in 'Learning List Comprehensions' if i.isupper()]
# print(op2)   # ['L', 'L', 'C']

"--Extract all vowels from the string 'Programming is fun'."
# op3=[i for i in 'Programming is fun' if i in 'aeiouAEIOU']
# print(op3)              # ['o', 'a', 'i', 'i', 'u']

"--Extract all consonants from 'Programming is fun'."
# op4=[i for i in 'Programming is fun' if i not in 'aeiouAEIOU']
# print(op4)   # ['P', 'r', 'g', 'r', 'm', 'm', 'n', 'g', ' ', 's', ' ', 'f', 'n']

"""
In above o/p all spaces also got printed 
"""
# op4=[i for i in 'Programming is fun' if i not in 'aeiouAEIOU' and i not in " "]
# print(op4)   # ['P', 'r', 'g', 'r', 'm', 'm', 'n', 'g', 's', 'f', 'n']

"--Make a list of ASCII(ord(chr)) values for each character in 'Hello World'."
# op5=[ord(i) for i in 'Hello World']
# print(op5)   # [72, 101, 108, 108, 111, 32, 87, 111, 114, 108, 100]

"--Create a list of words in uppercase from ['apple', 'banana', 'grape']."
# lis=['apple', 'banana', 'grape']
# op6=[i.upper() for i in lis]
# print(op6)   # ['APPLE', 'BANANA', 'GRAPE']

"--Extract the first letter of each word in ['hello', 'world', 'python']."
# lis=['hello', 'world', 'python']
# op7=[i[0] for i in lis]
# print(op7)      # ['h', 'w', 'p']

"--From ['cat', 'dog', 'elephant', 'ant'], create a list of words with exactly 3 letters."
# lis=['cat', 'dog', 'elephant', 'ant']
# op8=[i for i in lis if len(i)==3]
# print(op8)        # ['cat', 'dog', 'ant']

"--From 'Python is cool', create a list without spaces."
# op9=[i for i in 'Python is cool' if i not in " "]
# print(op9)          # ['P', 'y', 't', 'h', 'o', 'n', 'i', 's', 'c', 'o', 'o', 'l']

"--Reverse each word in ['apple', 'banana', 'grape'] using list comprehension."
# lis=['apple', 'banana', 'grape']
# op10=[i[::-1] for i in lis]   # ['elppa', 'ananab', 'eparg']
# def rev(x):
#     revr=""
#     for i in range(len(x)-1,-1,-1):     # / for i in len((x)-1,-1,-1):
#         revr+=x[i]                      # o/p:  ['eee', 'aaa', 'eee']
#     return revr
# op10=[rev(x) for x in lis]
# print(op10)    # ['elppa', 'ananab', 'eparg']

"--Convert a list [1, 2, 3, 4, 5] to strings: ['1', '2', '3', '4', '5']."
# lis=[1, 2, 3, 4, 5]
# op1=[str(i) for i in lis]
# print(op1)          # ['1', '2', '3', '4', '5']

"--Given [10, 20, 30, 40, 50], create a new list where each element is increased by 10."
# lis=[10, 20, 30, 40, 50]
# op2=[x+10 for x in lis]
# print(op2)      # [20, 30, 40, 50, 60]

"--From [5, 10, 15, 20], create a list of half-values ([2.5, 5, 7.5, 10])."
# lis=[5, 10, 15, 20]
# op3=[x//2 if x%2==0 else x/2 for x in lis]
# print(op3)          # [2.5, 5, 7.5, 10]

"--From a nested list [[1, 2], [3, 4], [5]], flatten it into [1, 2, 3, 4, 5]"
# lis=[[1, 2], [3, 4], [5]]
# op4=[i for x in lis for i in x] 
# print(op4)          # [1, 2, 3, 4, 5]

"--Generate a 3x3 matrix using numbers 1 to 9 (as a list of lists)."
# op5=[[j for j in range(i,i+3)]for i in range(1,10,3)]
# print(op5)          # [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
"""
The outer loop: for i in range(1, 10, 3)
        Takes starting numbers for each row: 1, 4, 7.

The inner loop: [j for j in range(i, i+3)]
        Builds each row with 3 numbers.
"""

"--For a list ['apple', 'banana', 'pear'], create a list of their lengths."
# lis=['apple', 'banana', 'pear']
# op6=[len(x) for x in lis]
# print(op6)      # [5, 6, 4]

"--From [1, 2, 3, 4, 5], create a list of tuples like (x, x**2)."
# lis=[1, 2, 3, 4, 5]
# op7=[(x,x**2) for x in lis]
# print(tuple(op7))       # ((1, 1), (2, 4), (3, 9), (4, 16), (5, 25))

"--From [1, -2, 3, -4, 5], make a list with only positive numbers."
# lis=[1, -2, 3, -4, 5]
# op8=[x for x in lis if x>0]
# print(op8)          # [1, 3, 5]

"--From [1, 2, 3, 4, 5], make a list of squares of only even numbers."
# lis=[1, 2, 3, 4, 5]
# op9=[x**2 for x in lis if x%2==0]
# print(op9)          # [4, 16]

"--Flatten [[[1, 2]], [[3, 4]], [[5]]] into [1, 2, 3, 4, 5]."
# lis=[[[1, 2]], [[3, 4]], [[5]]]
# # op10=[[i for i in x]for x in lis]     #  same as i/p,cause there is another list 
# op10=[a for x in lis for i in x for a in i]
# print(op10)     #  [1, 2, 3, 4, 5]

"--Create a list of all numbers from 1 to 50 that are multiples of 4 but not 8."
# op1=[x for x in range(1,51) if x%4==0 and x%8!=0]
# print(op11)         # [4, 12, 20, 28, 36, 44]

"--From 'OpenAI', create a list where each letter is repeated twice."
# str='OpenAI'
# op2=[x*2 for x in str]
# print(op2)              # ['OO', 'pp', 'ee', 'nn', 'AA', 'II']

"--From [1, 2, 3, 4, 5], create a list with cumulative sums [1, 3, 6, 10, 15] (no loops)."
# lis=[1, 2, 3, 4, 5]
# lis1=[]
# sum=0
# for i in lis:
#     sum+=i                # 0+1 =1 , 1+1=2, 1+2+3=6, 1+2+3+4=10, 1+2+3+4+5=15
#     lis1.append(sum)
# print(lis1)             # [1, 3, 6, 10, 15]

# op3=[sum(lis[:i+1]) for i in range(len(lis))]
# print(op3)          # [1, 3, 6, 10, 15]

"--Make a list of all digits from a string 'I am 20 years old and have 2 cats'."
# str='I am 20 years old and have 2 cats'
# op4=[int(x) for x in str if x.isdigit()]   # [2, 0, 2]
# print(op4)  

# op4=[x for x in str if x.isdigit()] # ['2', '0', '2']
# print(op4)

# print(int(op4))   # TypeError: int() argument must be a string, a bytes-like object 
                  # or a real number, not 'list'

"--From [2, 4, 6, 8], create a list of reciprocals [0.5, 0.25, 0.1666, 0.125]"
# lis= [2, 4, 6, 8]
# op5=[1/x for x in lis]   # [0.5, 0.25, 0.16666666666666666, 0.125]
# op5=[round(1/x,4) for x in lis]
# print(op5)              # [0.5, 0.25, 0.1667, 0.125]

"--From [1, 2, 3, 4, 5], generate a list like [1, -2, 3, -4, 5]."
# lis=[1, 2, 3, 4, 5]
# op6=[-i if i%2==0 else i for i in lis]
# print(op6)          # [1, -2, 3, -4, 5]

"--Create a list of all characters from 'hello' except 'l'."
# str="hello"
# lis=[]
# for i in str:
#     if i=='l':
#         continue
#     lis.append(i)
# print(lis)              # ['h', 'e', 'o']

# op7=[i for i in str if i!='l']
# print(op7)          # ['h', 'e', 'o']

"--From [10, 15, 20, 25, 30], make a list where elements are 'large' if greater than 20, else 'small'."
# lis=[10, 15, 20, 25, 30]
# op8=["large" if i>20 else "small" for i in lis]  # --> observe o/p
# print(op8)      # ['small', 'small', 'small', 'large', 'large']

"--From ['red', 'green', 'blue'], create a list where each word is reversed."
# lis=['red', 'green', 'blue']
# def rev(x):
#     revr=""
#     for i in range(len(x)-1,-1,-1):
#         revr+=x[i]
#     return revr
# op9=[rev(x) for x in lis]
# print(op9)          # ['der', 'neerg', 'eulb']

"--Generate a list of 10 random integers between 1 and 100 (hint: use random.randint inside a comprehension)."
# import random
# op10=[random.randint(1,100) for x in range(10)]  # --> here x will be in light color as it is not used anywhere in code

# op10=[random.randint(1,100) for _ in range(10)]   #  --> x is not used we can use '_' as anonymous variable
# print(op10)   # [51, 22, 65, 52, 42, 95, 81, 94, 93, 36]
              # [50, 40, 57, 3, 14, 100, 81, 52, 27, 9]   --> gives 10 random numbers each time  

"--Create a list of all perfect squares between 1 and 100 (e.g., [1, 4, 9, ...])."
# op1=[x*x for x in range(1,101)]
# print(op1)

"--From the string 'Data Science', make a list of all unique characters (no duplicates)."
# str="Data Science"
# unique=[]
# for i in str:
#     if i not in unique:
#         unique.append(i) 
# print(unique)            # ['D', 'a', 't', ' ', 'S', 'c', 'i', 'e', 'n']

# [unique.append(x) for x in str if x not in unique]
# print(unique)        # ['D', 'a', 't', ' ', 'S', 'c', 'i', 'e', 'n']

"--Same using with 'dict.fromkeys'."
# op2=list(dict.fromkeys(str))
# print(op2)              # ['D', 'a', 't', ' ', 'S', 'c', 'i', 'e', 'n']

# op2=[unique.append(x) for x in str if x not in unique]
# print(op2)     # [None, None, None, None, None, None, None, None, None]

"--Create a list of all words longer than 4 letters from the sentence 'Python list comprehensions are powerful and fun'."
str='Python list comprehensions are powerful and fun'

# op3=[x for x in str if len(x)>4]  # Here x is a single(1) character so it iterates for 1.
                                # so it gives []
"""
so use .split(), string splits into words of list
"""
# op3=[x for x in str.split() if len(x)>4]
# print(op3)   #  ['Python', 'comprehensions', 'powerful']

"--Build a list of tuples (number, cube) for all numbers from 1 to 10."
# op4=tuple((x,x**3) for x in range(1,11))
# print(op4)        # ((1, 1), (2, 8), (3, 27), (4, 64), (5, 125), (6, 216), (7, 343), (8, 512), (9, 729), (10, 1000))

"--From [10, 25, 30, 5, 40], create a list of elements greater than the average of the list."

# def greater(lis):
#     sum=0
#     for i in lis:
#         sum+=i
#     avg=sum/len(lis)    # avg = 22
#     res=[]
#     for i in lis:     #  [25, 25, 25, 25, 25] --> prints same number so take new []
#         if i > avg:
#              res.append(i)
#     return res
lis=[10, 25, 30, 5, 40]
# print(greater(lis))             # [25, 30, 40]

# res=greater(lis)
# print(res)                # [25, 30, 40]

# avg=sum(lis)/len(lis)
# op5=[x for x in lis if x>avg]
# print(op5)                      # [25, 30, 40]

"--For a list [1, 2, 3, 4, 5], generate a list like [1, 4, 9, 16, 25] but only for odd numbers (skip even ones)."
# lis=[1,2,3,4,5]
# op6=[x**2 for x in lis if x%2!=0]
# print(op6)               # [1, 9, 25]

"--Given [3, 6, 9, 12, 15], create a list where each element is 'multiple of 3' or 'multiple of 5' (or both)."
lis=[3, 6, 9, 12, 15]
res=[]
# for x in lis:
#     if x%3==0 and x%5==0:
#         res.append("multiple of 3 abd multiple of 5")
#     elif x%3==0:
#         res.append("multiple of 3")
#     elif x%5==0:             # we need to use elif not else here, bc when any x is not divisible by 3 it will labelled as divible by 3 incorrect
#         res.append("multiple of 5")
# print(res)       # ['multiple of 3', 'multiple of 3', 'multiple of 3', 'multiple of 3', 'multiple of 3 abd multiple of 5']

# op7=["By Both" if x%3==0 and x%5==0 
#      else "multiple of 3" if x%3==0 
#      else "multiple of 5"
#      for x in lis
#      ]
# print(op7)              # ['multiple of 3', 'multiple of 3', 'multiple of 3', 'multiple of 3', 'By Both']

"--Extract all digits from 'I bought 4 pens for 120 rupees' as integers."
str='I bought 4 pens for 120 rupees'
# op8=[int(x) for x in str if x.isdigit()]
# print(op8)              # [4, 1, 2, 0]

"--From ['apple', 'banana', 'grape', 'kiwi'], create a list of words that start with a vowel"
lis=['apple', 'banana', 'egrape', 'ukiwi']
# op9=[i for i in lis if i.startswith('a') or i.startswith('e') or i.startswith('i') or i.startswith('o') or i.startswith('u')]

# op9=[i for i in lis if i[0] in 'aeiouAEIOU']
# print(op9)           # ['apple', 'egrape', 'ukiwi']

"--Flatten a nested list like [[1, 2, 3], [4, 5], [6, 7]] into a single list."
lis=[[1, 2, 3], [4, 5], [6, 7]]
# op1=[i for x in lis for i in x]
# print(op1)             # [1, 2, 3, 4, 5, 6, 7]

"--Generate a list of the first 10 Fibonacci numbers using a comprehension (hint: you’ll need logic inside)."
# def fibo(n):
#     a,b=0,1
#     series=[]
#     for x in range(n):
#         series.append(a)
#         a=b
#         b=a+b
#     return series
# print(fibo(10))    # [0, 1, 2, 4, 8, 16, 32, 64, 128, 256]

'--This is very unreadable (walrus trick)'
# a,b=0,1
# op2=[(a:=b,b:=a+b)[0] for _ in range(10)]
# print(op2)               # [1, 2, 4, 8, 16, 32, 64, 128, 256, 512]
"""
a:=b --> walrus operator
:= --> is the assignment expression (introduced in Python 3.8).
 --> It assigns b to a, and returns the value so it can be used in the list.

b := a + b
        --> Updates b to the sum of the old a and b, moving to the next Fibonacci term.
        --> Again, the result is returned to be stored in the temporary list.

[a := b, b := a + b]

        --> This creates a temporary list with two elements:
        --> The first element is the new value of a.
        --> The second element is the new value of b.

[...][0]
        --> From that temporary list, it picks the first element only (the new a).
"""
"--> Why is this used?"
        # --> This style is a trick to generate Fibonacci numbers in a list comprehension (because list comprehensions don’t allow multiple simple assignment lines easily).
        # --> But it’s very unreadable and not recommended for beginners.

"--For a list [1, 2, 3, 4, 5], create a new list where each element is the product of all other elements except itself."
# lis=[1, 2, 3, 4, 5]
# def product(x):
#     total=1
#     p=[]
#     for x in lis:
#         total*=x
#         # p.append(total)
# #     return total
    
#     for i in lis:
#        p.append(total//i)   # 120//1=120, 120//2=60,...
#     return p
# # print(product(lis))      # [120, 60, 40, 30, 24]
# op3=[product(x) for x in lis]  # --> [120, 60, 40, 30, 24], printting this 5 times in a list
# print(op3)

"""
What happens here?
1). The function product(x) ignores its parameter x — it always works with the entire list lis.
    So no matter what you pass, it returns [120, 60, 40, 30, 24].
2). op3=[product(x) for x in lis]
        The comprehension calls product(x) for each element in lis.
That means product() runs 5 times, returning the same [120, 60, 40, 30, 24] each time.
"""
"--> You don't actually need the function for this"
# lis=[1, 2, 3, 4, 5]
# total=1
# for x in lis:
#     total*=x

# op3=[total//i for i in lis]
# print(op3)   # [120, 60, 40, 30, 24]

"--If zeros are included in lis"
# --> if more than one zero result will be [0,0,0], cause every product includes 0
# --> if exactly one zero only that position will be non zero 
# --> if no zeros present then above way do

# --> Division by zero is not allowed.
# --> Zeros change the entire product logic (one zero vs many zeros behaves differently).
"-- result=[0]*len(lis1)"
" --> is a Python shortcut to create a list filled with zeros, where the length matches lis1."

# def prod_zer(lis1):
#     zero_count=lis1.count(0)
#     result=[0]*len(lis1)   # --> [0,0,0,0,0], repeats the element 0 exactly 5 times, 
#     if zero_count>1:
#         return result
#     if zero_count==1:
#         prod=1
#         zero_index=lis1.index(0)
#         for i in lis1:
#              if i!=0:
#                 prod*=i
#         result[zero_index]=prod
#         return result
#     total=1
#     for i  in lis1:
#         total*=i
#     result=[]
#     for x in range(len(lis1)):
#         result.append(total//lis1[x])
#         # result[x]=total//lis1[x]    --> same answer
#     return result
# print(prod_zer([1,2,3,4,5]))  # [120, 60, 40, 30, 24]
# print(prod_zer([1,2,0,4,5]))  # [0, 0, 40, 0, 0]
# print(prod_zer([1,2,0,4,0]))  # [0, 0, 0, 0, 0]


"-- Printing "
# lis=[]   # --> all elements came in single list
# for i in range(1,26):
#     lis=[]   # reset for each row
#     for j in range(1,i+1):
#         lis.append(i*j)
#     print(lis)     # [1] [2, 4] [3, 6, 9] [4, 8, 12, 16] [5, 10, 15, 20, 25] ... [25, 50, 75, 100, 125, 150, 175, 200, 225, 250, 275, 300, 325, 350, 375, 400, 425, 450, 475, 500, 525, 550, 575, 600, 625] --> line by line list
# print(lis)  # [25, 50, 75, 100, 125, 150, 175, 200, 225, 250, 275, 300, 325, 350, 375, 400, 425, 450, 475, 500, 525, 550, 575, 600, 625]

"-- Build a 5×5 matrix (list of lists) where each element is row * column."
# n=5
# matrix=[]
# for i in range(1,n+1):  # rows
#     lis=[]
#     for j in range(1,n+1):  # cols
#         lis.append(i*j)    # row * col
#     matrix.append(lis)     # appending lis(as row) in matrix
# print(matrix)   # [[1, 2, 3, 4, 5], [2, 4, 6, 8, 10], [3, 6, 9, 12, 15], [4, 8, 12, 16, 20], [5, 10, 15, 20, 25]]

"--using list comprehension"
# n=5
# op5=[[i*j for j in range(1,n+1)]for i in range(1,n+1)]
# print(op5)   # [[1, 2, 3, 4, 5], [2, 4, 6, 8, 10], [3, 6, 9, 12, 15], [4, 8, 12, 16, 20], [5, 10, 15, 20, 25]]

"--From the string 'Python3.9', extract only alphanumeric characters (ignore symbols)."
str='Python3.9'
# lis=[]
# for i in str:
#     if i.isalnum():
#         lis.append(i)
# print(lis)    # ['P', 'y', 't', 'h', 'o', 'n', '3', '9']

# op6=[i for i in str if i.isalnum()]
# print(op6)      # ['P', 'y', 't', 'h', 'o', 'n', '3', '9']

"--Create a list of all prime numbers between 1 and 50 using a comprehension."
n=50
# lis=[]
# for x in range(2,n+1):  # numbers from 2 to 50
#         for i in range(2,x): # numbers from 2 to 49
#                 # print(i)
#                 # if all(x%i!=0):  # bool is not iterable
#                 if x%i==0:
#                         break
#         else:
#                         lis.append(x)  # only append if loop didn't break
# print(lis)   # 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47


# op7=[x for x in range(2,n+1) if all(x%i!=0 for i in range(2,x))]  # -->x=2, range(2,2), no i to check
#                                 # --> x=3, i=2 ==> 3%2!=0--> True, no more i values so, 3 is added
# print(op7)   # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

"""
all() --> returns True if all conditions inside it are True
in first loop x=2 and in second loop (2,2) no i
in first loop x=3 and in second loop (2,3) i=2  --> 3-1=2
in first loop x=4 and in second loop (2,4) i=2,3 --> 4-1=3
--> all(x%i!=0) ==> x=2, i=no value cond. True 
"""

"-- Check if given number is Prime Number"
# n=50  #(or) 13
# lis=[]
# for i in range(2,n): # --> don't give n+1, cause n%n==0 always true so it always breaks and never goes to else part
#                      # --> for 50 it will give [] if we keep n+1 cause it breaks at first only
#         if n%i==0:
#                 break
# else:
#    lis.append(n)
# print(lis)   # [], because 50 is not prime  # [13]

"--Check if given number(50) is Prime Number using sqrt"
# n=int(50**1/2)  # --> Finding sqrt of given number, so that it checks the factors sqrt result
#                 # --> suppose 36 factors are 1*36, 2*18, 3*13, 4*9, 6*6
#                 # --> when see the reverse factors from 6*6, so finding up to 6 is enough 
# for i in range(2,n+1):  # start from 2
#     if n%i==0:
#         print(f"{n} Not Prime Number")
#         break
# else:
#    print(f"{n} Prime Number")    # 25 Not Prime Number

"--From [1, 2, 3, 4, 5], create a list where each element is replaced by 'square' if it’s a perfect square, else 'not square'."
lis=[1, 2, 3, 4, 5]
# def pf_sq(nums):
#     for x in nums:
#         sq=x**(1/2)
#         print(sq)
#         if sq==int(sq):
#             print("Perfect square")
#         else:
#             print("not perfect square")
# pf_sq(lis)

# op8=["square" if (x**(1/2))==int(x**(1/2)) else "not square" for x in lis ]
# print(op8)              # ['square', 'not square', 'not square', 'square', 'not square']

"--Make a list of all palindromic words from ['madam', 'apple', 'level', 'hello']"
lis=['madam', 'apple', 'level', 'hello']
lis1=[]
rev=""
for x in lis:
    for i in range(len(x)-1,-1,-1):
      rev+=x[i]
      if rev==x:
        lis1.append(x)
print(lis)
            