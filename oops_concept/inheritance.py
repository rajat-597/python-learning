#single inheritance
"""
class Person:
    def __init__(self, name):
        self.name = name

class Employee(Person):
    def emp_role(self):
        return f"{self.name} is a QA Analyst"     

e1 = Employee("Rajat")
print(e1.emp_role())    
"""

# Multiple inheritance 
class Person:
    def __init__(self, name):
        self.name = name

class Job:
    def __init__(self, salary):
        self.salary = salary

class Employee(Person, Job):
    def __init__(self, name, salary):
        Person.__init__(self,name)       
        Job.__init__(self,salary)

    def details(self):
        return f"{self.name} earns {self.salary} per month"     

e2 = Employee("Charlie", 56000)        
print(e2.details())

# multilevel inehritance
class Animal:
    def speak(self):
        return f"Animal make sounds"

class Mammal(Animal):
    def has_hair(self):
        return f"Mammal has hair or fur"

class Dog(Mammal):
    def bark(self):
        return f"Dog barks boww boww"                

d = Dog()
print(d.speak())
print(d.has_hair())
print(d.bark())

# Hierarchical 

class Person:
    def __init__(self, name):
        self.name = name

class Employee(Person):  
    def role(self):
        print(self.name, "works as an employee")

class Intern(Person):  
    def role(self):
        print(self.name, "is an intern")

emp = Employee("David")
emp.role()

intern = Intern("Eva")
intern.role()