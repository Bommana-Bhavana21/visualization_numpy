"--OOPS--" # Object oriented programming system is a paradigm it contains data and manipulate data.
"--> Programming: " # set commands
# 1. POPS  --> Procedural Oriented Programming System
# 2. FOPS  --> Functional Oriented Programming System 
# 3. OOPS  --> Object Oriented Programming System

# POPS and FOPS are not that suitable for complex level projects
# They only focus on how to use data and perform operations/computations on it but not how to secure it

"--> POPS"
        # --> creates sub procedures and process the code
        # --> it will uses pure functions i.e., RECURSIVE, MAP AND FILTER

"--> OOPS"
        # --> was introduced by "ALAN KAY" in 1966 for simulation programming
        # --> it was developed and widely adopted in C++
        # and then in JAVA, PYTHON, JS, C, PHP
#--> Python will supports all "3 types of paradigms". so we call python as a "multi paradigm" supporting lang.

"--OOPS IN PYTHON--"
# 1. here programming style will completely based on the object oriented
# 2. we may require multiple objects. so each and every different object should have reference, 
#    that can be provided by class
# 3. class is a blueprint for creating multiple objects, class is a boss for objects.
# 4. once we create object from the instance of class
# 5. object should have 2 things in it --> properties and behaviour.

"everything in this universe can be consider as a object"
# 1. human being
# 2. pen
# 3. house
# 4. car
# 5. cycle and so on...

"""
in class there will be objects, every object has properties and behaviour
behaviour is an action or task an object can do, so to do a task functions are called.
but here functions are called as "methods" as they are used in objects
"""
# --> for defining properties we have to use --> variables/ attributes 
# --> for defining behaviour                 --> methods/procedure

"--Functions: "
# --> 

"--Methods: "
# --> it has objects and parameters (self)

# a="fghjk"
# --> a is object here,cause ' ' is a string and we access it as a.method()
# print(a.upper())  # FGHJK

# l=[] # l is a object

# x=10,20,30
# print(max(x))  # 30, here max() is a function and "x is a tuple"
# print(type(x))  # <class 'tuple'>
"OOPS is widely used in "
# AI
# Expert Systems
# Client-Server Models
# Databases

"--constructor--"
# --> constructs the object/ initializes the object
# --> 2 types : 
"parametricless constructor: " # def __init__(self)
"parametric constructor: " # def __init__(self,name,age)
# --> by default constructor wiil be there when we write without __init__() and write another methods

# class Demo:
#     def meth(self):
#         print("Method")
# ob=Demo()
# ob.meth()  # Method, came even __init__() not have cause by default constructor is there.

"--> Concepts of OOPS"
# 1. class
# 2. object
# 3. Inheritance
# 4. Abstraction
# 5. Encapsulation
# 6. Polymorphism

"""
class ClassName:  --> use pascal case for class names(style of peppet) if dont, no error will come but using from earlier
        statement 1
        statement 2
        ------
        ------
        sta n-1
        sta n
"""

# class SampleClass:
#     name="Bhavana"   # attributes
#     city="Kurnool"   # attributes

# obj1=SampleClass()  # creates one object, but to use store in a  variable
# obj2=SampleClass()  # creates one more object
# print(obj1)     # <__main__.SampleClass object at 0x000001650B9BE750>
# print(obj2)     # <__main__.SampleClass object at 0x000001650B9BE790> --> diff. locations


# class Instagram:
#     name="insta"
#     source="meta"
#     invented_by="Mark Jucker Burg"
# insta1=Instagram() 
# insta2=Instagram()
# print(insta1,insta2) # <__main__.Instagram object at 0x0000015C9D75E710> <__main__.Instagram object at 0x0000015C9D75E750>
# print(insta1.name)    # insta
# print(insta2.source)   # meta
# print(Instagram().invented_by)      # Mark Jucker Burg

# insta1.name="fb"
# print(insta1.name)   # fb   --> it will in objects
# print(Instagram().name)   # insta --> but not in class


# class Application:
#     def __init__(self,name,color,category):
#         self.name=name
#         self.logo_clr=color
#         self.category=category
#     def getAppInfo(self):
#         print(f"{self.name} {self.logo_clr} {self.category}")
# instagram=Application("Instagram","Pink","Socialmedia")
# instagram.getAppInfo()
# zomato=Application("Zomato","Red","Food")
# zomato.getAppInfo()
# amazon=Application("Amazon","Brown","E-commerce")
# amazon.getAppInfo()

