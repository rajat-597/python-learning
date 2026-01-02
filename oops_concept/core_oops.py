# super()

class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        return f"My name is {self.name}"  

class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    def show_info(self):
        super().show_name()
        return f"and my salary is {self.salary}  "            

e = Employee("Rajat", 45000)    
print(e.show_name())    
print(e.show_info())

# static method
class Math:
    @staticmethod
    def add(a, b):
        return a + b

print(Math.add(5, 3))  # Call on class
m = Math()
print(m.add(10, 7))    # Call on object


# classmethod

class Employee:
    company = "xyz_lmt."

    def __init__(self,name):
        self.name = name

    @classmethod
    def set_company(cls, new_company):
        cls.company = new_company    

    @classmethod
    def create_emp(cls,name):
        return cls(name) # alternative constructor


emp = Employee.create_emp("rajat")
print(emp.name)        # rajat
print(Employee.company) # xyz_lmt.

# set company name
emp.set_company("Mindfire LLP Solutions")
print(Employee.company) # Mindfire LLP Solutions
     