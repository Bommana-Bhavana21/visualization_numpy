"--Reverse a string character by character."
# str="Bhavana"
# for i in range(len(str)-1,-1,-1):
#     print(str[i])

"--Count character frequency."
str="Bhavana"
# count={}
# for i in str:
#     if i in count:
#         count[i]+=1
#     else:
#         count[i]=1
# print(count)

"--Replace vowels in string."
str="Bhavanaekigohu"
# new_str=''
#vowels="aeiouAEIOU"
# for i in str:
#     if i in 'aeiouAEIOU':
#         new_str+='-'
#     else:
#         new_str+=i
# print(new_str)

"--Filter strings from list."
# lis=["hi","8","you"]
# lis1=[]
# for i in lis:
#     if len(i)>0: 
#         lis1+=i
# print(lis1)   #--> check this in google

"--Sum all even numbers from a list."
lis=[1,2,3,4,5,6,8,5,9]
# sum=0
# for i in lis:
#     if i%2==0:
#         sum+=i
# print(sum)     #20

"--Longest string in a list."
lis=["Bhavana","Sreya","Charitha","Rakshitha","Riya"]
# max=""
# for i in lis:
#     #n=len(i)
#     if len(i)>len(max):
#         max=i
# print(max)

"-- Stop printing when 13 is found in numbers 1-20"
# num=1
# while num<=20:
#     if num==13:
#         break
#     print(num)
#     num+=1

"--Print only non-vowels in a string"
str="Bhavana"
# for i in str:
     # if i not in 'aeiouAEIOU':
     #     print(i)
#     if i in 'aeiouAEIOU':
#         continue
#     print(i)

"--Stop when 'Admin' is encountered in the list of names"
list=["user","password","email","admin","staff"]
# for i in list:
#     if i=="admin":
#         break
#     print(i)

"--Take a number and print 'Even' or 'Odd' using a ternary operator."
# num=23
# print("even") if num%2==0 else print("odd")

"--Check if a number is positive, negative, or zero using nested ternary."
# num=-9
# print("positive") if num>0 else print("negative") if num<0 else print("zero")

"--Compare two numbers and print the smaller one using ternary."
# num1=7
# num2=78
# print(f"{num1} i smaller") if num1<num2 else print(f"{num2} is smaller")

"--Find the greatest of 3 numbers using nested ternary."
# num1=6
# num2=56
# num3=3
# print(f"{num1} is greater") if num1>num2 and num1>num3 else print(f"{num2} is greater") if num2>num1 and num2>num3 else print(f"{num3} is greater")

"--> Age-based categorization: 'Senior', 'Adult', 'Child'."
# age=8
# print("Senior") if age>50 else print("Adult") if age>11 else print("Child")

"--Day-type: print 'Weekend' or 'Weekday'."
# weekday=["Mon","Tue","Wed","Thurs","Fri"]
    # weekend=["Sat","Sun"]
# day_type="Sat"
# print("weekday") if day_type in weekday else print("Weekend") 

