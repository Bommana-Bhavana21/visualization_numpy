"--Print multiplication of 5 table"
# n=5
# for i in range(1,11):
#     # print(n, "*", i, "=", n*i)
#     print(f"{n} * {i} = {n*i}")

"--print all prime numbers b/w 10 to 50 using for loop"
n=50
# lis=[]
# for x in range(10,n+1):
#     for i in range(2,x):
#         if x%i==0:
#             break
#     else:
#         lis.append(x)
# print(lis)      # [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

# op=[x for x in range(10,n+1) if all(x%i!=0 for i in range(2,int(x**0.5)+1))]
# print(op)       # [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

"--Count the number of vowels in the given string"
# str="BhAvana"
# vowels='aeiou'
# c=0
# for i in str:
#     if i in 'aeiouAEIOU': # (or)  if i.lower() in vowels:
#         c+=1
# print(c)   # 3

"--"