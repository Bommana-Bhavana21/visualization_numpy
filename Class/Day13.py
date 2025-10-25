"---Exception Handling---"

"--> compiletime: "
# code won't compiles completely, due to mistake in syntax.
# compilation will stops

"--> runtime: "
# errors which occurs after compilation and during runtime, before displaying the o/p
# this will occurs due to some wrong i/p's and wrong logic

# if True
#    print("hello")
# here this code never comile due to syntax issue, this can be considered as compilerime error
 

# x=4
# y='harish'
# sum=x+y
# print(sum)    #  TypeError: unsupported operand type(s) for +: 'int' and 'str'
# this code will throw error after compilation and before performing operation and displaying the o/p.
# this can be considered as a runtime error

# try:
#     x=4
#     y=5     # y='hi'
#     print(x+y)   # 9 
# except:
#     print('some error')     # some error


"--Custom Exceptions: ---"

# try:
#     age=int(input("Enter age: "))
#     if age<18:                      # if 18 as i/p --> ntg prints
#         raise ValueError('Childrens are not allowed')   # if below 18 then --> Childrens are not allowed
#     elif(age>40):
#         raise ValueError('uncles are not allowed')  # uncles are not allowed --> if >40
# except ValueError as e:
#     print(e)

# class userValidateError(Exception):
#     pass
# class myError

# user={'name':'Bhavana','password':'Bhasushe@2002'}
# try:
#     ip1=input('enter username: ')
#     ip2=input('enter password: ')
#     if(ip1 not in user.values()):
#         raise userValidateError('Invalid credentials')
#     else:
#         print('login successful')
# except userValidateError as e:
#     print(e)
