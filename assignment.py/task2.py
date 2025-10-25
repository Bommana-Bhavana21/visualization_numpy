'--ATM simulator--'
current_balance=eval(input("Enter balance: "))
withdrawl_amnt=eval(input("Enter withdrawl amnt: "))
if withdrawl_amnt>current_balance:
    print("Insufficient balance")
else:
    if(withdrawl_amnt%100==0):
        print("Withdrawl is suuccess")
    else:
        print("withdrawl should be multiples of 100")


user_know=input("Enter course: ")
if user_know=="FrontEnd":
    print("Become FrontEnd Developer")
elif user_know=="BackEnd":
    print("Become BackEnd Developer")
elif user_know=="DataBase":
    print("Become DataBase")
elif user_know=="FrontEnd, BackEnd, Database":      
    print("Become Full Stack Developer")
else:
    print("Go and learn skills")

