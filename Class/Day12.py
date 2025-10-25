"---Advance Functions---"

"---First Class Functions---"
# A function is also an object
# We can assign a function as a value to the variable
# We can also use a function in a data structure(list,tuple,set,dictionaries)
# We can also allow a function to pass as a argument into the another function
# We can also allow a function to take another function as a parameter
# We can also allow a function to return another function



"---Higherorder Functions---"

# If a function takes another function as a argument or returns another function

"---Callback Functions---"
# the function which we pass as a parameter into another function, that can be called as a callback function

# def add(a,b):
#     sum=a+b
#     return sum

# def sub(a,b):
#     diff=a-b
#     return diff

# def calc(fun,a,b):
#     op=fun(a,b)     # this fun will call a function that called in line 28
#     return op

# print(calc(add,4,5))  # 9 # here calc is an higherorder function, add is a callback function
# op1=calc(sub,6,5)    
# print(op1)            # 1 

# # in short lines

# add=lambda a,b:a+b
# sub=lambda a,b:a-b
# def calc(fun,a,b):
#     op=fun(a,b)
#     return op
# op1=calc(add,4,5)
# op2=calc(sub,6,5)
# op3=calc(lambda a,b:a/b,4,2)

# print(op1)    # 9
# print(op2)    # 1
# print(op3)    # 2.0


# def square(x):
#     return x**2

# def demo(fun,lis):
#     result=[]
#     for i in lis:
#         sq=fun(i)
#         result.append(sq)
#     print(result)
# demo(square,[1,2,3,4,5])     # [1, 4, 9, 16, 25]
# map(square,[1,2,3,4,5])      # [1, 4, 9, 16, 25]
 
# op=map(square,[1,2,3,4,5]) 
# print(list(op))              # [1, 4, 9, 16, 25]

# op1=map(lambda x:x**3,[1,2,3,4,5])
# print(op1)              # <map object at 0x000001674A50BDC0>
# print(list(op1))        # [1, 8, 27, 64, 125]

"--Map function--"
# map is a builtin-higher order function which iterates every element in the iterable(list,tuple,set) and
# performs a specific task using another function for each and every element
# map will returns always a new array
# can't use with primitive data types, use only with non primitive and sequence types
# map function is a one-time use, so in lines 80,81,82 to get o/p we need to comment other two lines, if not it give empty list/tuple/set 

# ip=['Bhavana','Sahithya','Riya','Megg']
# op2=map(lambda x:"hi-" + x,ip)
# print(list(op2))           # ['hi-Bhavana', 'hi-Sahithya', 'hi-Riya', 'hi-Megg']
# print(tuple(op2))          # ('hi-Bhavana', 'hi-Sahithya', 'hi-Riya', 'hi-Megg')
# print(set(op2))              # {'hi-Riya', 'hi-Sahithya', 'hi-Megg', 'hi-Bhavana'}  


# filter --> It is also a higher order function which can filter the elements in the list/tuple/set based on the condition and returns a new list/tuple/set

# ip1=[1,2,3,4]
# op3=filter(lambda x:x%2==0,ip1)
# print(list(op3))            # [2, 4]
# print(tuple(op3))             # (2, 4)

# --> withput cmnting other lines can store in variable and print that variables at a time
# res=list(op3)

# print(res)          #  [2, 4]
# print(tuple(res))   #  (2, 4)
# print(set(res))     #  {2, 4}

"--Reduce Method--"

ip=[1,2,3,4,5]
# finally it will give a single value as a o/p by reducing the given iterable object
# map --> iterates every element in list/tuple/set and performs task using a function and 
# filter --> iterates every element in list/tuple/set and performs task using a function and
# reduce --> iterates every element in list/tuple/set and performs task using a function and 

# map ---> len(ip)==len(op)
# filter ---> len(ip)>=len(op)
# reduce ---> returns single value 

# in a list multiple dictionaries so keys are not duplicate

# stud_data=[{'name':'kiran'},{'name':'nandu'},{'name':'akhil'},{'name':'lakshmi'}]
# def adding(d):
#     d['city']='hyd'
#     return d 
# op=list(map(adding,stud_data))
# print(op)       # [{'name': 'kiran', 'city': 'hyd'}, {'name': 'nandu', 'city': 'hyd'}, {'name': 'akhil', 'city': 'hyd'}, {'name': 'lakshmi', 'city': 'hyd'}]

# def add(d):
#     d['type']='vehicle'
#     return d
# op1=tuple(map(add,stud_data))
# print(op1)      ({'name': 'kiran', 'type': 'vehicle'}, {'name': 'nandu', 'type': 'vehicle'}, {'name': 'akhil', 'type': 'vehicle'}, {'name': 'lakshmi', 'type': 'vehicle'})


# ip=[{'name':'samsung','type':'mobile'},{'name':'sony','type':'tv'},{'name':'lg','type':'tv'}]

# # print dictionaries of only type-tv
# op=list(filter(lambda x:x['type']=='tv',ip))
# print(op)     # [{'name': 'sony', 'type': 'tv'}, {'name': 'lg', 'type': 'tv'}]

from functools import reduce
li=[5,7,8,9,10]

# reduce(func,iterable,startingvalue(optional))

op=reduce(lambda x,y:x+y,li)    # op=reduce(lambda x,y:x+y,li,3)
print(op)    # 39            # 42 --> x=3 + y=5=8   x=8 + y=7

# by default x value is the first element in the list

# 1 --> x=5 and y=7
# 2 --> x=12 and y=8
# 3 --> x=20 and y=9
# 4 --> x=29 and y=10
# 5 --> x=39

# li=[1,4,7,9,6]
# # o/p: 14796
# op1=reduce(lambda x,y:x*10+y,li)
# print(op1)            # 14796

