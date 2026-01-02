import math
# polymorphism in function

def multiple(a,b):
    return a * b 

print(multiple('g' , 5)) # ggggg

# Function returning multiple value

def circle(r):
    area = math.pi * r**2
    perimeter = 2 * math.pi * r 
    return area, perimeter

a, p = circle(4)
print(f"Area : {round(a,2)} perimeter : {round(p,2)}")   # Area : 50.27 perimeter : 25.13 

# Arguments
# greet user, if no name given provide default value
def greet(name = "Rajat"):
    print(f"Hello {name}") 

greet("Satyam")    # Hello Satyam

# use lambda functions to find cube

cube = lambda x : x**3

print(cube(2)) # 8

# positional arguments
def nameAge(name, age):
    print(f"Hi, I am {name} and My age is {age}")
    
print("Case-1:")
nameAge("Suraj", 27) # Hi, I am Suraj and My age is 27

print("\nCase-2:")
nameAge(27, "Suraj") # Hi, I am 27 and My age is Suraj

# keyword arguments
def kwnameAge(name, age):
    print(f"Hi, I am {name} and My age is {age}") 

print("Case-1:")
kwnameAge(name = "Rajat", age = 28) # Hi, I am Rajat and My age is 28

print("Case-2:")
kwnameAge(age = 28, name = "Rajat") # Hi, I am Rajat and My age is 28

# arbitary arguments

def fun(*args):
    print("value for args ", args) # value for args  (1, 2, 3, 4, 5)
    return sum(args)

print(fun(1,2,3,4,5))    # 15

def fun2(**kwargs):
    print("value of kwargs ", kwargs) # value of kwargs  {'age': 28, 'name': 'Rajat'}
    for k,v in kwargs.items():
        print(k, v) # age 28 name Rajat

fun2(age = 28, name = "Rajat")    

def multiply(*args):
    result = 1
    for num in args:
        result = result * num        
    return result

print(multiply(2,3,4,5)) # 120

def sample(a, b, *args, c=10, **kwargs):
    print(a, b, args, c, kwargs) # 1 2 (3, 4, 5) 20 {'x': 100, 'y': 200}

sample(1, 2, 3, 4, 5, c=20, x=100, y=200)

# recursion (A funtion calls another function)

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(4)) # 24   

# closure concepts (# inner function)

def outer_function(name):
    def inner_function():
        print(f"hello {name}")
    return inner_function

greet = outer_function("rajat")
greet()  # hello rajat      
greet()  # hello rajat

# another closure example
def multiplier(factor):
    def multiply_by(num):
        return factor * num
    return multiply_by

double = multiplier(5)
print(double(2))      

# inner function
def fun1(msg):  # outer function
    def fun2():  # inner function
        print(msg)  # access variable from outer scope
    fun2()

fun1("Hello")

# function used as variable

def sum(a,b):
    return a+b


mysum = sum
print(mysum(3,4)) # 7

# passing function as arguments

def msg(name):
    return f"hello {name}"

def greet(func, name):
    return func(name)

print(greet(msg, "rajat"))  



