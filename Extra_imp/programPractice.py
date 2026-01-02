"""
# Replace a substring
str = "kunmun"
print(str.replace('u', 'a'))
# Count uppercase, lowercase, digits, and special characters
str2 = "@Kunmun@jhanti#$123S"
uc = lc = d = sc = 0
for ch in str2:
    if ch.isupper():
        uc += 1
    elif ch.islower():
        lc += 1
    elif ch.isdigit():
        d += 1
    else:
        sc += 1

print("uppercase count" ,uc)   
print("lowercase count" ,lc)                    
print("digit count" ,d)                    
print("special count" ,sc)                    

# count frequency of each characters

str3 = "kunmun jhanti"
count = {}
for ch in str3:
    if ch in count:
        count[ch] += 1
    else:
        count[ch] = 1

print("Frequency of each characters ", count)  

# Remove all punctuation from a string
import string
str4 = "jhanti, is!, kunmum;"
for p in string.punctuation:
    str4 =  str4.replace(p,"")

print(str4) 

# Extracting first character from strings
words = ['apple', 'banana', 'cherry']

first_char = map(lambda ch : ch[0], words)
print(list(first_char))

# Monkey Patching 

class Dog:
    def bark(self):
        return "bhow bhow"

dog = Dog()

def new_bark(self):
    return "meow meow"

Dog.bark = new_bark

print(dog.bark()) # meow meow


with open("sample.txt", "w") as f:
    f.write("Python file handling demo\n")
    f.write("Learning is fun!")

with open("sample.txt", "r") as f:
    print(f.read())

"""
"""
import time
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        func(*args, **kwargs)
        print("time taken by ", func.__name__, start-time.time(), 'sec')
    return wrapper

@timer
def greet():
    print("Good Morning")
    time.sleep(1)

greet()    
      
@timer
def power(a,b):
    time.sleep(2)
    print(a**b)

power(2,3)


# generator

def count_up_to(n):
    for i in range(1, n+1):
        yield i*i

gen = count_up_to(5)
print(gen)
print(next(gen))        
print(next(gen))        
print(list(gen))        

# my name is rajat

str = "my name is rajat"

words = str.split(" ")
print(words)
for word in words:
    value = word[::-1]
    print(value.title(), end = " ")


"""
"""
# use of super
class Person:
    def __init__(self, name):
        self.name = name

class Employee(Person):
    def __init__(self, name, job):
        super().__init__(name)    
        self.job = job

    def emp_details(self):
        return f"{self.name} is working as {self.job} "

e1 = Employee("rajat", "QA Analyst")
print(e1.name)
print(e1.job)
print(e1.emp_details())                        

# Abstraction

from abc import ABC, abstractmethod
class Dog(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def get_info(self):
        pass

    def greet(self):
        print(f"Hello {self.name}, Hope you are doing good ")

class LabraDog(Dog):
    def get_info(self):
        return "Hi There"

d = LabraDog("Alex")
d.greet()
print(d.get_info())                   

"""
# Encapsulation

class Person:
    def __init__(self, name, gender, age):
        self.name = name
        self._gender = gender
        self.__age = age

    def get_info(self):
            print(f"my name is {self.name}, and i am {self._gender}, and my age is {self.__age}")

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age")

p = Person("Rajat", "male", 25)
p.get_info()  
print(p.name)
print(p._gender)
print(p.get_age())
print(p.__age)                          