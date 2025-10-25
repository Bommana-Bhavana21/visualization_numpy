"---LOOPS---"
        #iteration or repetition

"Types of loops:" #-->TWO Types   1). FOR        2). WHILE

"-->For: "
#-->Range: decides where to start and stop, start value is inclusive and end value is exclusive

#range(10)
        #    default starts from "0"  and ends with given "value-1" ==> 10-1
       
#range(2,10)
        # starts at 2 and stops at 9
#range(1,10,2)
        #starts at 1 and stops at 9 with step of 2
#o/p: 1 3 5 7 9

# x=5
# for i in range(x):
#     x+=1
# print(x)         #10

# str="hello"
# for i in range(1,10,3):
#     str+="hi"
#     print(str)             #hellohi
#                            #hellohihi
                           #hellohihihi

"--print table"
# def table(n):
#     for i in range(1,11):
#         m=n*i
#         print(f"{n} x  {i}  = {m}")
# table(5)
# print("----------")
# table(7)

"--print table in reverse"
# def table(n):
#     for i in range(11,0,-1):   #starts at 11 and ends at 1 with step -1 i.e using for reverse 
#         m=n*i
#         print(f"{n} x  {i}  = {m}")
# table(5)
# print("----------")
# table(7)

"--sum of numbers from given range"
# sum=0
# for i in range(1,11):
#     sum+=i
#     print(sum)    # 1 3 6 10 15 21 28 36 45 55   --> line by line
#print(sum)   #55

"--sum of squares of first 10 numbers"
# sum=0
# for i in range(1,11):
#     sum+=i**2          # (or)  sum+=i*i    
# print(sum)     #385

"--from range of 1 to 21"
"if num is divisible by 3 print num fizz"
"if num is divisible by 5 print num buzz"
"if num is divisible by 3 and 5 print fizzbuzz"

# for i in range(1,21):
#     if(i%3==0):
#         print(f"{i} fizz")
#     elif(i%5==0):
#         print(f"{i} buzz")
#     elif(i%3==0 and i%5==0):
#         print(f"{i} fizzbuzz")     #at 15 we got fizz instead of fizzbuzz, so keep this statement at first
#     else:
#         print(f"{i} invalid")


# for i in range(1,21):
#     if(i%3==0 and i%5==0):
#         print(f"{i} fizzbuzz")    
#     elif(i%5==0):
#         print(f"{i} buzz")
#     elif(i%3==0):
#         print(f"{i} fizz")
#     else:
#         print(f"{i} invalid")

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

"--Calculate the sum of digits of a number"
# num = int(input())
# s = 0
# for i in range(num):         #If input is 123, it should print 1+2+3 = 6.
#                              #But your loop runs 123 times! It adds 1+2+3 once,
#                              #and then 0 120 more times — total = 6.
#     r = num % 10
#     s = s + r
#     num = num // 10
# print(s)

"""
You are using a for loop with range(num), but num is getting reduced inside the loop. So:

If num = 123, range(123) means the loop will run 123 times.

But after 3 iterations, num becomes 0, and % 10 and // 10 will keep giving 0.

So you’re adding extra zeroes unnecessarily for the remaining iterations.
"""

"--If you want to keep using for loop (not recommended here), use this:"

# num = int(input())
# s = 0
# original = num
# for i in range(len(str(original))):
#     r = num % 10
#     s = s + r
#     num = num // 10
# print(s)
# print(type(s))  #<class 'int'>

"--Count the number of words in given string"
# stnce="I am Bhavana"
# word=1
# for i in stnce:
#     if i==" ":
#         word+=1
# print(word)

"no. of spaces = no. of words-1"
"s0, words=3-1 --> spaces=2 "

# stnce = "I am Bhavana"
# word = 0
# for i in stnce:
#     if i == ' ':
#         word += 1
# print(word)


#-->you're counting spaces, not words.

"Fix to Count Words: "
#Add 1 to space count -->  add +1 to line 157 whilev printing.
"Use split(): "
# stnce = "I am Bhavana"
# words = stnce.split()
# print(len(words))  

# terinary operator
# applying loops for sequence data types
# break and continue statemnets

"--Terinary operator is similar to if-else"
                #when we want to write if-else in single line
# print("true statement")if True else print("false statement")      #true statement

# if(True):
#     print("true statement")
# else:
#     print("false statement")

# x=20 if False else 40
# print(x)    #40  

#we can use terinary operator for simple and short conditions based operations
#we can asign value to a variable based on the condition using terinary operator

#Syntax: True statement if True else False statement

# islogin=False
# print("login succesful") if islogin else print("login failed")   #login failed

# a=4
# b=5
# print("a is largest")if a>b else print("b is largest")  #b is largest

# user="admin" #(or) user="user" --> o/p: employee
# role="admin" if user=="admin" else "employee"
# print(role)   #admin       #employee

"--Break and Continue--"
# for x in range(1,10):
#     if x==5:
#         break
#     print(x)       #1 2 3 4

