"""--Create a class Car with attributes brand, model, and year.

Create an object of the class.

Print the details using a method display_info().--"""

# class Car:
#     def __init__(self,brand,model,year):
#         self.brand=brand
#         self.model=model
#         self.year=year
#     def display_info(self):
#         print(self.brand)   # Kia
#         print(self.model)   # G3
#         print(self.year)    # 2021
# obj=Car("Kia","G3",2021)  
# obj.display_info()

"""---
Create a class Rectangle that:

Takes length and width as parameters.

Has methods to calculate area and perimeter.

Create multiple objects and print their results.
---"""

# class Rectangle:
#     def __init__(self,length,width):
#         self.length=length
#         self.width=width
#     def area(self):
#         # print("area of rectangle is: ",self.length * self.width)
#         return self.length*self.width
#     def perimeter(self):
#         # print("Perimeter of recatngle is: ",2*(self.length+self.width))
#         return 2*(self.length+self.width)
# obj1=Rectangle(15,5)
# # obj1.area()  # 75
# # obj1.perimeter() # 40

# obj2=Rectangle(4,5)
# # obj2.area()  # 20
# # obj2.perimeter() # 18

# print(f"Rectangle1 -> Area: {obj1.area()}, Perimeter: {obj1.perimeter()}")  # Rectangle1 -> Area: 75, Perimeter: 40
# print(f"Rectangle2 -> Area: {obj2.area()}, Perimeter: {obj2.perimeter()}")  # Rectangle2 -> Area: 20, Perimeter: 18


"""
---Create a class Student:

Store college_name as a class variable.

Store name and roll_number as instance variables.

Create 3 student objects and print their details.---
"""

# class Student:
#     college_name="abc"
#     def __init__(self,name,roll_no):
#         self.na=name
#         self.r_no=roll_no
#     def details(self):
#         print(f"{self.na} roll_no is {self.r_no} and his college name is {self.college_name}") 
# obj1=Student("Gira",345)
# obj2=Student("Riya",567)
# obj1.details()  # Gira roll_no is 345 and his college name is abc
# obj2.details()

"--> class variables can called using classname or through an instance(self.attribute)"
"--> can use 'Student.college_name' instead of 'self.college_name' both gives same answer"
"--> 'self.college_name' first python checks if object(self) has an attribute(college_name)"
"--> if it doesn't find then it looks at class level"
"--> best practice use 'classname.attribute' (Student.college_name)"

#----------------
"""
---Create a parent class Person with attributes name and age.
Create a child class Employee that adds employee_id and salary.

Write a method to display all details.---
"""

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# class Employee(Person):
#     def __init__(self,name,age,id,salary):
#         super().__init__(name,age)
#         self.id=id
#         self.salary=salary
#     def details(self):
#         print(self.name)
#         print(self.age)
#         print(self.id)
#         print(self.salary)
# obj=Employee("Bha",21,345,45000)
# obj.details()
        
"""
---Create classes Teacher and Researcher.
Create a class Professor that inherits from both and shows combined information.---
"""        

# class Teacher:
#     def __init__(self,name,subject):
#         self.name=name
#         self.sub=subject
# class Researcher:
#     def __init__(self,depart):
#         self.dep=depart
# class Professor(Teacher,Researcher):
#     def __init__(self,name,subject,depart,branch):
#         self.branch=branch
#         # --> expl. in line 131
#         # super().__init__(name,subject,depart)  # TypeError: Teacher.__init__() takes 3 positional arguments but 4 were given
#         # super().__init__(name,subject) # AttributeError: 'Professor' object has no attribute 'dep'
#         # super().__init__(depart)  # TypeError: Teacher.__init__() missing 1 required positional argument: 'subject'
#         Teacher.__init__(self,name,subject)  # why write self also, see in line 136
#         Researcher.__init__(self,depart)
#     def display(self):
#         print(f"Teacher name is {self.name} and teaches is {self.sub}")
#         print(f"Researcher works in {self.dep} and Professor in {self.branch}")
# obj=Professor("Nikki","Python","ECS","CSE")
# obj.display()  # Teacher name is Nikki and teaches is Python \n Researcher works in ECS and Professor in CSE
        
"--> In multiple Inheritance using super() will not call both parents,cause python follows 'MRO'"
"--> it first calls Teacher as it has 2 args it will takethem, but it won't go to call Resaercher if we use super()"
"--> we have to call Reasearcher explicitily"
"--> so call using class directly"

"--> why give self also while calling teacher and researcher constructors"
"--> in super() the self will be automatically passes or handled by Python behind the scenes"
"--> so we only provide the extra args except self"
"--> super().__init__(name,age) internally treated as ParentClass.__init__(self,name,age)"

"--> when calling parentclass directly as class_name.__init__() Python can't bind 'self' automatically"
"--> so have to pass explicitly, otherwise Python thinks as regular method, not a bound method"
"--> super() is designed to handle method resolution and binding automatically."
"--> Directly calling ParentClass.__init__() skips that mechanism, so you must handle self manually."


"""
---Method Overloading (using default arguments)
Problem:
Create a class Calculator with a method add():

If one argument is passed, add it to 0.
If two arguments are passed, return their sum.
If three arguments are passed, return their sum.---
"""

class Calculator:
    def add(self,a=5):
        self.a=a
        return a+0
    def add(self,b,c=10):
        self.b=b
        self.c=c
        return b+c
obj=Calculator()
print(obj.add(7))
print(obj.add(4,9))

