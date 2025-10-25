"--Add numbers without sum method--"
# def sum(*a):
#     total=0
#     for i in a:
#         total+=i
#     return total
# print(sum(20,50,40)) 

"--Mul numbers ina list--"
# def mul(*b):
#     total=1     # mul all no.s with 1 not with 0-->gives 0
#     for i in b:
#         total*=i
#     return total
# print(mul(3,4,5))

"--Reverse a String--"
# def rev_str(str):
#     return str[len(str)::-1]   (or)    str[::-1]
# print(rev_str("abcg657"))  #756gcba

"--check if the no. falls with in the given range"
# def no_range(num):
#     n=100
#     if num in range(0,n):
#         return "present"
#     else:
#         return "not present"
# print(no_range(99))          #present
# print(no_range(100))         #not present, as range takes (start,end-1)

"--count no. of upper and lower case letters--"
# def count_str(str):
#     for i in range(0,len(str)):
#         if str[i].islower():
#             return f"No. of lower case letters: {str.count(str[i])}"
#         elif str[i].isupper():
#             return f"No. of upper case letters: {str.count(str[i])}"
#         else:
#             pass  #for special characters and spaces
#     return "out of range"
# print(count_str("I am Bhavana")) # No. of upper case letters: 1

#In the above, This loop goes through each index i from 0 to len(str) - 1.
#Then it accesses the character using str[i]. 
#   i	str[i]	islower()	isupper()	What happens?
#   0	'I'	      ❌        	✅	     Returns: "No. of upper case letters: 1" (and exits!)

#So as soon as it finds the first uppercase or lowercase letter, it returns immediately and stops the loop.

"""Why this is a problem:
        The return inside the loop causes the function to exit on the first match.
        You're using .count(str[i]), which only counts how many times that specific letter appears — 
        not how many total lowercase or uppercase letters exist.

        i = 0, str[i] = 'I' → it's uppercase → str.count('I') is 1 → returns immediately
        It never checks the rest of the string.
"""

# def count_str(str):
#     for i in range(0,len(str)):
#         if str[i].islower():
#             print(f"No. of lower case letters: {str.count(str[i])}")
#         elif str[i].isupper():
#             print(f"No. of upper case letters: {str.count(str[i])}")
#         else:
#             pass  #for special characters and spaces
#     print("out of range")
# print(count_str("I am Bhavana")) 

"""Output for above code
        No. of upper case letters: 1
        No. of upper case letters: 1
        No. of lower case letters: 4
        No. of lower case letters: 1
        No. of upper case letters: 1
        No. of lower case letters: 1
        No. of lower case letters: 4
        No. of lower case letters: 1
        No. of lower case letters: 4
        No. of lower case letters: 1
        No. of lower case letters: 4
        out of range    
        None
"""

# def count_str(str):
#     for i in range(0,len(str)):
#         lower=0
#         upper=0
#         if str[i].islower():
#             lower+=1
#             print(f"No. of lower case letters: {lower}")
#         elif str[i].isupper():
#             upper+=1
#             print(f"No. of upper case letters: {upper}")
#         else:
#             pass  #for special characters and spaces
#     print("out of range")
# print(count_str("I am Bhavana")) 

"""
    No. of upper case letters: 1
    No. of upper case letters: 1
    No. of lower case letters: 1
    No. of lower case letters: 1
    No. of upper case letters: 1
    No. of lower case letters: 1
    No. of lower case letters: 1
    No. of lower case letters: 1
    No. of lower case letters: 1
    No. of lower case letters: 1
    No. of lower case letters: 1
    out of range
    None
"""

# def count_str(str):
#     lower=0
#     upper=0
#     for i in range(0,len(str)):
#         if str[i].islower():
#             lower+=1
           
#         elif str[i].isupper():
#             upper+=1
            
#         else:
#             pass  #for special characters and spaces
#     print(f"No. of lower case letters: {lower}")
#     print(f"No. of upper case letters: {upper}")
    
# print(count_str("I am Bhavana"))   #No. of lower case letters: 8
                                   #No. of upper case letters: 2
                                   #None


# def count_case_letters(s):
#     lower=0
#     upper=0
#     for c in s:
#         if c.islower():
#             lower+=1
#         elif c.isupper():
#             upper+=1
#         else:
#             print("Special")                           # (or)  pass  -->   #No. of lower case letters 8
#                                                                            #No. of upper case letters 2
#     print(f"No. of lower case letters {lower}")
#     print(f"No. of upper case letters {upper}")
#     #print("Special")             --> with pass statement in else:        # No. of lower case letters 8
#                                                                           # No. of upper case letters 2
#                                                                           # Special


# count_case_letters("I am Bhavana")                  #Special    as print("Special") is in for loop it get prints first before lower and upper
#                                                     #Special
#                                                     #No. of lower case letters 8
#                                                     #No. of upper case letters 2

"--Return a New List with Distinct Elements from a List"
#list=[1,2,3,4,5,4,3,6,5]
# set=set(list)
#print(set)             (or)           print(list(set(list)))      #{1, 2, 3, 4, 5, 6} as set
# list1=list(set)
# print(list1)     #TypeError: 'list' object is not callable

"-->Using set(): Fastest but doesn't preserve order:"
# def get_unique_list(lst):
#     return list(set(lst))

# print(get_unique_list([1, 2, 2, 3, 4, 4, 5]))
# # Output (order not guaranteed): [1, 2, 3, 4, 5]

"-->Using a loop to preserve order"
# def distinct_list(lis):
#         lis1=[]
#         for i in range(len(lis)):
#                 #if lis[i]==lis[i+1]:    -->    #It assumes that duplicate elements are side-by-side (like 4, 4), 
#                                             #which is not true for [1, 2, 3, 4, 6, 4, 3, 2].Also, doing lis[i+1] will raise an IndexError 
#                                             # on the last element (i = len(lis) - 1), since lis[i+1] is out of range.
#                 if i in lis1:
#                         break
#                 else:
#                         #print(lis[i])    # 1 2 3 4 6 4 3 2 --> each number in new line

#                         lis1.append(lis[i])  # 1 2 3 4 6  --> each number in new line
#         return lis1
# distinct_list([1,2,3,4,6,4,3,2])

# def unique_list(l):
#     unique=[]
#     for i in range(len(l)):
#         if i not in unique:
#             unique.append(l[i])
#        #return unique     #[2]
#     return unique
# print(unique_list([2,3,5,7,9,1,2,3,5,9]))    #[2,3,9,1,2,3,5]


