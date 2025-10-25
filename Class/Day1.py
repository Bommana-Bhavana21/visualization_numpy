quali="B.Tech"
name="Riya"
age="21"
city="Bengaluru"
# print(f"{name} is {age} years old. Her qualification is {quali}. She is from {city}.")


# str="bha"
# s1=str+"vana"
# print(s1) # bhavana
# print(s1[2]) # a
# s1[2]="b" #can't change to specific index --> TypeError
# print(s1) # can't go to this line until above line is get corrected as python has "interpreter".

# a=89
# a=a+89
# print(a) // 178
"""------LIST------"""
#x=["hi","hello","python","java","html"]
#x[3]="javascript"
#print(x)
#x[4]="css"
#print(x)

# x=[10,22,3,14,15,6,7]
# x[3]=x[3]+2 #adding 2 to x[3] and assigning to same x[3]
# print(x) #[10,22,3,16,15,6,7]  14+2=16

# a=[3,5,"hi",]  # list   --> no errror came even "," is there beside "a"
# a[2]=a[2]+"4"  # TypeError--> if a[2]+4
# print(a)       # [3, 5, 'hi4']

# b=(4.0,"ok",)    # tuple
# print(b)      # (4.0, 'ok')

# res=[]
# for i in x:
#     res.append(i+2)
# print(res)          # [12, 24, 5, 18, 17, 8, 9]

# y=["a","b","c",[2,3,4],5,6,7]
#print(y[3][1])  #y[3]=[2,3,4]-->[1]=3

# y=['a','b','c',['aei']]
# res=[]
# for i in y:
#     if isinstance(i,str):    # single character
#         if i in "aeiouAEIOU":
#             res.append(i)
#     elif isinstance(i,list):  # inner list
#         for ch in "".join(i):
#             if ch in 'aeiouAEIOU':
#                 res.append(ch)
# print(res)                          # ['a', 'a', 'e', 'i']

y=['a','b','c',['aeib'],1,2,3,[4,5]]
res=[]
# for i in y:
#     if isinstance(i,str):    # single character
#         if i in "aeiouAEIOU":
#             res.append(i)
#     elif isinstance(i,list):  # inner list
#         for j in i:
#             if isinstance(j,str):    # if string inside list
#                 # res.append(j)   # ['a','aeib']
#                 for ch in j:    # iterate 
#                     if ch in 'aeiouAEIOU':
#                         res.append(ch)
# print(res)                      # ['a', 'a', 'e', 'i']

# for i in y:
#     if isinstance(i,int):
#         res.append(i)
#     elif isinstance(i,list):
#         for j in i:
#             if isinstance(j,int):
#                 res.append(j)
# print(res)                      # [1, 2, 3, 4, 5]

# sum=0
# for i in y:
#     if isinstance(i,int):
#         sum+=i
#         # res.append(sum)
#     elif isinstance(i,list):
#         for j in i:
#             if isinstance(j,int):
#                 sum+=j
# print(sum)                  # 15
# res.append(sum)     # sum added to new list
# print(res)                  # [15]

sum=0
subset_sum=[]
vowel='aeiouAEIOU'
# for i in y:
#     if isinstance(i,str):
#         if i in vowel:
#             res.append(i)
#     elif isinstance(i,list):
#         # for j in "".join(i):
#         #     if j in vowel:
#         #         res.append(j)
#         sub_sum=0
#         for j in i:
#             if isinstance(j,str):
#                 for ch in j:
#                     if ch in vowel:
#                        res.append(ch)
#             else:
#                 sub_sum+=j
#         if sub_sum!=0:     # if u don't write this get, [0, 9] so
#             subset_sum.append(sub_sum)              
#         # res.append(subset_sum)        # [0,9]
#     elif isinstance(i,int): 
#         sum+=i          
# res.append(sum) 
# res.append(subset_sum)
# print(res)             # ['a', 'a', 'e', 'i', 6, [9]]


# for i in y:
#     if isinstance(i,str):
#         if i in vowel:
#             if i not in res:
#                 res.append(i)
#     elif isinstance(i,list):
#         sub_sum=0
#         for j in i:
#             if isinstance(j,str):
#                 # if j in vowel:       # for list like this ['a','b','e']
#                 #     if j not in unique:
#                 #         res.append(j)

#                 for ch in j: 
#                     if ch in vowel and ch not in res:
#                         res.append(ch)
#             else:
#                 sub_sum+=j
#         if sub_sum!=0:
#             # subset_sum.append(sub_sum)
#             res.append([sub_sum])    #  ['a', 'e', 'i', [9], 6]  # adding sun as list directly in []
#     elif isinstance(i,int):
#         sum+=i
# res.append(sum)
# # res.append(subset_sum)
# print(res)                # ['a', 'e', 'i', 6, [9]]
        

#z=[1,2,3]
#op=z+[5] #adding list of "5" to the list "z".
#print(op)  #[1,2,3,5]
#op=z+[5,"hey",7.4] 
#print(op) 

