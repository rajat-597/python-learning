print("We are learning advanced OOPs concepts")

"""
class Account:
    def __init__(self, acc_no, acc_pwd):
        self.acc_no = acc_no
        self.__acc_pwd = acc_pwd  # making attributes private

    def reset_pass(self):
        print(self.__acc_pwd)    

acc = Account(2276587, "abcde")
print(acc.acc_no)
#print(acc.acc_pwd) # AttributeError: 'Account' object has no attribute 'acc_pwd'
acc.reset_pass() # abcde

"""
"""
# private 
class Person:
    __name = "anonymous" # class attributes
    
    def __hello(self):
        print("Hello Person") # we cannot use it directly outside class but we can use it internally with other method which is not private

    def welcome(self):
        self.__hello()

p = Person()
p.welcome()   #Hello Person      

"""

"""
# inheritance example

class Car:
    
    color = "Red"
    def __init__(self, type):
        self.type = type

    @staticmethod
    def start():
        print("started ...")

    @staticmethod
    def stop():
        print("Stop ...")

class TataCar(Car):  # inheritance
    def __init__(self, name,type):
        super().__init__(type) # calling parent class constructor to initialze parent class attributes
        self.name = name
        super().start()  # calling parent class method

car1 = TataCar("Nexon", "diesel")
print(car1.color)  
car1.stop()              
print(car1.type)
"""

"""
# Multiple inheritance

class A:
    VarA = "welcome to class A"

class B:
    VarB = "welcome to class B"

class C(A, B):
    VarC = "welcome to class C"


c1 = C()
print(c1.VarA)
print(c1.VarB)
print(c1.VarC)

"""

"""
#class method (class decorator)

class Student:
    name = "anonymous"
    age = 25
    
    @classmethod
    def change_name(cls, name,age):
        cls.name = name
        cls.age = age

        

c1 = Student()     
c1.change_name("Rajat", 27)
print(c1.name)  
print(c1.age)

"""

# property decorator

class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        #self.percentage = str((self.phy + self.chem + self.math)/3)

   # def calc_perc(self):
   #     self.percentage = str((self.phy + self.chem + self.math)/3)
   #     return self.percentage

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math)/3)

s1 = Student(92,67,94)
#print(s1.percentage) # 84.33333333333333
#s1.chem = 88
#print(s1.percentage) # 84.33333333333333 , here value did not change even though we change the chem mark
#print(s1.calc_perc()) # 91.33333333333333

s1.chem = 89
print(s1.percentage) # 91.66666666666667


