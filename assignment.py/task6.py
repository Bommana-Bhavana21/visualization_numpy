"--check given number present in collection or not"
a=[10,20,30,40,50]
num=int(input("enter num: "))
if num in a:
    print("the num is collection: ")
else:
    print("the num is not a collection: ")

"--username password valid or not"
username="admin"
password="password@22"
user=input("Enter username: ")
pw=input("Enter password: ")
if user==username and pw==password:
    print("Login successful")
else:
    print("Invalid username or password")
    
"-- take a single string check that string is lowercase or not if it is lowercase print that string next character"
a=input("enter a string: ")
if a.islower():
    next_chars=''.join([chr(ord(c)+1) for c in a])
    print("next chars:",next_chars)
else:
    print("the string is lowercase")