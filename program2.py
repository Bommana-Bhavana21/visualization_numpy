"With a single integer as the input, generate the following until a = x [series of numbers as shown in below examples]"

"""
  Output: (examples)
    1) input a = 1, then output : 1
    2) input a = 2, then output : 1, 3
    3) input a = 3, then output : 1, 3, 5
    4) input a = 4, then output : 1, 3, 5, 7
    .
    .
    5) input a = x, then output : 1, 3, 5, 7, .......
"""


x=int(input("Enter x: "))
if x==0:
    print("Invalid input")
else:
    for i in range(1,x+1):
            print(2*i-1,end=", " if i<x else "\n")   # when it comes to last no. cursor goes to newline instead of comma

for i in range(1,x+1):
        if i<x:
            print(2*i-1,end=", ")
        else:
            print(2*i-1)    # print last no. instead of "\n" if it is last no.