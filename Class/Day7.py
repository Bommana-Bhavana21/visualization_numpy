"--TUPLE COMPREHENSIONS--"
str="something"
# op=(x for x in str)
# print(op)          # <generator object <genexpr> at 0x00000270BF8642B0> --> generator created

# op=tuple(x for x in str)
# print(op)                   # ('s','o','m','e','t','h','i','n','g')

"--Generate a tuple of co-ordinates (pair of num and its square)"
# op1=tuple((x,x**2) for x in range(1,6))
# print(op1)              # ((1, 1), (2, 4), (3, 9), (4, 16), (5, 25))

"--print vowels tuple"
str="tuple comprehensions"
# op2=tuple(x for x in str if x in 'aeiouAEIOU')
# print(op2)          # ('u', 'e', 'o', 'e', 'e', 'i', 'o')

"--Print vowels in set"
# op2={x for x in str if x in 'aeiouAEIOU'}
# print(op2)          # {'u', 'o', 'e', 'i'}  --> prints unique values

"--genearte dictionary values from string" ## --> dictionary is unordered and unique
str="somethghing"
# op3={x for x in str}
# print(op3)              # {'i', 'e', 'g', 's', 't', 'n', 'h', 'm', 'o'} --> unordered and unique

# op3={x:x for x in str}
# print(op3)      # {'s': 's', 'o': 'o', 'm': 'm', 'e': 'e', 't': 't', 'h': 'h', 'g': 'g', 'i': 'i', 'n': 'n'}

# op3={'x':x for x in str}    #  --> giving same key "x" to all values
# print(op3)      # {'x': 'g'}  --> latest value with single key

"--"
# lis=["js","html","css","python","react"]

# x=[0,1,2,3,4]
# op4={a:i for a in x for i in lis}   # {0: 'react', 1: 'react', 2: 'react', 3: 'react', 4: 'react'}
# op4={i:x for x in lis for i in range(0,5)}   # {0: 'react', 1: 'react', 2: 'react', 3: 'react', 4: 'react'}
"-->correct o/p"
# op4={x:lis[x] for x in range(len(lis))}
# print(op4)          # {0: 'js', 1: 'html', 2: 'css', 3: 'python', 4: 'react'}

"--print keys and values-'10000coders'."
dict={"stu1":"Kiran","stu2":"nandini","stu3":"ajay","stu4":"vishnu"}
# op5={x:dict[x]+(" - 10000coders") for x in dict}
# print(op5)          # {'stu1': 'Kiran - 10000coders', 'stu2': 'nandini - 10000coders',
                    # 'stu3': 'ajay - 10000coders', 'stu4': 'vishnu - 10000coders'}

"---NESTED FOR LOOPS---"
lis=["hello","some","python","java"]
# revr=[]
# for x in range(len(lis)-1,-1,-1):
#         revr.append(lis[x])    
# print(revr)         # ['java', 'python', 'some', 'hello']

lis=["hello","some","python","java"]
# # revr=[]
# revr=""
# for x in lis:
#     for i in range(len(x)-1,-1,-1):
#         # print(x[i])   # each reversed letter line by line
#         # revr.append(x[i])
#         revr+=x[i]    # ollehemosnohtypavaj
#     # print(revr)    # ['o', 'l', 'l', 'e', 'h', 'e', 'm', 'o', 's', 'n', 'o', 'h', 't', 'y', 'p', 'a', 'v', 'a', 'j']
# print(revr)     # ['o', 'l', 'l', 'e', 'h', 'e', 'm', 'o', 's', 'n', 'o', 'h', 't', 'y', 'p', 'a', 'v', 'a', 'j']

"--star pattern without using 'end'."
# n=5
# for i in range(1,n+1):
#     rows=""
#     for j in range(1,i+1):
#         rows+="*"
#     print(rows)            # *  **  ***  ****  ***** --> line by line

"-- reverse each number in a list"
lis=[123,456,789,146,9801]

"--print numner pattern without using end"
# n=5
# for i in range(1,n+1):
#     rows=0
#     for j in range(1,i+1):
#         rows=rows*10+j     #  rows*=10+j --> wrong o/p ==> 5 zeros line by line
#         # print(j,end="")
#     print(rows)                 # 1 12 123 1234 12345 --> line by line

"-- 1 22 333 4444 55555  --> line by line"
# n=5 
# for i in range(1,n+1):
#     rows=0
#     for j in range(1,i+1):
#         rows=rows*10+i
#     print(rows)             # 1 22 333 4444 55555  --> line by line

"-- ☺  ☺☻  ☺☻♥  ☺☻♥♦  ☺☻♥♦♣  --> line by line"
# n=5
# for i in range(1,n+1):
#     rows=""
#     for j in range(1,i+1):
#         rows+=chr(j)
#     print(rows)       # ☺  ☺☻  ☺☻♥  ☺☻♥♦  ☺☻♥♦♣  --> line by line

"-- a ab abc abcd abcde --> line by line"
# n=5
# for i in range(1,n+1):
#     rows=""
#     for j in range(97,97+i): # (or) for j in range(1,i+1)   # for caps --> (67,67+i)
#         rows+=chr(j)         # (or) roes+=chr(97+j-1) --> 97+1-1 = 97 ==> a
#     print(rows)          # a ab abc abcd abcde --> line by line

"-- a bb ccc dddd eeeee --> line by line"
# n=5
# for i in range(1,n+1):
#     rows=""
#     for j in range(1,i+1):
#         rows+=chr(97+i-1)
#     print(rows)             # a bb ccc dddd eeeee --> line by line

"-- B Bh Bha Bhav Bhava Bhavan Bhavana --> line by line" 
str="Bhavana"
# rows=""
# for i in range(len(str)):      # (or)   for i in str:
#     rows+=str[i]               # (or)       rows+=i   
#     print(rows) 
# print()

"-- *****  ****  ***  **  * --> line by line"
# n=5
# for i in range(n,0,-1):  # --> 5 to 1 step -1
#     rows="" 
#     for j in range(1,i+1):  # 1 to 5  --> i=5+1 =6 ==> end-1 ==> 6-1 =5
#         rows+="*"
#     print(rows)

"-- edcba edcb edc ed e"
# n=5
# for i in range(n,0,-1):
#     rows=""
#     for j in range(1,i+1):
#         rows+=chr(97+n-j)
#     print(rows)

"-- abcde abcd abc ab a --> line by line"
# n=5
# for i in range(n,0,-1):
#     rows=""
#     for j in range(97,97+i):
#         rows+=chr(j)
#     print(rows)

"-- "
lis=["hi","hello","some","hi","thing"]
#o/p= { "hi":2,"hello":1,"some":1,"thing":1}
# dict={}
# for i in lis:
#     if i in dict:
#         dict[i]+=1
#     else:
#         dict[i]=1
# print(dict)         # {'hi': 2, 'hello': 1, 'some': 1, 'thing': 1}

"-- {'B': 1, 'A': 3, 'N': 2}"
str="BANANA"
# dict={}
# for i in str:
#     if i in dict:
#         dict[i]+=1
#     else:
#         dict[i]=1
# print(dict)          # {'B': 1, 'A': 3, 'N': 2}

"-- "


