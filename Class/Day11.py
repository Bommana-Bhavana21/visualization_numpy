"---Recursion--"

"---Recursion---"

# x=[1,2,3,[4,5,6,[1,2,3,[1,2,3]]],[5,6,7]]
# def nestedSum(x):
#     sum=0
#     for i in x:
#         if isinstance(i,list):
#             sum+=nestedSum(i)   # using recursion           
#         else:
#             sum+=i
#     return sum
# print(nestedSum(x))     # 51

"--Packing and Unpacking--"
# x=1,2,3     # packed as tuple
# print(x)  # (1,2,3)

# x=[1,2,3]
# print(x)   # [1,2,3]

# x={1,2,3}
# print(x)  # {1,2,3}

"--Unpacking: purpose --> Merging lists and dictionaries and swapping values "

colours=['Grey','Red','Purple','Pink','Orange']

# x,y,z=colours   # ValueError: too many values to unpack (expected 3)
"We have 5 elements in the list so need 5 mems to distribute or unpack"
# x,y,z,a,b=colours
# print(x)   # Grey
# print(y)   # Red
# print(z)   # Purple
# print(a)   # Pink
# print(b)   # Orange

"I need 1 element in x and 3 elements in y and 1 elemrnt in z"
# x,*y,z=colours
# print(x)   # Grey
# print(y)   # ['Red', 'Purple', 'Pink']  , repacked as list
# print(z)   # Orange

"Whatever the packed one it repacked as list only"
colours=('Grey','Red','Purple','Pink','Orange')   # tuple

# x,y,*z=colours
# print(x)   # Grey
# print(y)   # Red
# print(z)   # ['Purple', 'Pink', 'Orange']

colours={'Grey','Red','Purple','Pink','Orange'}   # set 

# *x,y=colours
# print(x)   # ['Red', 'Orange', 'Pink', 'Purple']
# print(y)   # Grey

"-->Unpacking dictionaries: Merging dictionaries"

dict1={'name':'harish','city':'hyd','role':'developer'}
dict2={'gender':'male','country':'india'}

# op={**dict1,**dict2}

# print(op)   # {'name': 'harish', 'city': 'hyd', 'role': 'developer', 'gender': 'male', 'country': 'india'}

"Unpacking Strings: "
# str1='cat'
# a,b,c=str1
# print(a)     # c
# print(b)     # a
# print(c)     # t

"-->Swapping values"

# a,b=1,2
# a,b=b,a  # unpacking values and packing b=2 in a and a=1 in b
# print(a, b)  # 2 1

fruits="apple","banana","cherry"
print(fruits)   # ('apple', 'banana', 'cherry')

x,y,z=fruits
print(x)   # apple
print(y)   # banana
print(z)   # cherry

num=[1,2,3,4,5]
print(num)  # [1, 2, 3, 4, 5]

a,*b,c=num
print(a)   # 1
print(b)   # [2, 3, 4]
print(c)   # 5

x,y=10,20
x,y=y,x
print(x)   # 20
print(y)   # 10

marks=[95,88,76,67,89,92]
topper,*others,last_student=marks
print(topper)    # 95
print(others)    # [88, 76, 67, 89]
print(last_student)   # 92