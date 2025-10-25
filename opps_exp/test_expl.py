"--Variables--"
# class Person:
#     def __init__(self, name):
#         name=name   # local variable it wont assign to object/instance
#         self.name = name  # assigning value to a instance

# p = Person("John")
# # if we didn't write below line nothing prints, cause value is in object p
# print(p.name)  # so need to access using object

"-------"
# class A:
#     def showA(self):
#         print("Class A")
#         # return "Hey"     # --> now it prints "Hey" also

# class B(A):
#     def showB(self):
#         print("Class B")

# obj = B()
# # print(obj.showA)  # refers to the method itself(doesn't run it) missing () 
#                     #  so displays --> <bound method A.showA of <__main__.B object at 0x0000026D0A0CEC90>>
# obj.showA()  # Now the method is called(runs) --> o/p Class A

# print(obj.showA())  # Class A \n None  --> uncomment line 15 prints "Hey"

"--Why None printed "
# --> obj.showA() prints the "Class A" 
# --> but print(obj.showA()) tries to print the return value of showA(),
# as it doesn't return anything so it gives "None" 

"------"
# class A:
#     def display(self):
#         print("Class A")

# class B(A):
#     def display(self):
#         super().display()   # calls A's display
#         print("Class B")

# class C(B):
#     def display(self):
#         super().display()   # calls B's display, which calls A's display
#         print("Class C")

# ob = C()  # this won't do anything
# ob.display()  # o/p prints when display is called using object
"--o/p: " # --> Class A \n Class B \n Class C

"-----"
# class Base:
#        def __init__(self):
#                  self.baseVal=100
# class Intermediate(Base):
#         def __init__(self):
#                 self.inteVal=200
# class Derived(Intermediate):
#         def __init__(self):
#                  self.deriVal=300
# obj=Derived()  # --> it runs Drived.__init__()
#                # --> it only calls Derived class, but not print anything as not wrote any print statements
#                # --> as we didn't call parent class methods it only calls derived class method
#                # --> we define __init__ for every class but didn't class in child class (super())
# print(obj.deriVal)  # 300
# print(obj.baseVal)  # AttributeError: 'Derived' object has no attribute 'baseVal'


# class Base:
#     def __init__(self):
#         self.baseVal = 100

# class Intermediate(Base):
#     def __init__(self):
#         super().__init__()         # Call Base constructor
#         self.inteVal = 200

# class Derived(Intermediate):
#     def __init__(self):
#         super().__init__()         # Call Intermediate constructor
#         self.deriVal = 300
#         print("Hey Derived Class")

# obj = Derived() # Hey Derived Class 
# # --> it runs Derived.__init__(), that calls Intermediate.__init__() via super() and then calls Base.__init__() via super() 
# print(obj.baseVal)  # 100
# print(obj.inteVal)  # 200
# print(obj.deriVal)  # 300

"-------"
# class Base:
#     def __init__(self):
#         print("Base")
#         self.baseVal = 100
#         print("Base below")

# class Intermediate(Base):
#     def __init__(self):
#         print("Intermediate")
#         super().__init__()         # Call Base constructor
#         print("Middle")
#         self.inteVal = 200
#         print("Hii")

# class Derived(Intermediate):
#     def __init__(self):
#         print("Hello")
#         super().__init__()         # Call Intermediate constructor
#         self.deriVal = 300
#         print("Hey Derived Class")
# obj = Derived()    # Hello \n Intermediate \n Base \n Base below \n Middle \n Hii \n Hey Derived Class 
# print(obj.baseVal)  # 100
# print(obj.inteVal)  # 200
# print(obj.deriVal)  # 300

# class Parent:
#     name="Parent"
# class Child(Parent):
#     name="Child"
# obj=Child()
# print(obj.name)   # Child

"---------"
# class Base:
#     def __init__(self):
#         self.value=10      # initially value is 10
# class Derived(Base): 
#     def __init__(self):
#         super().__init__()   # calls base class
#         self.value=20       # but now value = 20 overrides value = 10
# d=Derived()   # calls Derived class
# print(d.value)  # 20

"------------"
# class Person:
#     def __init__(self,name):
#         self.name=name
# class Student(Person):
#     def __init__(self,name,roll):
#         super().__init__(name)
#         self.roll=roll
# s=Student("Arjun",101) # calls Student.__init__ which calls super().__init__("Arjiun") that sets self.name="Arjun"
#                        # then self.roll= roll
# # print(s.name)     # Arjun
# print(s.roll)     # roll
# print(s.name)     # Arjun

"------------------"
# class A:
#     def __init__(self,a):
#         self.t=a
#         t=a         # now t exists as a local variable
#         print(t)   # 3  --> this works, but only inside __init__
#         self.r=a
#         # print("Class A:", self.r)
#         print("Class A:", a)  # prints Class A: 3, returns to B.__init__
# class B(A):
#     def __init__(self,a,b):  
#         super().__init__(a)  # calls A.__init__(3)
#         print("Class B:", b)   # prints Class B: 2, returns to C.__init__
# class C(B):
#     def __init__(self,b,a,c):  # b=2 a=3 c=1 
#         super().__init__(a,b)  # calls B.__init__(3,2)
#         print("Class C:", c)  # prints Class C: 1
# c=C(2,3,1) # calls C.__init__(2,3,1)  

# "--o/p: " # --> Class A: 3 \n Class B: 2 \n Class C: 1

# """
# Here "self.variable=a" is not used, cause we are not storing them as attributes in objects
# we are just printing the parameters.

# self.variable is used to store the data in object, just writing variables(without self) means 
# value exist only as temporary parameter, but not stored in object
# """
# # accessing the variable using object 'c'
# "-----"
# # print(c.r)  # AttributeError: 'C' object has no attribute 'b'
# "----"
# # if we use self.variable = b then print(obj.variable) gives the value

"-----------"
class A :
    def __init__(self,val):
        self.val=val
    def show(self):
        print("A:", self.val)
class B(A):
    def show(self):
        print("B:",self.val)
class C(A):
    def show(self):
        print("C:", self.val)
class D(B,C):
    pass
d=D(50)
d.show()        # B: 50

"""
This code demonstates multiple inheritance and method resolution order(MRO) in Python

d=D(50) # Since D does not define __init__, Python follows the MRO:
    --> MRO of D is: D -> B -> C -> A -> object
    --> B has no __init__, C has no __init__
    --> so it falls back to A.__init__
    --> A.__init__ sets self.val=50

    d=show() # Python searches for show using the same MRO: D -> B -> C -> A -> Object
            --> B defines show,so it uses B's version   
"""

