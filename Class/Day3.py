"---Identity---"
# --->is and is not

"-->is"  #--> checks both values and id's.
# a=67
# b=67
# print(a is b) #True --> a and b has same values and also same id's.

#--> check in command prompt to get correct (id) answer.
# x=1250
# y=1250
# print(x is y) #False  -->x and y has same values but they are out of id range.

"--Equalsto--" #--> checks only both has same values.
# x=1250
# y=1250
# print(x==y)  #True

"-->is not"  #--> opposite to is.

# x=56
# y=56
# print(x is not y) #False

# a=1250
# b=1250
# print(a is not b) #True

# x=125
# y=145
# print(x is not y) #True


"---MEMBERSHIP---"
#--> in and not in

#str="hello"
#print('o' in 'hello') #True

tup=(1,3,5,6,"i")
#print(5 in tup)  #True
#print(7 in tup) #False
#print('i' not in tup) #False


"---Conditional statements---"
    #statements which executes based on a specific condition
    
    #these can be used for decision making purpose
    #we have multiple types in conditional statements:

"-->1. Simple-if: "
        #statements will executes whenever condition is true only.

# if(True):
#     print("welcome") #welcome
#     print("something") #something
#     print("fishy") #fishy

# if(not True):
#     print("welcome") 
#     print("something") 
#     print("fishy")       # nothing executes, only when true executes.

# if(False):
#     print("welcome") 
#     print("something") 
#     print("fishy")    #nothing executes.
        
a=10
b=16
# if(a+b==25):
#     print("Hello")
# if(a+b<=30):
#     print("Hii")  #Hii
# if(a+b>=20):
#     print("Hey")  #Hey

"to check contact no.s are there then call."

surya_contact=True
thonvi_contact=True
nani_contact=False
ajith_contact=False
sam_contact=True

# if(True):   # all printed wrong approach
#     print("call to surya")
#     print("call to thonvi")
#     print("call to nani")
#     print("call to ajith")
#     print("call to sam")

# if(surya_contact):    # (or)   surya_contact==True                      
#     print("call to surya") #this printed                                        
# if(thonvi_contact):    # (or)   thonvi_contact==True                             
#     print("call to thonvi") #this printed                                       
# if(nani_contact):      # (or)    nani_contact==False
#     print("call to nani")                                                       
# if(ajith_contact):     # (or)    ajith_contact==False
#     print("call to ajith")                                                      
# if(sam_contact):       # (or)    sam_contact==True    
#     print("call to sam")  #this printed                                        

"-->2. IF-ELSE: "
        #whenever we want to execute one more statement as a alternative if true statement doesn't executes,
        #for running false statement, we can use else.

# if surya_contact:
#     print("call to surya")
# else:
#     print("call to jyothika")

a=67

                        #--> any no. with "& 1", if it gets 0 then even, else odd.
#        8 4 2 1
#       ---------
# 0 -->  0 0 0 0   &   0 0 0 1  = 0 0 0 0
# 1-->   0 0 0 1   &   0 0 0 1  = 0 0 0 1
# 2-->   0 0 1 0   &   0 0 0 1  = 0 0 0 0
# 3-->   0 0 1 1   &   0 0 0 1  = 0 0 0 1
# 4-->   0 1 0 0   &   0 0 0 1  = 0 0 0 0
# 5-->   0 1 0 1   &   0 0 0 1  = 0 0 0 1
# 6-->   0 1 1 0   &   0 0 0 1  = 0 0 0 0
# 7-->   0 1 1 1   &   0 0 0 1  = 0 0 0 1
# 8-->   1 0 0 0   &   0 0 0 1  = 0 0 0 0
# 9-->   1 0 0 1   &   0 0 0 1  = 0 0 0 1
# 10-->  1 0 1 0   &   0 0 0 1  = 0 0 0 0

                        #--> from above all even no.s got result as "0" and odd no.'s got reslut as "1", that's the logic.

# if a&1==0:
#     print("Even")
# else:
#     print("odd")


