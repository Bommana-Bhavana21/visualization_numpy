# class Details:
#     pass
# obj1=Details()
# obj2=Details()
# # print(obj1)   # <__main__.Details object at 0x000002A97118E5D0>
# # print(obj2)   # <__main__.Details object at 0x000002A97118E610>

# obj1.first="Bhavana"
# obj1.last="Bommana"
# obj1.num=567890
# obj1.email="BhavanaBommana@gmail.com"

# obj2.first="Riya"
# obj2.last="Raji"
# obj2.num=234567
# obj2.email="RiyaRaji@gmail.com"

# print(obj1.first)   # Bhavana
# print(obj2.first)   # Riya

"""
we don't get much benefit if we use classes in this way.
"""

"""
so we create "__init__" method, called "initialization"
from other languages think as a "constructor"

when we create a method it automatically recieves a instance and by convention we should call the instance as "self".
we can call whatever we want but for convention just stick to it.
after that self can pass any parameters 
"""

# class Details:
#     def __init__(self,first,last,num):
#         self.first=first   # here this is same as line 8 to 16.
#         self.last=last
#         self.num=num
#         self.email=first + last +'@gmail.com'
#     def fullname(self): # if we forget self "TypeError" is shown 
#                     # TypeError: Details.fullname() takes 0 positional arguments but 1 was given
#                   # in line 62 and 63 we didn't pass any args, but the instance here(obj1) is get passed automatically
#                   # so we have to expect that instance arg in our method, and that's why we added "self"

#         # return '{} {}'.format(obj1.first,obj1.last)  # see line 58 
# # """ we need to write every obj details so put self """

#         return '{} {}'.format(self.first,self.last) # line 66 same answers but use self


# obj1=Details('Bhavana','Bommana',50000)
# # print(obj1)   # <__main__.Details object at 0x000001FEF696E390>
# obj2=Details('Riya','Raj',6700)

# print(obj1.last)   # Bommana
# print(obj2.email)  # RiyaRaj@gmail.com

# # print('{} {}'.format(obj1.first,obj1.last))   # Bhavana Bommana,(outside class wrote) so this takes lot of time to display each person names.
# # --> so instead create a method in class

# # print(obj1.fullname)  # <bound method Details.fullname of <__main__.Details object at 0x00000225781AEE10>>
# """ put () """

# print(obj1.fullname())   # Bhavana Bommana  --> line 45

# print(obj1.fullname())   # Bhavana Bommana

# """
# we can also use "class name" to print
# """
# # print(Details.fullname()) # TypeError: Details.fullname() missing 1 required positional argument: 'self'
# ''' 
# so we need to pass arg manually, gives same o/p as line 62 and 63 but instance has to be passed
# but in above the instance is automatically created
# '''

# print(Details.fullname(obj1))  # Bhavana Bommana --> have to give the object as arg

