"Write a Python program to calculate the length of a string."
str1="Bhavana"
# n=len(str)
# print(n)  # 7

# x=len(str1[0:])
# print(x)        # 7

# c=0
# for i in str1:
#     c=c+1
# print(c)  # 7

# c=0
# for i in range(len(str1)):
#     c=c+1
# print(c)   # 7  --> index 0 to 6 total c=7

# op=lambda str1: len(str1)
# print(op("Bhavana"))    # 7

"--> wrong approach using functions"

# str2="Madam"
# def len_str(x):
#     c=0
#     for x in str2:  #  o/p came but not correct bc input parameter("x") is not using here, just using global variable("str2")
#         c+=1
#     return c
# print(len_str(str2))   # 5  # even if we give input string here it takes str2 only

"--> crct approach"

# def len_str(x):
#     c=0
#     for _ in x:   # can take any variable but it color dull bc we not using in code in loop so taking "_", used when variable is unused
#         c+=1
#     return c
# print(len_str("Madame"))  # 6
# str3="Hello"
# print(len_str(str3))   # 5

# def len_str(x):
#     if x=="":
#         return 0
#     else:
#         return len(x)
# print(len_str(""))    # 0
# print(len_str(" "))   # 1
# print(len_str("Bha"))  # 3


"_  --> used in"

"--> stores the last expression of an expression"

# --> in command prompt
# >> 5+2

# ans came 7 then _ is used 
# >> _*2

# 7 is stored in _ ans became 14

# --> here it can't store sircetly we need to defined 
# a=5+2
# print(a) # 7
# _=4
# _=_*2
# print(_)  # 8

"--> for ignoring values"
# a,_,b=(1,2,3)
# print(a,b)   # 1 3

# a,c,b=(1,2,3)
# print(a,b)  # 1 3

# same ans c stored value 2 same "_" stored value 2
# but programmers ignore the "_" variable

# a,*_,b=(1,2,3,4,5)
# print(a,b)   # 1 5
# print(_)    # [2, 3, 4]

"--> Using while loop"
# c=0;i=0
# while i<len(str1):  # i=0 < len(str1) = 7  --> 0 to 6 total c=7
#     c+=1
#     i+=1
# print(c)    # 7

# def len_str(x):
#     c=0
#     i=0
#     while i<len(x):
#         c+=1
#         i+=1
#     return c
# print(len_str("Water Melon"))  # 11 --> space also count


"--> Using recursion"

# def len_str(x):
#     if x=="":
#         return 0
#     else:
#         # return len_str(x[0:])   # recursion infinite times, string is not shorted

#         return 1+ len_str(x[1:])  # --> 1+len_str("havana") ... len_str("")
# print(len_str("Bhavana"))       # 7

"--> Using Generator"
# length=sum(1 for _ in str1)
# print(length)    # 7 

# for each variable 1 is added ans sum it. --> Bhavana = 1+1+1+1+1+1+1

"--> Using enumerate()"
# --> enumerate() takes an iterable and returns a pair of index and value

# s="Hello"
# print(list(enumerate(s)))  # [(0, 'H'), (1, 'e'), (2, 'l'), (3, 'l'), (4, 'o')]

# count=0
# for i,_ in enumerate(str1): # i starts from "0", characters are not used in this so, taken "_" variable
#     count= i + 1   # count=count+1 also same res, i rely on index, count on no. of loop iterations 
# print(count)   # 7 

