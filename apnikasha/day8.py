print("we are going to learn OOPs concept")

"""
class Student:
    collage_name = "CVRCE"

    def __init__(self, fname, lname, id):
        self.fname = fname
        self.lname = lname
        self.id = id

    def display_name(self):
        print("Full Name is " + self.fname + " " + self.lname)    


s1 = Student("Rajat", "Sahoo", 101)
print(s1.id)
print(s1.fname)
s1.display_name()

"""
#Create student class that takes name & marks of 3 subjects as arguments in constructor. Then create a method to print the average.
"""
class Student:
    def __init__(self, name, mark1, mark2, mark3):
        self.name = name
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3

    def average_marks(self):
        avg = (self.mark1 + self.mark2 + self.mark3)/3
        print("Name of Students is ", self.name, "Average Marks ", avg)
        
s1 = Student("Rajat", 92,93,94)
s2 = Student("Rajesh", 94,92,97)
s3 = Student("Rana", 96,98,99)       

s1.average_marks()

"""

"""
# static method And Abstraction
class Car:

    def __init__(self):
        self.clutch = False
        self.brk = False
        self.acc = False

    @staticmethod
    def collage_name():
        print("CVRCE")

    def start(self):
        self.clutch = True
        self.acc = True
        print("Car Started ...")


audi = Car()
audi.collage_name() #CVRCE
audi.start()  # Car Started ... 

"""

#Create Account class with 2 attributes - balance & account no.
class Account:

    def __init__(self, balance, account_no):
        self.balance = balance
        self.account_no = account_no

    def debit(self, amount):
        self.balance -= amount
        print(amount, "has been debited ", "your current balance after debit is", self.total_bal())

    def credit(self, amount):
        self.balance += amount
        print(amount, "has been credited ", "your current balance after Credit is", self.total_bal())    

    def total_bal(self):
        return self.balance    

acc = Account(12000, 123097) 
acc.debit(1000)
acc.credit(5000)
#Create methods for debit, credit & printing the balance.

