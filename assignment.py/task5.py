"--print all evn no.s from 40 to 20 in rev order"
# for i in range(40,19,-2):
#     print(i)
# print("---------")

"--print all odd numbers from 30 to 10 in rev order"
# for i in range(29,9,-2):
#     print(i)
# print("---------")

"--find sum of squares of all odd numbers from 1 to 20"
# sum=0
# for i in range(1,20,2):
#     sum+=i**2
# print(sum)          #1330
# print("---------")

"--find sum of all even numbers from 20 to 40"
# sum=0
# for i in range(20,41,2):
#     sum+=i
# print(sum)      #330

"--print all even numbers from 1 to 100"
# for i in range(2,101,2):
#     print(i)

"--Reverse a given string without slicing"
# str=input()
# rev=''
# for i in range(len(str)-1,-1,-1):
#     rev+=str[i]
# print(rev)

# for ch in str:
#     rev=ch+rev
# print(rev)

"--Calculate the sum of digits of a number"
# num=int(input("Enter number: "))
# s=0
# for i in range(num):
#     r=num%10
#     s=s+r
#     num=num//10
# print(s)

# s=0
# while num>0:
#     r=num%10
#     s=s+r
#     num=num//10
# print(s)

"--Count the number of words in given string"
# stnce=input("Enter sentence: ")
# word=1
# for i in stnce:
#     if i==" ":
#         word+=1
# print(word)   

"--Print all prime numbers between 1 and 50."
# for num in range(2, 51):
#     for i in range(2, num):
#         if num % i == 0:
#             break
#     else:
#         print(num)

"--Check if a string is a palindrome"
# stri=input("Enter String: ")
# rev=''
# for char in range(len(stri)-1,-1,-1):
#     rev+=stri[char]
#     print(stri[char])
# print(rev)
# if rev==stri:
#     print("Palindrome")
# else:
#     print("Not palindrome")

"--Generate Fibonacci series up to n terms."
# num = int(input("enter a number: "))
# n1, n2 = 0, 1
# print("Fibonacci Series:", n1, n2, end=" ")
# for i in range(2, num):
#     n3 = n1 + n2
#     n1 = n2
#     n2 = n3
#     print(n3, end=" ")

# print()

"--Find the maximum number in a list."
# num=[10, 5, 20, 8, 15]
# max=0
# for i in num:
#     if i>max:
#         max=i
# print(max)
# max_num=max(num)
# print(max_num)

"--Print a hollow square pattern using *."
# def hollow_square(size):
#     for i in range(size):
#         for j in range(size):
#             if i == 0 or i == size - 1 or j == 0 or j == size - 1:
#                 print("*", end=" ")
#             else:
#                 print(" ", end=" ")
#         print()
# hollow_square(5)

"--print numbers divisible by both 3 and 5 from 1 to 100"
# for i in range(1, 101):
#     if i % 15 == 0:
#         print(i)