"""
giving args in class_name(Applicarion) cause __init__ is a constructor not a method
constructor called default
"""

# class BankAccount:
#     def __init__(acnt,name,acnt_num,ifsc,branch,balance):
#         acnt.name=name    # --> "acnt." pakkana vunnevi keys, "=" pakkana vunnevi parameters
#         acnt.num=acnt_num
#         acnt.ifsc=ifsc
#         acnt.branch=branch
#         acnt.balance=balance
#     def deposit(acnt,d_amnt):
#         acnt.balance+=d_amnt
#     def withdrawl(acnt,w_amnt):
#         acnt.balance-=w_amnt
#     def BalanceCheck(acnt):
#         print(f"{acnt.balance}")
# bhavana_acnt=BankAccount("Bhavana",546789045672,"SAMPLE06","Union",4500)
# bhavana_acnt.BalanceCheck()
# bhavana_acnt.deposit(7000)
# bhavana_acnt.BalanceCheck()
# bhavana_acnt.withdrawl(1500)
# bhavana_acnt.BalanceCheck()

"--INHERITANCE--"
# Acquiring properties(attributes and methods) from one class(parent class) to another class(child class)
                                        # (or)
# Creating new one 

# class Parent:
#     def Pmethod(self):
#         print("I am a parent class")
#     def Pmethod2(self):
#         print("I am a method from parent class")
# class Child(Parent): 
#     def Cmethod(self):
#         # super().Pmethod2()    # for accessing methods from parent class
#         # --> without super() also same o/p, accessed parent methods without super() also
#         # --> cause have diff. methods not overriding and we inherited Child(Parent)
#         # --> if we write Cmethod to "Pmethod2" then we get output as "I am a method from child class"
#         # --> now use super() to get "I am a method from parent class" \n "I am a method from child class" o/p
#         print("I am a method from child class")
# obj1=Child()
# obj1.Pmethod2()   # I am a method from parent class


# class Chiranjeevi:
#     def C_assets(self):
#         self.c_worth=100
#         print(f"chiranjeevi assets-{self.c_worth} cr")
# class Ramcharan(Chiranjeevi):
#     def R_assets(self):
#         self.r_worth=50
#         print(f"ram charana - worth {self.r_worth} cr")
#     def Total_assets(self):
#         super().C_assets()
#         total_worth=self.r_worth+self.c_worth
#         print(f"{total_worth} cr")
# rc_obj=Ramcharan()   # ram charana - worth 50 cr
# rc_obj.R_assets()    # chiranjeevi assets-100 cr
# rc_obj.C_assets()    # chiranjeevi assets-100 cr
# rc_obj.Total_assets()   # 150 cr


"---INHERITANCE---"

"--> Single Inheritance"

# class Parent:
#     print("I am okay")  # python executes class body at the time of class defined, not when objects created 
# class Child:
#     print("How are you")    
# "--o/p --> I am okay \n How are you"
# obj=Child() # --> it doesn't trigger any o/p cause there is no __init__()
"----------"
# class Parent:
#     print("I am okay")
# class Child(Parent):     # --> same o/p came, go for clear concept
#     print("How are you")   # --> I am okay \n How are you  

# obj=Child()   

"-----> Child() is a independent class, not inherited from Parent, can't access parent method's."

"-----> Child(Parent) is a derived(subclass) class, inherited from Parent, can access parent method's."

# --> to see difference use methods
"--------------"
# class Parent:
#     def __init__(self):
#         print("I am okay")
# class Child: 
#     print("How are you")

# obj=Child()   # How are you
"-------------------"
# class Parent:
#     def __init__(self):
#         print("I am okay")
# class Child(Parent): 
#     print("How are you")

# obj=Child()   # How are you \n I am okay
"--------------------"
# class Parent:
#         print("I am okay")
# class Child(Parent): 
#         print("How are you")   

# # obj = Child()
"""
ouput gives --> I am okay and How are you, even object is not created, 
cause python prints the o/p if the class has print statements
In python code inside the class(but not inside a method) runs once, when class id defined  
"""


# class Parent:
#     def __init__(self):
#         print("I am okay")

# class Child(Parent):            
#         super().__init__()      # --> super() should be called in methods- usually in __init__()
#                                 # --> shouldn't be called directly inside the class
#         print("How are you")      

# obj = Child()


# class Parent:
#     def __init__(self):
#         print("I am okay")
# class Child(Parent): 
#     def __init__(self):             # define a constructor
#         super().__init__()          # call Parent's constructor
#         print("How are you")        # Child's message

