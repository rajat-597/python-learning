print("here we are practising OOPs concepts")

# Circle class -- create circle radius using constructor and define Area() and perimeter()

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        self.area = self.radius * self.radius 
        return self.area  

    def perimeter(self):
        self.perimeter = 2*3.14*self.radius
        return self.perimeter     


c1 = Circle(4)
print(c1.area())  # 16
print(c1.perimeter())  # 25.12   

# Employee class 

class Employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary

    def display_details(self):
        print("Role ", self.role)  
        print("Dept ", self.dept)
        print("Salart ", self.salary) 

rajat = Employee("Senior SQE", "QA", 22000) 
rajat.display_details();        