# a=5
# if a%2==0:
#     print("Even")
# else:
#     print("Odd") 


# a=eval(input())
# if a>0:
#     print("Positive")
# elif a<0:
#     print("Negative")
# else:
#     print("Zero")

# age=int(input())
# if age>=18:
#     print("Eligible for vote")
# else:
#     print("Not eligible for vote") 


# year=int(input("Enter year: "))
# if year%4==0 and year%100!=0 or year%400==0:  (or) year%4==0 and year%400==0 or year%100!=0
#     print("Leap Year")
# else:
#     print("Not Leap Year")

# m=eval(input("Enter a number: "))
# n=eval(input("Enter another number: "))
# if m>n:
#     print(m, "is greather than" ,n)
# else:
#     print(f"{n} is greater than {n}")

# o=eval(input("Enter third number: "))
# if m>n and m>o:
#     print("m is greater than n and o")
# elif n>m and n>o:
#     print(f"{n} is greater than {m} and {o}")
# else:
#     print(o, "is greater than ",m, "and ", n)


# A=90
# B=80
# C=70
# D=60
# E="fail"
# marks=int(input("Enter marks: "))
# if marks>=A:
#     print("A")
# elif marks>=B and marks<A:
#     print("B")
# elif marks>=C and marks<B:
#     print("C")
# elif marks>=D and marks<C:
#     print("D")
# else:
#     print("E")


# num=eval(input("Enter number"))
# if num%3==0 and num%5==0:
#     print("Divisible by 3 and 5")
# elif num%3==0:
#     print("Divisible by 3")
# elif num%5==0:
#     print("Divisible by 5")
# else:
#     print("Neither")


# a=eval(input("Enter angle1: "))
# b=eval(input("Enter angle2: "))
# c=eval(input("Enter angle3: "))
# if a+b+c==180:
#     print("Valid triangle")
# else:
#     print("Invalid ")


#char=input("Enter a single character: ")
# if len(char)!=1:
#     print("Please enter single character")
# elif char.isalpha():
#     if char.lower() in 'aeiou':
#         print("Vowel")
#     else:
#         print("Consonant")
# elif char.isdigit():
#     print("Char is a digit")
# else:
#     print("Special character")


# if len(char)==1:
#     if char.isalpha():
#         if char.lower() in 'aeiou':
#             print("Vowel")
#         else:
#             print("Consonant")
#     elif char.isdigit():
#         print("Char is a digit")
#     else:
#         print("Special character")
# else:
#     print("Enter single character")

# n=eval(input())
# if n>0:
#     print(n*1)
# else:
#     print(n*-1)


# a=int(input("Enter side1: "))
# b=int(input("Enter side2: "))
# c=int(input("Enter side3: "))
# m=int(input("Enter angle1: "))
# n=int(input("Enter angle2: "))
# o=int(input("Enter angle3: "))
# if a==b==c and m==n==o==60:
#     print('Equilateral')
# elif a==b or b==c or c==a and m==n or n==o or o==m:
#     print("Isosleces")
# elif a!=b!=c and m!=n!=o:
#     print("Scalene") 
# else:
#     print("Invalid")    


# height=eval(input("Enter height: "))
# weight=eval(input("Enter weight"))
# BMI= weight/(height*height)
# if BMI < 18.5:
#     print("Underweight")
# elif BMI >= 18.5 and BMI<24.9:
#     print("Normal weight")
# elif BMI>=24.9 and BMI<29.9:
#     print("Overweight")
# else:
#     print("Obese")


# curr_balance=eval(input("Enter current balance: "))
# withdrawl_amnt=eval(input("Enter withdrawl amount: "))
# new_balance=curr_balance-withdrawl_amnt
# print(new_balance)
# if new_balance>0:
#     print('Enough')
# else:
#     print("Insufficient")