"-----TUPLE------"
# tp=("mon","tue","wed","thurs")
# print(tp[2]) #wed
# print(tp[-3]) #tue
# print(len(tp)) #4

# # tp=tp+("fri","sat")
# # print(tp)      # ('mon', 'tue', 'wed', 'thurs', 'fri', 'sat')

# new_tp=tp+("fri","sat") #adding tuple to existing tuple.
# print(new_tp)      # ('mon', 'tue', 'wed', 'thurs', 'fri', 'sat')

# tp2=("tyuj","dfg",2)
# tp3 = tp2 + 3,       # it takes 3 as int
# print(tp3)  # error, takes 3 as int, int can't be added to tuple
# t=5,      # single value with coma(,) without () also considered as tuple
# tp3=tp2+t
# print(tp3)    # ('tyuj', 'dfg', 2, 5)

# tp3=tp2+(2) #TypeError --> need comma(,)
# tp3=tp3+(1,) #if we take one value in tuple it cant give output, bc it doesn't take as tuple.
# print(tp3)  # ('tyuj', 'dfg', 2, 5, 1)


# tp1=(1,2,3,"hi","hello","some",[1,2,3],(4,5,6))  # or  ,{1,4}
# print(tp1)    # (1, 2, 3, 'hi', 'hello', 'some', [1, 2, 3], (4, 5, 6))

#tp1[1]=4
#print(tp1) #can't change to specific index

# tp1[6]=5   # tuple lo vunevi change cheyalemu 
# print(tp1)  # TypeError: 'tuple' object does not support item assignment

# tp1[6][1]=5     # tuple lo vunna list lo vi change cheyochu
# print(tp1)   # (1, 2, 3, 'hi', 'hello', 'some', [1, 5, 3], (4, 5, 6))

# tp1[8][1]=6    # as sets are unoredered, can't change with index specify
# print(tp1)    # TypeError: 'set' object does not support item assignment

"-----SETS-----"
"""Unordered collection of unique elements and mutable
denotes with {}
set lo individual elements anni immutable
we can't the change the specific value as no order follow so no index
we can add or remove elements(Mutable)."""

#set={1,2,3,4,5,3,4,5}
#print(set) #{1,2,3,4,5} -->ignore duplicates and give only unique values.

# set1={"hi","js","css","html"}
#print(set1) #{'hi','css','js','html'} --> not in order 
#print(set1[3]) #error

# s={1,2,5,7,8}
# print(s) # for no.s almost same order.

#set2=set1+{"1",5}
#print(set2) #TypeError: unsupported operator.

# set={"1",5}
# s2=s+set
# print(s2)   # TypeError: unsupported operand type(s) for +: 'set' and 'set'

#set1.add(6) #added this at first index
#print(set1) #{6,'html','css','hi','js'}

# set1.add("ha")
# print(set1)     # added to set1 at any index

#set1.remove("hi")
#print(set1) #{6,'js','html','css'}

"----FROZENSET-----"
"""Immutable
can't add and remove elements"""

# fset=frozenset([3,5,7,3,8]) #give as the list
# print(fset)    # frozenset({8, 3, 5, 7}) --> returns unique elements
# fset[1]=2        # TypeError: 'frozenset' object does not support item assignment

# fset=list(fset)  # converting to list
# fset[1]=2      # changing index 1 
# print(fset)    # [8, 2, 5, 7]  --> printed as list
# print(frozenset(fset))   #  frozenset({8, 2, 5, 7}) --> converted list to frozenset

#fset.add(9) #Error -->can't add
#fset.remove(5) #Error--> can't remove

# fset1=frozenset((6,6,8,4,)) #give as the tuple
# print(fset1) #({8,4,6}) 

# fset2=frozenset({5,2,8,1}) #gave as the set
# print(fset2)    # frozenset({8, 1, 2, 5})

# x=5
# x="bha"
# print(x)  # bha
# op=x+"vana"
# print(op)   # bhavana


# z = 3 + 4j
# print(f"Original complex number: {z}, id: {id(z)}")
# print(z.real)   # 3.0
# print(z.imag)   # 4.0

# Attempting to modify the real part (this won't work directly)
# z.real = 5  # This will raise an AttributeError

# Instead, create a new complex number
# new_z = complex(z.real + 1, z.imag)
# print(f"Modified complex number: {new_z}, id: {id(new_z)}")
# print(f"Original complex number (unchanged): {z}, id: {id(z)}")


# Or, use arithmetic operations (which create new objects)
# z2 = z * 2
#
# print(f"New complex number (multiplied by 2): {z2}, id: {id(z2)}")
# print(f"Original complex number (unchanged): {z}, id: {id(z)}")

# z3=6J   # J or j refer to imag part
# print(z3)       # 6j   as samll j
# print(int(z3.imag))  # 6 converts to int
# print(z3.real)  # 0.0  --> takes "0" as defaults