# obj=Child()   # --> I am okay \n How are you
    

"--> Accessing parent attribute to child attribute directly"
# class Parent:
#     valParent=125
# class Child(Parent):
#     valChild=250

# obj=Child()
# # obj.valParent  # -->it prints nothing as this is not method, so use print to print the variables
# print(obj.valParent)  # 125

"-->Accesing parent attributes from child method to Parent method"
# class Parent:
#     def __init__(self):
#         self.valParent=125
# class Child(Parent):
#     def __init__(self):
#         self.valChild=250

# obj=Child()
# print(obj.valParent)  #  --> AttributeError: 'Child' object has no attribute 'valParent'
                     # --> can't access variables from parent methods to child methods, use super().methodname


# class Parent:
#     def __init__(self):
#         self.valParent=125
# class Child(Parent):
#     def __init__(self):
#         super().__init__()
#         self.valChild=250

# obj=Child()
# print(obj.valParent)  # 125


# class Parent:
#     def __init__(self,pv):
#         self.valParent=pv
# class Child(Parent):    
#     def __init__(self,pv,cv):  # --> line 218 comes to 213 not to 212
#         self.valChild=cv
#         super().__init__(pv)
#         print(f"parent value is {self.valParent} and child value is {self.valChild}")

# obj=Child(111,222)  # parent value is 111 and child value is 222

"--Multilevel Inheritance"
# class Parent:
#     def __init__(self,pv):
#         self.valParent=pv
# class Child(Parent):
#     def __init__(self,pv,cv):
#         self.valChild=cv
#         super().__init__(pv)
#         print(f"parent value is {self.valParent} and child value is {self.valChild}")
# class grandChild(Child):
#     def __init__(self,gcv,pv, cv):
#         self.valGrandChild=gcv
#         super().__init__(pv, cv)
#         print(f"grandchild value is {self.valGrandChild} and child value is {self.valChild} and parent value is {self.valParent} ")
# obj=grandChild(gcv=100,cv=200,pv=250)
"--> o/p: "
# -> parent value is 250 and child value is 200
# -> grandchild value is 100 and child value is 200 and parent value is 250

"--Multiple Inheritance"
# class Parent1:
#     def __init__(self,pv1):
#         self.ValParent1=pv1
# class Parent2:
#     def __init__(self,pv2):
#         self.ValParent2=pv2
# class Child(Parent1,Parent2):
#     def __init__(self,cv,pv1,pv2):
#         self.ValChild=cv      
#         Parent1.__init__(self,pv1)    # --> calling using class names not with super() here
#         Parent2.__init__(self,pv2)    # --> after class names no nedd () 
#         super().__init__(pv1)
#     def show(self):
#         print(f"total value of child from two parents and his own values is {self.ValChild+self.ValParent1+self.ValParent2}")
# obj=Child(cv=100,pv1=200,pv2=250)
# obj.show()   # total value of child from two parents and his own values is 550

# class School:
#     def details(self,s_name,h_m):
#         self.s_name=s_name
#         self.h_m=h_m
# class sub_c(School):
#     def details(self,s_name,h_m,std_name,std_age):
#         self.std_name=std_name
#         self.std_age=std_age

#         super().details(s_name,h_m)
#         print(self.std_name)
#         print(self.std_age)
#         print(self.h_m)
#         print(self.s_name)

# obj=sub_c()
# obj.details("ABC","Riya","Nikki",21)

"--SUPER()--"
# used in method overriding
"--Method Overriding--"
# having same method and same parameters


"---ENCAPSULATION---"

# class A:
#     def __init__(self,name,marks):
#         self.name=name  # public variables
#         # self.marks=marks
#         self.__marks=marks  #private variable
#     def student_info(self):
#         return "Student name is "+self.name+" marks are "+str(self.__marks)
#     def set_marks(self,new_marks):
#         self.__marks=new_marks  # assigning new_marks param to self.__marks
# obj=A("Nikki",456)
# # print(obj.student_info())
# # print(obj.marks)  # 456
# # obj.marks=670  # changing marks value
# # print(obj.marks)  # 670

# # obj.self.__marks=560
# # print(obj.self.__marks) # AttributeError: 'A' object has no attribute '__marks'. Did you mean: 'marks'?
# # --> can't access ouside class, so use in class and subclass

# print(obj.student_info()) # Student name is Nikki marks are 456

