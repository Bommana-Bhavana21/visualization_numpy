"--SCOPES OF VARIABLES--"

"--local scope: only accessible inside the function where it is declared"
# def demo():
#     x=25      # x is having local scope.x
#     print(x)
# demo()       #25
# print(x)      #NameError: name 'x' is not defined

# def sample():
#     print(x)     #NameError: name 'x' is not defined
#                  #local but not declared
# sample()

"--global scope because it is declared globally, it doesn't have restrictions to any function particularly"
# x=45
# def demo1():
#     print(x)     #now run --> no error, means can access "x"

# def demo2():
#     print(x)     #no error, means can access "x"

# demo1()         #45
# demo2()         #45

"--enclosed scope"
# def func1():
#     def func2():
#         x=45       #--> we can access it only inside the func2 only but "not" out of func2 and within func1
#         print(x)    #45
#     func2()      # now no error and no o/p
#     # print(x)     #NameError: name 'x' is not defined
# func1()


"--SCOPE MODIFIERS--"
# we can also modify scopes in python using
# 1). global
# 2). nonlocal

"-->local to global"
# def sample1():
#     global x      #declaring x as global variable using "global".
#     x=10
# sample1()
# print(x)      #10
# def sample2():
#     print(x)
# sample2()      #10

"-->enclosed to local"
# def func1():
#     x=10
#     def func2():
#         nonlocal x
#         x=5
#         print(x)    #5, idi okati o/p ravali ante line 53,55,59 comment cheyali, leda anni non comment chesi vatitho kuda run cheyochu
#     func2()
#     print(x)          #5, x=10 remove chesthe -->SyntaxError: no binding for nonlocal 'x' found vasthundi
#     return x      #5
# #print(x)        #NameError: name 'x' is not defined
# #return x        #NameError: name 'x' is not defined
# func1()
# print(x)        #NameError: name 'x' is not defined

"-->enclosed to nonlocal"
# name="Bha"
# def greet():
#     #global name
#     name="vana"
#     print(f"hello, {name}")
# greet()         #hello, vana
# print(name)      #vana
# print(name)     #Bha     --> comment line 69 to get this o/p


"---ASCII VALUES--"

#x=chr(98)
#print(x)   #b

# y=ord('a')
# print(y)     #97

#98 is ascii value of b
#66 is ascii value of B

"""
lower to upper : sub
-->98-32=66
    100-32=68

upper to lower : add 
    65+32=97
    67+32=99

ord() --> gives the ascii value of character
chr() --> get the character as per ascii value
"""

# x='D'
# #checking whether input is upper case or not

# print('A'< x < 'Z')   #True
# #checking whether input is lower case or not

# print('a' < x < 'z')   #False 

"-->If we give a,z,A,Z give o/p as 'invalid' according to condition."

# ip_char='H'
# asci_value=ord(ip_char)
# if('A'< ip_char < 'Z'):
#     print("it is in uppercase")                #it is in uppercase
#     cnvrt=asci_value+32
#     print(chr(cnvrt),"converted to lowercase")    #h converted to lowercase
# elif('a'<ip_char<'z'):
#     print("It is in lowercase")
#     cnvrt=asci_value-32
#     print((chr(cnvrt),"converted to uppercase"))
# else:
#     print("invalid character")

"-->input : 'c' then the next character in upper case i.e 'D' "
"-->input : 'D' then print previous character in lowercase i.e 'f' "

# ip_char='c'
# asci_value=ord(ip_char)
# if('A'< ip_char < 'Z'):
#     print("it is in uppercase")                #it is in uppercase
#     cnvrt=asci_value+32-1
#     print(chr(cnvrt),"converted to lowercase")    #w converted to lowercase
# elif('a'<ip_char<'z'):
#     print("It is in lowercase")
#     cnvrt=asci_value-32+1
#     print((chr(cnvrt),"converted to uppercase"))
# else:
#     print("invalid character")

"-->input : 'c' then the previous character in upper case i.e 'D' "
"-->input : 'D' then print previous character in lowercase i.e 'f' "

# ip_char='H'
# asci_value=ord(ip_char)
# if('A'< ip_char < 'Z'):
#     print("it is in uppercase")                #it is in uppercase
#     cnvrt=asci_value+32-1
#     print(chr(cnvrt),"converted to lowercase")    #g converted to lowercase
# elif('a'<ip_char<'z'):
#     print("It is in lowercase")
#     cnvrt=asci_value-32-1
#     print((chr(cnvrt),"converted to uppercase"))
# else:
#     print("invalid character")

"-->input : 'c' then the next character in upper case i.e 'D' "
"-->input : 'D' then print next character in lowercase i.e 'f' "

# ip_char='H'
# asci_value=ord(ip_char)
# if('A'< ip_char < 'Z'):
#     print("it is in uppercase")                #it is in uppercase
#     cnvrt=asci_value+32+1
#     print(chr(cnvrt),"converted to lowercase")    #i converted to lowercase
# elif('a'<ip_char<'z'):
#     print("It is in lowercase")
#     cnvrt=asci_value-32+1
#     print((chr(cnvrt),"converted to uppercase"))
# else:
#     print("invalid character")

"-->input : 'c' then the previous character in upper case i.e 'D' "
"-->input : 'D' then print next character in lowercase i.e 'f' "

# ip_char='b'
# asci_value=ord(ip_char)
# if('A'< ip_char < 'Z'):
#     print("it is in uppercase")                #it is in uppercase
#     cnvrt=asci_value+32-1
#     print(chr(cnvrt),"converted to lowercase")    #C, converted to lowercase
# elif('a'<ip_char<'z'):
#     print("It is in lowercase")
#     cnvrt=asci_value-32+1
#     print((chr(cnvrt),"converted to uppercase"))
# else:
#     print("invalid character")