# z4=complex(5,2)
# print(z4)   # (5+2j)
# z5=complex(9,)   # here imag is "0"
# print(z5)       # (9+0j)

# print(abs(z4))  # 5.385164807134504  sqrt(5^2 + 2^2) = 25+4 = sqrt(29) = 5.... 
# print(abs(z5))   # 9.0                    (9^2+0^2) =  81+0 = sqrt(81) = 9.0

# z6= -4+5j
# print(z6)       # (-4+5j)
# print(z6.real)  # -4.0
# print(z6.imag)  # 5.0
# print(abs(z6))   # 6.4031242374328485

# z7=complex(-5)
# print(z7)       # (-5+0j)
# print(abs(z7))   # 5.0

# z8=complex(0,-7)
# print(z8)       # -7j
# print(abs(z8))   # 7.0

# z9=complex(3,-5)
# print(z9)       # (3-5j)
# print(abs(z9))   # 5.830951894845301

"to find angle in radians --> cmath module and phase()"
# import cmath
# z10=1 + 7J
# print(cmath.phase(z10))   # 1.4288992721907328

"Adding first index and last index of a list"
#list=[1,2,3,6,87,96,56]
#list1=list[0]+list[-1]
#print(list1)

#lst=[1,2,3,4]
#n=len(lst)
#print(lst[0]+lst[n-1]) #5

#n=len(lst)-1
#print(lst[0]+lst[n]) #5

#lst=lst+[10,20,30]
#print(lst[0]+lst[-1])

lst=[1,2,3,4,5,6,7,8,9]
#op=lst[2:5] #[3,4,5] -->lst[2]=3   range 2 t0 5-1=4 -->lst[4]=5
#op=lst[0:5] #[1,2,3,4,5]
#op=lst[:5] #[1,2,3,4,5]
#op=lst[5:8] #[6,7,8]
#op=lst[5:] #[6,7,8,9]
#op=lst[5:-1] #[6,7,8]  -->n-1= -1-1=-2  lst[-2]=8
#print(op)

#op=lst[1:8:3]  #[2,5,8]     ---> [start:stop:step]
#op=lst[len(lst): :-1]  #to print in different ways -->[9,8,7,6,5,4,3,2,1]
#op=lst[5:2:-1] #[6,5,4]

"To get first half of the list"
# ans=len(lst)//2;  print(ans)  # 4 
#op=lst[0:ans] #[1,2,3,4]   --> list[0:4]
#op=lst[ans:] #[5,6,7,8,9]    --> list[4:]
#op=lst[ans:len(lst)] #[5,6,7,8,9]
#print(op) 
"Take first two elements and last two elements and make them as a another single list"
# n=len(lst)-2; print(n)  # 7
# ans=lst[:2]+lst[n:] #[1,2,8,9]
# print(ans)

# op=lst[:2]+lst[-2:]
# print(op)  #[1,2,8,9]


"---DICTIONARY---"

#dic={property1,property2,property3,---}
#dict={key1:value1,key2:value2,key3:value3}

"""
dictionaries won't allow key duplicates and takes latest value
"""
dict={"a":"one","a":"two"}
# print(dict)             #{'a': 'two'}

bike_info={"bike_name":"Pulsar",
           "price":95000,
           "colors":["red","black","blue"],
           "model":["Ns-150","rs-200","220f","150-dts"]}
# print(bike_info)
 #how to add one more property in existing dictionary

' --> bike_info["key"]=value'
# bike_info["ABS"]=True  #adding ABS property in to the existing dictionary
# bike_info["price"]=100000 #changing the price value(updating)
# print(bike_info)
#print(bike_info["model"]) #accessing specific value through keys. -->['Ns-150', 'rs-200', '220f', '150-dts']
#print(bike_info["model"][2]) #220f -->accessing specific index value in values using index.

# define a dictionary with student info.
# 1.name, 2.gender, 3.age, 4.skills, 5.highestqualification, 6.address

#creating dict from scratch.
# stud_info={} #creating empty dict.  --> if set({})  then <class 'set'>
# print(type(stud_info))   # <class 'dict'>
# #adding values through keys in dict.
# stud_info["name"]="Bhavana"
# stud_info["gender"]="Female"
# stud_info["age"]=22
# stud_info["skills"]=["HTML","CSS","JAVA"]
# stud_info["highquali"]="B.Tech"
# stud_info["address"]={"d-no.":'4-134',"street":'Kothapet',"village":"vaddemanu","city":"Kurnool","pincode":518432}

# stud_info["name"]="B. Bhavana"
# #adding values to skills
# stud_info["skills"]=stud_info["skills"]+["Python"]
# # deleting the gender property from the dict.
# del stud_info["gender"]
# print(stud_info)
# print(type(stud_info["address"]))   # <class 'dict'>  --> if we keep that in set() then it is set type




