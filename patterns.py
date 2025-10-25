"--Left-Angled Triangle"
n=5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()

"--Left-Angled Triangle"
# for i in range(1,n+1):       # (or) for i in range(1,n):
#     for j in range(1,i+1):    #         for j in range(0,i):
#         print(j,end="")       #             print(j+1,end="")
#     print()                   #          print()

"--Square"
# for i in range(1,n+1):
#     print("*" * 5)
#     # for j in range(1,n+1):
#     # print("*",end="")
# print()

"--Inverted Number Triangle"
# for i in range(n,0,-1):
#     for j in range(i,0,-1):
#         print(j,end="")
#     print()

"--Floyd's Triangle"
# num=1
# for i in range(1,n):
#     for j in range(1,i+1):  # (i):
#         print(num,end="")
#         num+=1
#     print()

"--Character Triangle"
# for i in range(1,n+1):
#     for j in range(65,65+i):
#         print(chr(j),end="")
#     print()

"--Binary Triangle"
# for i in range(1,n+1):
#     for j in range(0,i):      # (1,i+1): --> another o/p
#         print((i+j)%2,end='')
#     print()

"--Holllow Square"
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==1 or i==n or j==1 or j==n:
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()

"-->   (or)" 
# for i in range(n):
#     if i==0 or i==n-1:
#         print("*" * 5)
#     else:
#         print("*"+" "*3+"*") # --> put + to come same o/p as above, if we put "," it takes last column some space
        
"--Right-Aligned Triangle(Opposite side)"
# for i in range(1,n+1):
#           # --> print spaces
#     for j in range(n-i):
#         print(" ",end="")
#           # --> print cols
#     for k in range(1,i+1):
#         print("*",end="")
# # print()   # -->  *   **  *** *********  --> like this come so,
#     print()  # --> use this statement here to get crct o/p

              #   (or)

# for i in range(1,n+1):
#     print(" "*(n-i) + "*" * i)   #  --> same o/p as above

"--Right-Aligned Number Triangle"
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end="")
#     for k in range(1,i+1):
#         print(k,end="")
#     print()

"--Hollow Right-Angled Triangle"
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         if i==n or j==1 or j==i:
#             print('*',end="")
#         else:
#             print(' ',end="")
#     print()

"--Right Half Diamond"
# for i in range(1,n):   
#     for j in range(1,i+1):
#         print("*",end="")
#     print()
# for i in range(n-2,0,-1):
#     for j in range(i,0,-1):
#         print("*",end="")
#     print()

                # (or)

# for i in range(1,n):
#     print("*"*i)
# for i in range(n-2,0,-1):
#     print("*"*i)

"--Pyramid"
# for i in range(1,n+1):
#     # print(" " * (n-i) + "*" * i + "*" * (i-1))
#     print(" " * (n-i) + "*" * (2*i-1))

"--Inverted Pyramid"
# for i in range(n,0,-1):
#     print(" "* (n-i) + "*" * (2*i-1))

"--Hourglass Pattern --> inverted pyramid and pyramid"
# for i in range(n,0,-1):
#     print(" " * (n-i) + "*" * (2*i-1))
# for i in range(1,n+1):
#     print(" " * (n-i) + "*" * (2*i-1))

"--Diamond Shape --> pyramid and inverted pyramid"
# for i in range(1,n+1):
#     print(" " * (n-i) + "*" * (2*i-1))
# for i in range(n,0,-1):
#     print(" " * (n-i) + "*" * (2*i-1))

#         (or)

# for i in range(1,n+1):
#     print(" " * (n-i) + "* " * i)
# for i in range(n,0,-1):
#     print(" " * (n-i) + "* " * i)

"Cross X Pattern"
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if j==i or j==n-(i-1):
#             print("*",end="")
#         else:
#             print(" ",end="")
#     print()


"--Pyramid of Numbers"
# for i in range(1,n+1):
#     # spaces
#     print(" " * (n-i),end="")
#     for j in range(1,i+1):
#         # no.'s ascending  --> 1 12 123, line by line
#         print(j,end="")
#     for j in range(i-1,0,-1):
#         # n0.'s descending --> 1  21 321, line by line beside 1 12 123 
#         print(j,end="")
#     print() # move to nxt line

"--Butterfly Pattern"
# for i in range(1,n+1):
#     print("*" * i + " " * (n-i) + " " * (n-i) + "*" * i)  # (or) (2*(n-i))
# for i in range(n,0,-1):
#     print("*" * i + " " * (2* (n-i)) + "*" * i)

"--Zig-Zag stars(W shape)"  # --> check this o/p
# for i in range(3): # i=0,1,2
#     for j in range(1,20):
#         if ((i+j)%4==0) or (i==2 and j%4==0):  # i==2  --> 3rd row
#             print("*",end=" ")
#         else:
#             print(' ',end=" ")
#     print()

# print("-------------")
 
# for i in range(3): # taking 0,1,2, if u take (1,4) gives from second row of this o/p
#     for j in range(1,20):
#         if((i+j)%4==0):
#             print(j,end='')
#         else:
#             print(" ",end='')
#     print()

"--Upper Butterfly pattern--"
# n=5
# for i in range(1,n+1):
#     print("*" * i + " " * (n-i) + " " * (n-i) + "*" * i)

"--with spaces--"
# for i in range(1,n+1):
#     print("* " * i + "  " * (n-i) + "  " * (n-i) + "* " * i)

"---A---"
# n=11
# for i in range(n):
#     for j in range(n):
#         if(j==0 and i!=0 or i==0 and j!=0 and j<n//2 or j==n//2 and i!=0 or i==n//2 and j<n//2):
#             print("* ",end="")
#         else:
#             print(" ",end=" ")
#     print()

n=11
for i in range(n):
    for j in range(n):
        if(j==0 and i!=0 and i!=n or i==0 and j!=0 and j<n//2 or j==n/2 and i!=0 and i!=n//2 and i!=n or i==n//2 and j!=n/2 or i!=n and j!=n/2):
            print("* ",end="")
        else:
            print(" ",end=" ")
    print()