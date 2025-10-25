"--Print even numbers up to N"
# n=int(input("Enter: "))
# num=2
# while num<=n:
#     print(num)
#     num+=2

# for i in range(1,n+1):
#     if i%2==0:
#         print(i)

"--Generate first n Fibonacci numbers"

"--Check if a number is palindrome"
# num=int(input("Enter: "))
# rev=0
# while num>0:
#     r=num%10
#     rev=rev*10+r
#     num=num//10
# print(rev)

"--Find GCD of two numbers"

"--Count digits in a number"
# n=int(input("Enter: "))

# print(len(str(n)))

# c=0
# while n>0:
#     #c+=1    # --> Here also same o/p
#     # r=n%10
#     c+=1    
#     n=n//10
#     # c+=1   # --> Here also sam o/p
# print(c)    

"--Check Armstrong number"
# num=153
# num1=num
# # count=len(str(num))
# # print(count)
# sum=0
# while num>0:
#     r=num%10
#     # sum+=r**count
#     num=num//10
# print(sum)
# if sum==num1:
#     print("Armstrong Number")
# else:
#     print("Not a Armstrong number")

"--Print multiplication table"

# n=int(input("Enter: "))
i=1
# while n>0:
#     print(n,"x",i,"=",n*i)
#     i+=1
#     if i==11:
#         break

"""
Your code has two issues:

The loop condition while n > 0 is unnecessary because n doesn't change, so the loop will never end on its own (except for the break).

The logic can be simplified using a for loop or a fixed range for i (1 to 10).
"""

# while i<=10:
#     print(n,"x",i,"=",n*i)
#     i+=1

"--Sum of even digits in a number"
# n=int(input("Enter: "))   #6754
# sum=0
# while n>0:
#     r=n%10
#     if r%2==0:
#         sum+=r
#     n=n//10
# print(sum)      # 6+4= 10

"--Find smallest divisor greater than 1"


"--Keep asking input until 'exit' is entered"
# ip=input("Enter: ")
# while ip!='exit':
#     print(ip)
#     ip=input("Enter: ") 

"""
        #--> ip=input("Enter: ") 
This line asks the user for new input again each time the loop runs.
It updates the value of "ip" so that the while loop can check it again.
If we didn't include this line, the loop would keep printing the same value forever (infinite loop), 
because "ip" would never change.
"""

"--Factorial of a number"
# n=int(input("Enter: "))

# def Fact(n):
#       if n<0:
#             print("Factorial doesn't exist")
#       elif n==0:
#             print("1")
#       else:
#             m=1
#             while n>0:
#                 m=m*n
#                 n=n-1
#             print(m)     # 120
#         # print(m)     # 120
# Fact(5)