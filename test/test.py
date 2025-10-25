"Write a python program to find the length of a string without using len()"
"Write a python program to convert a decimal number to binary"
"write a python program to find the sum of all elements in a list"

# msg=input("Enter a string: ")
# c=0
# for i in msg:
#     c=c+1
# print("Length of a string is: ",c)

# num=789
# ld=0
# while num>0:
#     rem=num%10
#     ld=ld*10+rem
#     num=num//10
# print(ld)

# n=24
# bin_num=bin(n)
# print(bin_num)

# seq=[45,67,89]
# sum=0
# for i in seq:
#     sum=sum+i
# print(sum)

"Write a python program to reverse a list"
"Write a python program to count the number of words in a string"

# arr=[2,4,"hey",8.0]
# rev=[]
# for i in range(len(arr)-1,-1,-1):
#     rev.append(arr[i])
# print(rev)

# s=input("Enter a string: ")
# c=0
# for i in s.split():
#     c=c+1
# print(f"Number of words in string is: {c}")


# str1="aaabbaabbcc"
# lis=list(str1)
# print(lis)
# res=[]
# c=0
# for i in lis:
#     # if i in lis:
#         res.append(i)
#         c=c+1
# # s=str(res)
# print(f"{s}{c}")    


# c=0
# str2=""
# for i in range(len(str1)):
#     if str1[i] in str2:
#         c=c+1
# print(c)

str1="aaabbaabbcc"
# c=0
# for i in range(len(str1)):
#     for j in range(len(str1)):
#         if str1[i]==str1[j]:
#             c=c+1
# print(c)
    # print(str1[i])
# c=0
# for i in range(len(str1)):
#     if str1[i] in str1:
#         c=c+1
#     print(str1[i],c)

for i in range(len(str1)):
    c=str1.count(str1[i])
    print(str1[i],c, end=" ")
    
