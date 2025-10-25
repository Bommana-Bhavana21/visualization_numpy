from abc import ABC,abstractmethod 
class Notification(ABC):  # inheriting Abstarct Base Class  
    @abstractmethod      # declaring abstract methods using decorator
    def send(self,message):   
        pass                 # this can't be implemented
class EmailNotification(Notification):
    def send(self,message):   
        print(f"someone send you email: {message}")
class SMSNotification(Notification):
    def send(self,message):                             # using same methods with same parameters
        print(f"someone send you sms {message}")
class PushNotification(Notification):
    def send(self,message):                                 # overriding send() method
        print(message)
class WhatsappNotification(Notification):
    def send(self,message):
        print(message)

emnot=EmailNotification()      # creating object for class
emnot.send("Dear Candidate, Welcome to ----. Thanks for your interest")   # calling send() method using emnot object

smsnot=SMSNotification()
smsnot.send("Yor balance is expired")

pushnot=PushNotification()
pushnot.send("naukri has updates for you")

whatsnot=WhatsappNotification()
whatsnot.send("messages from 2 chats")