# obj.set_marks(70)    # calling set_marks() method
# print(obj.student_info()) # Student name is Nikki marks are 70

"-->Private variables(__variable)"
# class BankAccount:
#     def __init__(self,name,Balance):
#         self.name=name
#         # name
#         self.__balance=Balance  # private variable
#     def withdrawl(self,amnt):
#         # self.amnt=amnt     # o/p came without self.variable, cause amnt is used in this method only 
#                              #  not in other methods or outside of class 
#         if(amnt>self.__balance):
#             print("Insufficient Balance")
#         else:
#             self.__balance-=amnt
#             print("Current Balance: ",self.__balance)
#         #     print(self.name)  # Nikki
#         #     print(name)  # NameError: name 'name' is not defined
    
#     def deposit(self,amnt):
#         self.__balance+=amnt
#         print("Deposit Successfull!")
#     def check_balance(self):
#         print("Your Current Balance is: ",self.__balance)

# obj=BankAccount("Nikki",45000)
# obj.check_balance()  # Your Current Balance is:  45000
# obj.withdrawl(3000)  # Current Balance:  42000
# obj.check_balance()  # Your Current Balance is:  42000
# # print(obj.name)    # Nikki
# # print(obj.name)   # NameError: name 'name' is not defined
# # print(obj.amnt) # if we don't write self.variable then it won't get access outside of class calling through object
# obj.deposit(2000)  # Deposit Successfull!
# obj.check_balance() # Your Current Balance is:  44000

# obj.__balance=300
# print(obj.__balance)  # 300

# obj.self.__balance=200  # AttributeError: 'BankAccount' object has no attribute 'self'
# print(obj.self.__balance) 

# obj.check_balance()  # Your Current Balance is:  44000


"---ABSTRACTION---"
# hiding unneccesary info. and showing neccesarty implementations to users

"--> not inherits ABC to Polygon so, we can created object for Polygon class and can implement methods also"
"--> it won't work as abstract and not has power to force any subclass to implement just workd as normal classes"
# from abc import ABC,abstractmethod # first import ABC(Abstract Base Class) from abc module

# class Polygon:  # created a class which not inherits ABC
     
#     @abstractmethod   # making this class abstract by using decorator @abstractmethod
#     def area(self):
#         pass    

#     @abstractmethod
#     def perimeter(self):
#         print("Hey")


# class Rectangle(Polygon):
#     def __init__(self,l,b):
#        self.l=l
#        self.b=b
#     def area(self):
#         print(self.l*self.b)
#     def perimeter(self):
#         print(2*(self.l+self.b))

# "--> created a object for 'Polygon' class"
# obj1=Polygon()    # no error
# obj1.area()       # no o/p  as didn't return or print anything
# # obj1.perimeter()  # Hey

# obj=Rectangle(4,7)
# obj.area()     # 28
# obj.perimeter()   # 22

"--> implementing only one method of blueprint or polygon class"

# from abc import ABC,abstractmethod  # first import ABC(Abstract Base Class) from abc module

# class Polygon(ABC):  # create a class which inherits ABC
#     # making this class abstract by using decorator @abstractmethod
#     @abstractmethod    # is a decorator, that marks method as abstract, 
#                        # meaning: the method is declared but not implemented in base class
#                        #          any subclass of that class is forced to implement, otherwise it's cannot be instantiated 

#     def area(self):   # now this methods are abstract so,
#         pass    # can't do implementation here

#     @abstractmethod
#     def perimeter(self):
#         pass

# class Rectangle(Polygon):  # creating sub class which inherits "Polygon" class
#     def __init__(self,l,b): 
#        self.l=l
#        self.b=b
#     def area(self):        # implementing abstract methods in subclass
#         print(self.l*self.b)

# "--> Polygon is abstract, can't instantiate"
# # p=Polygon()  # TypeError: Can't instantiate abstract class Polygon with abstract methods area, perimeter

# obj=Rectangle(4,7)
# obj.area()          # this gives "TypeError", subclass should contain all abstarct methods from Parent class
 
"---Concrete Method---"
# Concrete method = a regular method with an actual implementation (not marked with @abstractmethod).
# Even though Polygon is abstract (because it has abstract methods), it can still have fully implemented methods like display().
# Concrete methods in an abstract class:
# Don’t need to be redefined in child classes unless you want to override them.
# Can be directly used by all subclasses that inherit from the abstract class.
# Purpose:
# Let you define shared functionality that all subclasses will get for free.
# This avoids repeating the same method in every subclass.

