# print("Select Operation: ")
# print("1. Add (+)\n 2. Subtract (-)\n 3. Multiply (*)\n 4. Divide (/)\n 5. Modulus(%)\n 6. Exit")
# print(int(input("Enter choice (1/2/3/4/5): ")))
# a=print(int(input("Enter first number: ")))
# b=print(int(input("Enter second number: ")))
# # c=a+b
# print(f"Reslut: {a} + {b} = {a+b}")

"""
Issues:
You used a = print(...) and b = print(...).

This stores None in a and b because print() returns None.

You are trying to perform a + b, but both are None, which causes a TypeError.

You are directly printing the choice without using it in the logic.
"""

# print("Select Operation: ")
# print("1. Add (+)\n 2. Subtract (-)\n 3. Multiply (*)\n 4. Divide (/)\n 5. Modulus(%)\n 6. Exit")
# choice=int(input("Enter choice (1/2/3/4/5): "))
# a=int(input("Enter first number: "))
# b=int(input("Enter second number: "))

# if choice==1:
#     print(f"Reslut: {a} + {b} = {a+b}")
# elif choice==2:
#     print(f"Reslut: {a} - {b} = {a-b}")
# elif choice==3:
#     print(f"Reslut: {a} * {b} = {a*b}")
# elif choice==4:
#     if b!=0:
#         print(f"Reslut: {a} / {b} = {a/b}")
#     else:
#         print("Error: Division by zero")
# elif choice==5:
#     print(f"Reslut: {a} % {b} = {a%b}")
# elif choice==6:
#     print("Exiting calculator...")
# else:
#     print("Invalid choice")

"to keep asking about choice use loops" 

while True:
    print("Select Operation: ")
    print("1. Add (+)\n 2. Subtract (-)\n 3. Multiply (*)\n 4. Divide (/)\n 5. Modulus(%)\n 6. Exit")
    choice=int(input("Enter choice (1/2/3/4/5): "))
    a=int(input("Enter first number: "))
    b=int(input("Enter second number: "))

    if choice==1:
        print(f"Reslut: {a} + {b} = {a+b}")
    elif choice==2:
        print(f"Reslut: {a} - {b} = {a-b}")
    elif choice==3:
        print(f"Reslut: {a} * {b} = {a*b}")
    elif choice==4:
        if b!=0:
            print(f"Reslut: {a} / {b} = {a/b}")
        else:
            print("Error: Division by zero")
    elif choice==5:
        print(f"Reslut: {a} % {b} = {a%b}")
    elif choice==6:
        print("Exiting calculator...")
    else:
        print("Invalid choice")