# for x in range(1,10):
#     if x==5:          #skip 5
#         continue
#     print(x)       

# for x in range(1,10):
#     print(x)     # 1 2 3 4 5
#     if x==5:
#         break
   
# for x in range(1,10):
#     print(x)     # 1 1 2 2 3 3 4 4 5
#     if x==5:
#         break
#     print(x)     

# for x in range(1,10):
#     print(x)     # 1 2 3 4 5 6 7 8 9
#     if x==5:
#         continue

"--Loops for strings"
# str="welcome"
# for i in range(len(str)):
#     print(str[i])          #w e l c o m e
"when going to left to right no need to write range, by default it takes 0 to n-1 or iterates from start to end"
# for x in str:
#     print(x)              #w e l c o m e

"when we want to iterate from specific index can go with range"
str="welcome"
# for i in range(3,7):
#     print(str[i])     #come

"--reverse of a string"
# print(len(str)-1)   #6
# print(str[len(str)-1])   # e  -->str[] not () to get 6th index character

# for i in range(len(str)-1,-1,-1):
#     print(str[i])    # e m o c l e w

str1="hello"

# for i in range(len(str1)-1,-1,-1):
#     print(str1[i],end="")   #olleh

"o/p: olleh without using end="". "
# str2=''
# for i in range(len(str1)-1,-1,-1):
#    str2+=str1[i]  #olleh

#     str2+=str1
#     print(str2)   #hello     --> check and debug this 
                  #hellohello
                  #hellohellohello
                  #hellohellohellohello
                  #hellohellohellohellohello


#print(str2)     #hellohellohellohellohello
       

#      print(str2)   #o
#                     #ol
#                     #oll
#                     #olle
#                     #olleh

# print(str2)      #olleh

"--Palindrome check"
# str1="manam"    
# str2=''
# for i in range(len(str1)):
#     str2+=str1[i]
# print(str2)     #manam
# if str2==str1:
#     print("Palindrome")     # palindroe
# else:
#     print("Not palindrome")

"--Sensitive even same spelling"
# str1="Manam"    
# str2=''
# for i in range(len(str1)-1,-1,-1):
#     str2+=str1[i]
# print(str2)     #manaM
# if str1==str2:
#     print("Palindrome")     
# else:
#     print("Not palindrome")  #not palindrome

lis=["so","and","are","in","we","hello","hi"]
# for ele in lis:
#     print(ele)     #so and are in we hello hi --> line by line

# for ele in range(len(lis)-1,-1,-1):
#     print(lis[ele])    #hi hello we in are and so

list1=["h","e","l","l","o"]
op=""
# for x in list1:
#     op+=f"_{x}"
# print(op)           # _h_e_l_l_o

"--> o_l_l_e_h_"
# for i in range(len(list1)-1,-1,-1):
    #op+=f"_{i}"   #_4_3_2_1_0
    #op+=f"_{list[i]}"   #_list[4]_list[3]_list[2]_list[1]_list[0]  -->gives list instead of list1
    
    #op+=f"_{list1[i]}"   #_o_l_l_e_h
    
    #op+=f"{list1[i]}_"   # o_l_l_e_h_
# print(op)

"--input something."
"o.p: _s-o_m-e_t-h_i-n_g"
# str="something"
# op=''
# for i in range(len(str)):
#     op+=f"_{str[i]}"
# print(op)    # _s_o_m_e_t_h_i_n_g

# text = "something"
# output = ""

# for i, char in enumerate(text):
#     output += char
#     if i != len(text) - 1:
#         if i % 2 == 0:
#             output += "_"
#         else:
#             output += "-"

# print("_" + output)     #_s_o-m_e-t_h-i_n-g

"--Loops for Sequence Datatpes"
# tple=("hi","hello","bye",4,5,8)
# for x in range(len(tple)-1,-1,-1):
#     print(tple[x])      #8 5 4 bye hello hi  -->line by line

set1={"hi","hello",4.7,9,11,"bye"}
# for x in set1:
#     print(x)      #random ordered

#print(hash("hi"))

#--> so for sets we dont use for loops more as it is having "hashing" 
#--> that generates unique value when run for each strings in sets 

dict={"product_name":"hp",
      "price":65000,
      "ram":"16gb",
      "color":"grey"}
# for x in dict:
     #print(x)    #product_name price ram color --> inly keys came
#     print(dict[x])   #hp 65000 16gb grey 

"--For multiple dictionaries store in tuple or list"
"-->List of dictionaries"
students = [
    {"name": "Alice", "age": 21, "grade": "A"},
    {"name": "Bob", "age": 22, "grade": "B"},
    {"name": "Charlie", "age": 20, "grade": "A"}
]

# for i in students:  #--> get each dictionary
#     print(i)       #{'name': 'Alice', 'age': 21, 'grade': 'A'}
#                    #{'name': 'Bob', 'age': 22, 'grade': 'B'}
                   #{'name': 'Charlie', 'age': 20, 'grade': 'A'}