"-->in opeartor"

num=1256
cnvrt=str(num)
# print(cnvrt[-1])

seq=[0,2,4,6,8]    #even no.'s
# if cnvrt[-1] in seq:
#     print("even")
# else:
#     print("odd")      #odd, cause num is string but seq is no.'s.

"--> odd, cause num is string but seq is no.'s. "
#now convert num to string again    

# if int(cnvrt[-1]) in seq:
#     print("even")    #even
# else:
#     print("odd")   


#or covert seq in to str
# if cnvrt[-1] in str(seq):
#     print("even")     #even
# else:
#     print("odd")

#-->taking even no.s as a string.
# seq="02468"
# if cnvrt[-1] in seq:
#     print("even")   #even
# else:
#     print("odd")

"-->reverse a no. by converting into string"

# num=123456
# s=str(num)
"--> using slicing"
# print(s[::-1])   # 654321
"--> for loop"
# rev=''
# for i in s:
#     rev=i+rev     # rev+=i   o/p: 123456
#                 # i is single char here so it works in this way  "1"  "21"  "321" ...  "654321"
# print(int(rev))     # 654321
"--> for loop with range"
# for i in range(len(s)):
#     rev=s[i]+rev   # here s[i] is (index 0 = 1) so, "1"  "21" "321" ... "654321"
# print(int(rev))


"--> try with while: "
# i=len(s)-1   # i starts from "0"
# while(i>=0):    # checking upto "0" cause index starts from "0"
#     rev+=s[i]      # rev=s[i]+rev  o/p: 123456
#                 # here s[i] is (index 5 = 6) so, it came "6"  "65"  "654" ... "654321"
#     i-=1        # decrease "1" if not no o/p came 
# print(int(rev))        # 654321

"---Biwise not(~)"
        #consider 8 bits

                     #          8 4 2 1
                     #         ---------
                     # |0|0|0|0|0|1|0|1|   =5
                     #          8 4 2 1
                     #         ---------
                     # |0|0|0|0|1|0|1|0|  = -6

"-->3. NESTED IF: "
                #if inside if

# if(condition):
#     if(condition):
#         print()
#     else:
#         print()
# else:
#     print()

# is_login=True
# login_role="user"

# if(is_login):
#     if(login_role=="user"):
#         print("welcome to user")
#     else:
#         print("invalid user")
# else:
#     print("please login")


# num=-25

# num = num*(-1)   # changing -ve to +ve no. (or) +ve to -ve.
# print(num)    # 25

# print(abs(num))  # 25

# if(num>0):
#     if(num%2==0):
#         print("num is even")
#     else:
#         print("num is odd")
# else:
#     print("negative num")


is_login=True
#user_role=input()

# if(is_login):
#     if(user_role=="customer"):
#         print("access customer app")
#     if(user_role=="deliver_boy"):
#         print("access delivery boy app") #input given delivery_boy
#     if(user_role=="rest_owner"):      # but also flow of control goes to this line, even above 
                                        # if statement is true
#                                       # but not print anything if it is false.
#         print("access rest owner app")
# else:
#     print("please login")  


# if(is_login):
#     if(user_role=="customer"):
#         print("access customer app")
#     elif(user_role=="deliver_boy"):
#         print("access delivery boy app") #input given delivery_boy
#     elif(user_role=="rest_owner"):      # in this it won't go to next statement as we wrote "elif",
#                                         # means either this correct go print, else go to another, so won't
                                          #  check another condition.
#         print("access rest owner app")
# else:
#     print("please login")  


"""1. rank<10000 ---> JNTUA 
2. 10000<rank<25000 ---> Mallareddy
3. 25000<rank<50000 ---> vignan
4. rank>50000 ---> local college
5. fail ---> go and join in b.com/b.sc"""

# rank=15250
# if(rank<10000):
#     print("JNTUA")
# if(rank<25000):
#     print("Mallareddy")  # Mallareddy
# if(rank<50000):                      #---> both answers came cause if statement has no else and it checks 
#                                       #    every if's and if true result came for other if's also.
#     print("vignan")    #vignan
# if(rank>50000):
#     print("local college")
# if(rank==0):
#     print("please join degree")

