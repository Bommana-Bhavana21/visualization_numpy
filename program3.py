"With a single integer as the input, generate the following until a = x [series of numbers as shown in below examples]"
 
"""
  Output: (examples)
    1) input a = 1, then output : 1
    2) input a = 2, then output : 1
    3) input a = 3, then output : 1, 3, 5
    4) input a = 4, then output : 1, 3, 5
    5) input a = 5, then output : 1, 3, 5, 7, 9
    6) input a = 6, then output : 1, 3, 5, 7, 9
    .
    .
    7) input a = x, then output : 1, 3, 5, 7, .......
"""

x = int(input("Enter a number: "))

# if x is even → print (x-1) odds, else print x odds
count = x if x % 2 == 1 else x - 1

for i in range(1, count + 1):
    if i < count:
        print(2*i - 1, end=", ")
    else:
        print(2*i - 1)   # last number → no comma
