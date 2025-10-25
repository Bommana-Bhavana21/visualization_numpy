"--Prblm solving"
    #-->It is a way of providing solution to a task using coding.
#Steps to solve any problem:
#--> 1. Identify the prblm
#-->2. Plan step by step to solve the prblm
#-->3. Provide solution to each step using programming
#-->4. Test the solution with diff. inputs

"--To check a number is even or not"
# num=567
# if num%2==0:
#     print("Even")
# else:
#     print("Not Even")

"check this"
# if num&1==0:
#     print("Even")
# else:
#     print("odd")

"--Print all factors of a number and all factors in to a list"
    #-->Factor is number which divides another number completely leaving remainder 0
# num=int(input("Enter: "))
# lis=[]
# for i in range(1,num+1):    #range from 1 to num+1, not from 0 
#     if num%i==0:
#         print(i)
#         lis+=[i]  #(or) lis.append(i)
# print(lis)

"--Write a program to check whether a number is perfect or not"
    #--> Perfect numbers: If the sum of all factors

# num=int(input("Enter: "))
# sum=0
# for i in range(1,num):
#     if num%i==0:
#         print(i)
#         sum+=i
# print(f"sum is {sum}")
# if num==sum:
#     print("Perfect number")
# else:
#     print("Not perfect")

"--Prime number" 
" --> if it is greater than 1 and it has no divisors other than 1 and itself"
# num=int(input("Enter: "))
# count=0
# for i in range(1,num+1):
#     if num%i==0:
#         count+=1
#         print(f"{num} count is: {count}")
# if count==2:
#     print("Prime number")
# else:
#     print("Not prime")

"--> Another way "
# num=12
# isPrime=True
# for i in range(2,num):
#     if num%i==0:
#         isPrime=False
#         break
# if isPrime:
#     print("num is Prime")
# else:
#     print("num is not Prime")     # num is not Prime

"--Perfect Square: A number is called perfect square, if the square root of that number is an integer"
# import math
# num=int(input("Enter: "))
# # sq=num**(1/2)     #num**1/2 = 40.5 so, keep () for 1/2.
# sq=math.isqrt(num)
# print(type(sq))     # float
# if sq==int(sq):    #--> comparing sq with sq after converting to int
#     print('perfect square')
# else:
#     print('not perfect')   
"--ANother approach"
# sq=int(num**0.5)
# if sq*sq==num:
#     print("Perfect Square")
# else:
#     print("Not Perfect square")

"--Wrong o/p come"
# ty_sq=type(sq)
# print(ty_sq)
# if ty_sq==int:
#     print("Perfect Square")
# else:
#     print("Not Perfect Square")

"--Neon number: 81=9*9--> 8+1=9, take a number and square it and add the digits, the sum of digits== taken number"
# num=int(input("Enter: "))
# sum=0
# sq=num**2
# print(sq)
# while sq>0:
#     r=sq%10
#     sum+=r
#     sq=sq//10
# print(sum)
# if num==sum:
#     print("Neon number")
# else:
#     print("Not neon number")

"--Sunny number: a number where immediately succeding(number + 1) is a perfect square"
"--> 15+1=16 --> 4*4=16"
# # num=int(input("Enter: "))+1

# num=int(input("Enter: "))
# num1=num+1
# print(num1)
# sq=num1**(1/2)
# print(sq)
# if num1**(0.5)==int(sq):

# # if sq==int(sq):
#     print(f"{num} is a Sunny number")
# else:
#     print(f"{num} is Not a Sunny number")


"check this"
# x=[1,2,3,[4,5,6,[1,2,3,[1,2,3]]],[5,6,7]]
# def nestedSum(x):
#     sum=0
#     for i in x:
#         if isinstance(i,list):
#             # sum+=nestedSum(i)   # using recursion
            
#         #     sum+=i
#         # else:
#             for j in i:
#                 if isinstance(j,list):
#                     for k in j:
#                         sum+=k
#                 else:
#                     sum+=j    
#         else:
#             sum+=i
#     return sum
# print(nestedSum(x))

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