rank=15250
# if(rank<10000):
#     print("JNTUA")
# if(rank>10000 and rank<25000):
#     print("Mallareddy")               # #Mallareddy 
# if(rank>25000 and rank<50000):                          
#     print("vignan")    
# if(rank>50000):
#     print("local college")
# if(rank==0):
#     print("please join degree")


# rank=0
# if(rank!=0):      # if we didn't put this "JNTUA" will be printed.
#         if(rank<10000):
#                 print("JNTUA")
#         elif(rank<25000):
#                 print("Mallareddy")  # Mallareddy
#         elif(rank<50000):                      
#                 print("vignan")    
#         elif(rank>50000):
#                 print("local college")
# else:
#     print("please join degree")

# marks=int(input("Enter marks: "))
# if marks<0 or marks>100:           #--> if we put "and" instead of "or", it never goes to "Invalid marks" cause no no. is below "0" and > 100 at same time. 
#     print("Invalid marks")
# elif marks>80:
#     print("Grade A")    # Grade A if marks > 80, if we put "and" instead of "or" in "if" stat.
# elif marks<=80 and marks>70:
#     print("Grade B")    # Grade B if marks > 70, if we put "and" instead of "or" in "if" stat.
# elif marks<=70 and marks>60: 
#     print("Grade C")    # Grade C if marks > 60, if we put "and" instead of "or" in "if" stat.
# elif marks<=60 and marks>45:
#     print("Grade D")    # Grade D if marks > 45, if we put "and" instead of "or" in "if" stat.
# elif marks<=45 and marks>35:
#     print("Grade E")    # Grade E if marks > 35, if we put "and" instead of "or" in "if" stat.
# else: 
#     print("Fail")       # fail if marks = <35 , if we put "and" instead of "or" in "if" stat.


'--ATM simulator--'
# current_balance=eval(input("Enter balance: "))
# withdrawl_amnt=eval(input("Enter withdrawl amnt: "))
# if withdrawl_amnt>current_balance:
#     print("Insufficient balance")
# else:
#     if(withdrawl_amnt%100==0):
#         print("Withdrawl is suuccess")
#     else:
#         print("withdrawl should be multiples of 100")


"---FUNCTIONS---"
            #is a reusable block of code it performs specific task when it is called.
            #function starts with def(definition) then followed by function_name, paranthesis"()" and semi-colon ":" 
            #then block of code with indentation. 
            #function call.
"""-->code reuse
   --->time
   --->spcae
   --->redability"""
# def coffee_machine():
#     print("Boiled milk")
#     print("Add sugar")
#     print("Add coffee")
#     print("Mix")
#     print("--------------")
# coffee_machine()
# coffee_machine()


# def func():
#     print("hi")
#     return "hello"
# func()             # hi   , as we didn't print the function call, return wont get.
# # print(func())    # hi hello

# def sample():
#     print("hi")
# #     return       # also give --> hi None
# print(sample())    #hi
                   #None, because we print the function call but didnt give any value

"--RETURN--"
        #-->is used to return something from the function definition
        #-->by default function will return "None" if we dont return any value

"-->Note:"      
#-->always no. of args and params should be equal
#def demo(x,y,z):
#       print(x,y,z)
#demo(1,2,3)

"--User defined non-parameter function--"
# def add():
#     a=10
#     b=30
#     print(a+b)
# add()  #40
# add()    #--> how many times we call it answer won't change, cause non-parametric.


"---User define parameter function---"
#-->Parameters: ntg but variables that are given in function name
#-->Arguments: ntg but values that are given in function call

# def add(a,b):      #--> now if want to add many numbers like 20,199 etc. we need to add many parameters, time is consuming. see line "346".
#     print(a+b)
# add(10,30) #40
# add(40,60) #100