"--> implementing all abstract methods in subclass"

# from abc import ABC,abstractmethod # first import ABC(Abstract Base Class) from abc module

# class Polygon(ABC):  # create a class which inherits ABC
     
#     @abstractmethod   # making this class abstract by using decorator @abstractmethod
#     def area(self):
#         pass    # can't do implementation here

#     @abstractmethod
#     def perimeter(self):
#         pass

#     #concrete method --> writing normal methods in abstract class without "@abstractmethod"
#     def display(self):   # this will be implemented using subclasses objects
#         print("This comes under Polygon")

# class Rectangle(Polygon):
#     def __init__(self,l,b):
#        self.l=l
#        self.b=b
#     def area(self):
#         print(self.l*self.b)
#     def perimeter(self):
#         print(2*(self.l+self.b))
#     def display(self):
#         print("Hello")    # overiding display method
# class Square(Polygon):
#     def __init__(self,s):
#         self.s=s
#     def area(self):
#         print(self.s*self.s)
#     def perimeter(self):
#         print(4*self.s)

# obj=Rectangle(4,7)
# obj.area()     # 28
# obj.perimeter()   # 22
# obj.display()   # Hello 

# obj1=Square(5)
# obj1.area()     # 25
# obj1.perimeter() # 20
# obj1.display()  # This comes under Polygon

"---POLYMORPHISM---"
# from Greek word --> poly=many  morph=forms
# that allows objects of different classes to be treated through a common interface.
# this means the same function or method can be called on different methods  
# and each object will respond in a way that is specific to its own

"---Method overridng---"
# allows a subclass to provide a specific implementation of a method that is already defined in it's super class
# when an object of the subclass calls the method, the subclass's method is get executed instead of the superclass

"--> Operator Overriding(overloading)"
# her operator "+" performs diff. tasks like addition, concatenation and merge of lists
# print(20+30)   # 50    
# print("bha"+"23")  # bha23   --> overrides above line
# print([1,2,3]+[4,5,6])  # [1, 2, 3, 4, 5, 6]             --> overrides above line

"--> Method Overriding"
# Method overriding is having same methods and same parameters in parent and child class
# so that when object is instantiated child class methods executed

" # Inheritance: Method Overriding must relies on Inheritance. A child class must inherit parent class to override it's methods"
" # same name and params: the methods should have same names and same params(including self) to override"
" # Customization and extension: It enables subclass to customize behaviour of inherited methods without changing parent class methods"
" # so that code promotes reusability and flexibility"
" # Super() : within the overridden method in the subclass, we can call same methods of parent class using 'super()'."
" # This is useful when you want to add functionality to the parent's method rather than completely replacing it"

"--> one method name, many forms of behaviour(Polymorphism)"
# class Vehicle:
#     def horn(self):
#         print("sounds")
# class Car(Vehicle):
#     def horn(self):   # same method and params --> overriding parent class method  
#         # pass      # only remaining methods get printed
#         print("car sounds")  # implementing it's own behaviour
# class Bike(Vehicle):
#     def horn(self):
#         print("bike sounds")
# # v=Vehicle()
# # v.horn()  # sounds

# c=Car()
# c.horn()   # car sounds

# b=Bike()
# b.horn()   # bike sounds

# # vehicles=[Vehicle(), Car(), Bike()]
# # for v in vehicles:
# #     v.horn()        # sounds \n car sounds \n bike sounds

"--Super() --> let's you extend the parent class behaviour instead of replacing it when entirely overriding"
" when  without replacing it and can add the functionality in child class"

# Key Points:
# Without super() → The parent method is completely replaced.
# With super() → The parent method runs first (or at any position you choose), and you can add extra functionality before or after it.
# This is useful for:
# Logging or debugging
# Adding extra features to inherited behavior
# Maintaining base functionality while specializing in subclasses

# class Vehicle:
#     def horn(self):
#         print("sounds")
# class Car(Vehicle):
#     def horn(self):     
#         super().horn()    # sounds
#         print("car sounds")   # car sounds
# class Bike(Vehicle):
#     def horn(self):
#         print("bike sounds")  # bike sounds
#         super().horn()          # sounds
# # v=Vehicle()
# # v.horn()  # sounds

# c=Car()
# c.horn()   # car sounds
# print("-------")
# b=Bike()
# b.horn()   # bike sounds

"-->Method Overloading"
# defining multiple methods with the same name within a class, but diff. params(no. of params or datatype of params) in langs.like java or c++
# but in Python method overloading is not supported directly due to "dynamic typing"