# for i in students:     #--> got values of keys="name"
#     print(i["name"])   #Alice
#                        #Bob
#                        #Charlie

ecommerce_data = [
    {
        "order_id": "ORD1001",
        "customer_name": "Amit Sharma",
        "product": "Wireless Mouse",
        "category": "Electronics",
        "quantity": 2,
        "price": 599.00,
        "status": "Delivered"
    },
    {
        "order_id": "ORD1002",
        "customer_name": "Neha Kapoor",
        "product": "Yoga Mat",
        "category": "Fitness",
        "quantity": 1,
        "price": 999.00,
        "status": "Shipped"
    },
    {
        "order_id": "ORD1003",
        "customer_name": "Rahul Mehta",
        "product": "Bluetooth Headphones",
        "category": "Electronics",
        "quantity": 1,
        "price": 1499.00,
        "status": "Pending"
    },
    {
        "order_id": "ORD1004",
        "customer_name": "Sneha Reddy",
        "product": "Cotton T-shirt",
        "category": "Fashion",
        "quantity": 3,
        "price": 399.00,
        "status": "Delivered"
    },
    {
        "order_id": "ORD1005",
        "customer_name": "Vikram Joshi",
        "product": "Notebook Set",
        "category": "Stationery",
        "quantity": 5,
        "price": 89.00,
        "status": "Cancelled"
    }
]

"--print product info. which having status is delivered"
# for x in ecommerce_data:
#     if(x["status"]=="Delivered"):
#         print(x)

"--print product info. which having price range in b/w 250 and 1000"
# for x in ecommerce_data:
#     if(x["price"]>250 and x["price"]<1000):
#         print(x)

"---WHILE LOOP---"
        #-->iterates till condition is True or until cond. false

# while(condition):
#     print("")

bigbillionDay=True     # (or) False --> nothing prints
# while(bigbillionDay):
#     print("Offers")    #infinite times "Offers" get printed

"--for loop: " # -->we can decide from where we have to start and
                   #where we have to end and how 

"--if bbday is True print 'Offers' until 5 days"
bbday=True
# count=1    #writing seperately from where to start
# while(bbday and count<=5):  #adding condition
#     print("Offers")        #--> get printed "Offers" 5 times 
#     count+=1              #updating seperately in block of code

"--printing 1 to 20 numbers"
# x=1
# while(x<=20):
     #print(x)  #print 1 infinity times
#     print(x)   #print 1 to 20
#      x+=1     #updating x

"--trying to print even numbers b/w 1 to 20"
x=1
# while(x<=20 and x%2==0):  #--> when it checks for first condition it True but in second condition it false 
#                           #--> so whole condition is false and loop got out of it.
#     print(x)   #no output
#     x+=1    

# while(x<=20):
#     if(x%2==0):
#         print(x)
#         x+=1
#     print(x)     # "1" gets printed
"--printed even numbers from 1 to 20"
# while(x<=20):
#     if(x%2==0):
#         print(x)
#     x+=1          #--> gets even numbers printed

# x=2
# while(x<=20):
#     print(x)
#     x+=2           #--> gets even numbers printed

islogin=True
# day=1
# while(islogin and day<=30):
#     print(f"watching netflix- day {day}")   #-->gets print up to 30 then
#                                                #31 and condition wrong
#     day+=1
# print("subscription expired")    #loop goes out and prints this statemenet.

# num=123765
# while num>0:
#     r=num%10
#     print(r)
#     num=num//10

"--concatenating numbers without converting then into strings"
# num1=5
# num2=6
# print(num1+num2)   #11
# print(num1*10+num2)  #56

# num=7658567
# num1=num
# rev=0
# while num>0:
#     r=num%10
#     rev=rev*10+r
#     num=num//10
# print(rev)   #8567

# if (rev==num1):
#     print("Palindrome")   #palindrome
# else:
#     print("not palindrome")   #when rev==num--> not a palindrome,so store num in another variable

"num=123 --> o/p:1_2_3"
    #convert to string and concatenate




"--sum of digits of a individual no."
num=1235
sum=0
# while num>0:
#     r=num%10
#     sum+=r
#     num=num//10
# print(sum)     #11

# while num>0:
#     r=num%10
#     sum+=r**2
#     num=num//10
# print(sum)   #39

"--Find the length of number or count the no. of digits without string conversion"
# count=0
# while num>0:
#     r=num%10
#     count+=1
#     num=num//10
# print(count)

"--Armstrong number"
# num=153
# num1=num
# num2=num
# count=0
# arm=0
# while num>0:
#     r=num%10
#     count+=1
#     num=num//10  #here num become "0" so store again in num1
# print(count)      

# sum=0
# while num1>0:
#     r=num1%10
#     sum+=r**count
#     num1=num1//10  #here num1 becomes "0" so store in num2 to check
# print(sum) 

# if sum==num2:
#     print("Armstrong number")
# else:
#     print("Not a armstrong number")

