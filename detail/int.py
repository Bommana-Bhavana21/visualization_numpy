# # class int(number=0, /..)
# # class int(string, /.. , base=10)
# # --> returns integer object constructed from integer or string and returns "0" if no args are given 

# print(int())       # 0  --> no args are given
# print(int('123'))   # 123
# print(int(123.56))  # 123

# print(int(' -12_345\n'))  # -12345

# # print(int(' -1234 5\n'))  # ValueError 
# """
# int() can parse strings:
# --> with trailing and leading spaces 
# --> underscore only b/w digits is allowed
# """
# print(int(' -1234 \n '))    # -1234

# """
# can't allow space b/w digits
# """
# # print(int(' -123 4_5\n'))   # -123 valid space b/w 3 and 4_5 ValueError
# # print(int('123-45\n_ '))  # "-" is subtraction not valid, underscore also allowed only b/w digits

# print(int('01100',base=2))   # 12

print(int('FACE',16))       # 64206
# print(int('0xface',0))     # 64206