"--Default parameter--"
# 250+(0.18*250)
# def billing(price,gst=0.18):     #gst is default parameter
#     total_price=price+gst*price
#     return total_price
# print(billing(125))      #147.5
# print(billing(250))     #295.0
# print(billing(250,0.28))   #320.0     --> when we give arguments, param is replaced by given args.

"---Arbitary Arguments---"
                #--> when we dont know the exact arguments 
                #--> output as "tuple"

# def add(*num):     #--> "*" arbitary arguments
#     print(sum(num))
# add(10,30,60,96)  #196
# add(50,65,34,36,79,50,38,24) #376

# def cart(*c):
#     print(c)
# cart("clothes","shoes","earrings","makeup","chains","chcolates","perfumes")

"-->Output as collection in arbitary arguments displays as tuple"
# def add(*a):
#     print(a)   # printing the given values without any operation 
#                # output displays as "tuple".
# add(34,67,56,89,45,23,5)   #(34,67,56,89,45,23,5)

# def details(name,id):
#     print(name)
#     print(id)
# details("Bhavana",6)  # Bhavana 
                        # 6     as we print in two lines


"---Positional Arguments---"
# def details(name,id):
#     print(name)
#     print(id)
# details(6,"Bhavana")   # 6
                       # Bhavana   as we gave "6" first in function call it prints "6" only then Bhavana
                       #these are called "positional arguments"
                       #prints as we gave in function call.
                       # If this is in java it gives error as data type differs.


"---Keyword Arguments---"
                  #--> when we dont know the exact sequence or order of params to pass args.
# def details(name,id):
#     print(name)
#     print(id)
# details(id=6,name="Bhavana")  # Bhavana
                              # 6

# def bahubali(hero,heroine,villian):
#     print(f"hero: {hero},heroine: {heroine},villian: {villian}")
# bahubali(heroine="Anushka",villian="Rana",hero="Prabhas")         #-->hero: Prabhas,heroine: Anushka,villian: Rana

"--- ** keyword Arguments---"  #--> Arbitary Keyword Arguments (** Kwargs)
                            #--> when we dont know how many args and dont know exact keywords to pass like hero="Prabhas"
                            #--> we use "**kwargs"

# def bahubali(**cast):
#     print(cast)
# bahubali(hero="Prabahs",
#          heroine="Anushka",
#          villian="Rana",
#          support_role="Satyaraj",
#          hero_mother="Ramyakrishna")    #-->output as dict, {'hero': 'Prabahs', 'heroine': 'Anushka', 'villian': 'Rana',
                                        #   'support_role': 'Satyaraj', 'hero_mother': 'Ramyakrishna'}

# def details(name,id,gender,age, ....): #--> now I had to add all parameters, time consuming.
#     print(name)
#     print(id)
# details(name="Bhavana",id=6,phone=34567892,age=21,gender="F",place="Knl") 

# def details(**kwargs): #--> so used "**kwargs" we can use any variable and have to print that variable only 
#     print(kwargs)
# details(name="Bhavana",id=6,phone=34567892,age=21,gender="F",place="Knl")  #ans is displayed as dictionary, in same given order.


# def details(**B): 
#     print(B)
# details(name="Bhavana",id=6,phone=34567892,age=21,gender="F",place="Knl")

# def details(**a): 
#     print(a["gender"])   # as output is displayed as dict, we can access "values" using "keys".
# details(name="Bhavana",id=6,phone=34567892,age=21,gender="F",place="Knl")  #F

"---Return---"

# def details(name,id):
#     return name,id
# details("Bhavana",6)   # no output

# def details(name,id):
#     return name,id
# print(details("Bhavana",6))  # ('Bhavana',6)

# def greatest_num(a,b,c):
#     if(a>b and a>c):
#         print(a)
#     elif b>a and b>c:
#         print(b)
#     else:
#         print(c)
# greatest_num(10,35,2)   # 35

# def even_odd(a):
#     if a%2==0:
#         return "even"
#     else:
#         return "odd"
#print(even_odd(35))   # odd