# class Addition:
#     def add(self,a,b):
#         print(a + b)
#     def add(self,a,b,c):
#         print(a+b+c)
# obj=Addition()
# obj.add(2,3)    # TypeError: Addition.add() missing 1 required positional argument: 'c'
" # a'c to my code o/p should be 3+2=5 by calling add() which has two args but it asking another arg also"
" # this way method overloading can't support in Python"

# so use these ways:
"--> default args"

# class Addition:
#     def add(self,a,b):
#         print(a + b)
#     def add(self,a,b,c=0):  # this overwrites first add()
#         print(a+b+c)
# obj=Addition()
# obj.add(2,3)  # 5
# obj.add(2,3,5)  # 10

"proving it by __dict__"
# print(Addition.__dict__)   # {'__module__': '__main__', 'add': <function Addition.add at 0x0000028F7E78A480>, '__dict__': <attribute '__dict__' of 'Addition' objects>, '__weakref__': <attribute '__weakref__' of 'Addition' objects>, '__doc__': None}
"# here we have seen only one add that means first add() is totally overwritten"

"--> using *args"
# class Multiply:
#     def mul(self,*args):
#         total=1;
#         for num in args:
#              total*=num
#         return total

# m=Multiply()
# print(m.mul(2,3))   # 6   --> works like mul(int,int)
# print(m.mul(4,8,3)) # 96   --> works like mul(int,int,int)
# print(m.mul(3,7,5,9))  # 945  --> works for any no. of ints
# print(m.mul("hi")) # hi
# print(m.mul("hi",3))  # hihihi

"--> Type checking with diff. behaviours"
# class Addition:    # self --> refers to the current object
#     def add(self,a,b=None,c=None): # making b and c to None type, so they are optional, if user don't provide set to None
#         op=[n for n in (a,b,c) if n is not None]
#         if all(isinstance(n, (int,float)) for n in op):
#             print(sum(op))
#         else:
#             print("Error")

# obj=Addition()
# obj.add(2) # 2
# obj.add(4,5) # 9
# obj.add(6,8,3)  # 17
# obj.add(3.4,5)   # 8.4
# obj.add(7,5,"hi") # Error
# # obj.add(2,6,4,8)  # TypeError: Addition.add() takes from 2 to 4(including self) positional arguments but 5 were given

"--> nums = [n for n in (a, b, c) if n is not None]"

# (a, b, c) → Creates a tuple with the three values.
# List comprehension → Goes through each value n in (a, b, c).
# if n is not None → Filters out any arguments that were not passed (and are still None).
# Example:
# If we call obj.add(2, 3), (a, b, c) = (2, 3, None), so nums = [2, 3].
# If we call obj.add(2), (a, b, c) = (2, None, None), so nums = [2].

"--> if all(isinstance(n, (int, float)) for n in nums):"

# isinstance(n, (int, float)) → Checks if n is either an integer or a float.
# (int, float) → Means we allow both whole numbers and decimal numbers.
# for n in nums → Loops through each number collected.
# all(...) → Returns True only if every element in nums passes the check.
# This ensures we only add numbers, not strings or other types.

"--> Notification System 📩"
# Scenario: An application sends notifications in different ways—Email, SMS, Push Notification, WhatsApp.
# Parent Class: Notification
# Child Classes: EmailNotification, SMSNotification, PushNotification, WhatsAppNotification
# Polymorphic Method: send(message) sends the notification through the respective channel.

# from abc import ABC,abstractmethod 
# class Notification(ABC):  # inheriting Abstarct Base Class
    
#     @abstractmethod
#     def send(self,message): 
#         # print("Hey")
#         pass
# class EmailNotification(Notification):
#     def send(self,message):
#         # super().send(message)
#         print(f"someone send you email: {message}")
# class SMSNotification(Notification):
#     def send(self,message):
#         print(f"someone send you sms {message}")
# class PushNotification(Notification):
#     def send(self,message):
#         print(message)
# class WhatsappNotification(Notification):
#     def send(self,message):
#         print(message)

# emnot=EmailNotification()
# emnot.send("Dear Candidate, Welcome to ----. Thanks for your interest") 

# smsnot=SMSNotification()
# smsnot.send("Yor balance is expired")

# pushnot=PushNotification()
# pushnot.send("naukri has updates for you")

# whatsnot=WhatsappNotification()
# whatsnot.send("messages from 2 chats")