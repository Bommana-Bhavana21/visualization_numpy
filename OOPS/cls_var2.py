
"---Class Variables---"
class Details:
    raise_amnt=1.05
    num_of_emp=0

    def __init__(self,first,last,pay,email): # --> now ok
        self.first=first
        self.last=last
        self.pa=pay
        self.email=email  # --> email not defined
        Details.num_of_emp+=1

    def raise_apply(self):
        # self.pa=int(self.pa*1.04)  # --> line 30
        # self.pa=int(self.pa*raise_amnt)  # --> NameError: name 'raise_amnt' is not defined
        "for class variables we need to either access them through the class itself(Details) or an instance of class "
        self.pa=int(self.pa*Details.raise_amnt)  # (or) self.raise_amnt

# obj1=Details('Bhavana','Bommana',56789,'56789@gmail.com') # --> TypeError: Details.__init__() takes 4 positional arguments but 5 were given 
# print(obj1.email)  # 56789@gmail.com

"now want another method to raise pay"
# print(obj1.pa)  # 56789
# obj1.raise_apply()
# Details.raise_apply(obj1) --> same ans like above line
# print(obj1.pa)    # 59060
"if we change self.pay name then we have keep same name for obj1.___, cause we are calling keys not params"

"now i want to change 1.04(4%) to 5%, it makes complicate as it may in many places so take variable(raise_amnt)"

# print(obj1.pa)  # 59628

"--If these are class varriables then why can't we access them from our instance"
# print(obj1.raise_amnt)  # 1.05 
# print(Details.raise_amnt)  # 1.05
"--> if we are going to access an attribute on an instance it will first check if the instance contains that attribute and "
"if it doesn't then it will see if the class or any class that it inherits from contains that attribute "
"so when we access raise_amnt from our instances here they don't actually have that attribute themselves,"
"they are accessing the classes raise_amnt attribute"

# print(obj1.__dict__) # {'first': 'Bhavana', 'last': 'Bommana', 'pa': 56789, 'email': '56789@gmail.com'}
"--> These are the values that they would return but raise_amnt is not there."

# print(Details.__dict__) # {'__module__': '__main__', 'raise_amnt': 1.05, '__init__': <function Details.__init__ at 0x0000015E2D209F80>, 'raise_apply': <function Details.raise_apply at 0x0000015E2D20A020>, '__dict__': <attribute '__dict__' of 'Details' objects>, '__weakref__': <attribute '__weakref__' of 'Details' objects>, '__doc__': None}
"--> now u can see raise_amnt and some few things "

"--Setting raise_amnt to 1.06 using 'class'."
# Details.raise_amnt=1.06
# print(obj1.raise_amnt)   # 1.06
# print(Details.raise_amnt) # 1.06

"--Setting raise_amnt to 1.06 using 'Instance'."
# obj1.raise_amnt=1.06
"when we do assignment to the raise_amnt operator here it only changes within 'obj1'."
# print(obj1.__dict__)  # {'first': 'Bhavana', 'last': 'Bommana', 'pa': 56789, 'email': '56789@gmail.com', 'raise_amnt': 1.06}
"see above o/p raise_amnt is in obj1 also now"
"now obj1 has raise_amnt within its namespace equals to 6% and it finds this within its own namespace and"
"returns the value before gng and searching the class and we didn't set that raise_amnt on Details too"
"so that still falls back to the classes value"
# print(obj1.raise_amnt)   # 1.06  # only here changed
# print(Details.raise_amnt) # 1.05

# print(obj1.num_of_emp) # --> NameError: name 'obj1' is not defined
# print(Details.num_of_emp) #0

obj1=Details('Riya','Raj',567,'fghjkAgmail.com')

# print(obj1.num_of_emp) # 1
# print(Details.num_of_emp) #1


"--Summary: "
# In this video, Corey taught as how to differentiate between a Class variable and instance variable, how they are related to each, other, and when each of them is more useful over the other.


# Class variables are variables that we set inside a class, and are shared among all instances. Corey gave a good example where the number of total employs should be the same to every employ, no matter which employee we are referring to. Therefore,


# emp_1.num_of_employ = emp_2.num_of_employ = Employee.num_of_employ


# Instance variables are variables that are different from each instance. For example, the names and the pay for each employee. They have to be different.


# Corey also shows that class variables and instance variables are closely related, and that class variables are kind of 'inherited' to the 'self' variables. To illustrate this, Corey shows an example of 'annual raise of pay'. He initially creates the class variable to show a case where annual raise is equal among all the employees. This variable of 1.04 was accessible through each instance, and also through the class itself(obiviously). That is,
# print(Employee.annual_raise)
# print(emp_1.annual_raise)
# print(emp_2.anual_rais)
# all printed out 1.04.


# However, using the ._dict__  thing, Corey shows that the intances, emp_1 and emp_2 does not contain the annual_raise value. Corey explains that if a variable is not found within an instance and programmers try to access the variable, python automatically looks in in the variable of the instance's class, and then the more classes that the instance's class inherits from.


# Furthermore, if we access the class variable through an instance and then change it, python creates the variable within the instance. We can check it by using the ._dict_ thing. Corey shows that annual_raise key was created when he manually changed the annual_raise value as 1.05 in the following way.
# emp_1.annual_raise = 1.05
# however, we know that the class variable remained the same at 1.04, when printing the class variable.
# print(Employee.annual_raise)


# ==> 1.04

"--Variables--"
# class Person:
#     def __init__(self, name):
#         name=name   # local variable it wont assign to object/instance
#         self.name = name  # assigning value to a instance

# p = Person("John")
# # if we didn't write below line nothing prints, cause value is in object p
# print(p.name)  # so need to access using object