"--Add numbers without sum method--"
# def sum(*a):
#     total=0
#     for i in a:
#         total+=i
#     return total
# print(sum(20,50,40)) 

"--LAMBDA FUNCTION--"
"--rules to be follow for lambda:"
# 1). Use "lambda" keyword
# 2). no need of function name and def keyword and paranthesis"()"
# 3). lambda function definition should be written in single line only
# 4). here no need of using return keyword
# 5). by default lambda function can return value itself

"--> Anonymous Function:"
        # a function without name
        # so in lambda we will use that anonymous function only

"# normal func"
# def sample():
#     return "hello"
# sample()     #--> nothing come    if we write print(sample())  --> hello

"#lambda func"
lambda:"hello"   #--> nothing prints
                #--> i want to resue so store it in a variable
op=lambda:"hello"
# print(op)     #--> <function <lambda> at 0x00000137417804A0> --> got function definiton to get function lo vunna value
# print(op())   #--> use '()' to call a function --> hello

# op=lambda:print("hi, welcome")    #--> nothing prints
# print(op())   #hi, welcome
#               #None

# op=lambda:"hi, welcome"
# print(op())    #hi, welcome

"--Addition in LAMBDA--"
# def add(x,y):
#     return x+y
# print(add(4,3))   #7

"-->taking 2 params and performing addition and returning the same without return keyword"
# add=lambda x,y : x+y  
# print(add(4,3))    #7

"--HIGHER-ORDER FUNCTION--"
"--Returning another functions using return keyword: " 
def func1():
    return func2()
def func2():
    return
    
#func1() is returning another function i.e func2()
#func1 can be take another func as a parameter also

#like this, if ant function can take another function as a parameter or
#return functions as result, then that function can be called as a higher-order function.

"--Callback Function--"
# def sample(x):
#     print(x)
# sample(sample(9))   #9
                    #None

#sample(sample())
#whenever we pass a function as a argument into the another function,
#then that passing function can be called as a "callback function". 

"--Note: "
        #-->these two "higher order" and "callback" functions can comes under the category of "first-class" function.


# def add():
#     return add2()  # (or)  add2(x,y)
# def add2(x,y):
#     return x+y
# print(add2(4,3))   #7


"--First-class Func.--"
# A programming lang. is said to have first-class functions if it treats functions as first-class citizens.

"--First-Class Citizen (Programming): "
# A first-class citizen (sometimes called first-class objects) in a prog. lang. is an entity which supports all the operations 
# generally available to other entities. These operations typically include being passed as an argument,
# returned from a function, and assigned to a avariable.


# def square(x):
#     return x*x
# f=square(5)
# a=square      # --> remove () also not only args in (), cause () means for execuing the func, here just we are assigning function to a variable.
# print(square)   # <function square at 0x000001D634858FE0>  --> these will change every time we run
# print(a)        # <function square at 0x000001D634858FE0>  --> but get same as above only, both change but same 
# print(f)        # 25
# print(a(5))     # 25  --> can also give args to variable of a func.


"---> same in java script"
# function square(x){
#     return x*x
# }
# var a = square(5)
# console.log(square)    # o/p: line 584 to 586
# console.log(a)         # 25

"--Higher-Order Func."

"Ex: "
"--> MAP func."
# --> this function takes array and function as arguments and it returns each value of the array 
# --> through the provided func. and then returns a new array of those results

# def square(x):
#     return x*x

# def my_map(func,arg_list):
#      result=[]
#      for i in arg_list:
#         result.append(func(i))  # --> if we don't write "func" here,it won't go to "square" function
#                                 # --> it just loops here and gives the same list as result
#      return result
# sq=my_map(square,[1,2,3,4,5])  # --> dont put () after square, cause it executes the function,
                                 # --> but we want function until each element is appeneded.

# sq=my_map(square(),[1,2,3,4,5]) # --> TypeError: square() missing 1 required positional argument: 'x'

# print(sq)   # [1, 4, 9, 16, 25]
       
