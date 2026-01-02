# adding two number

add = lambda x,y : x+y
print(add(3,4))

square = [num**2 for num in range(1,7)]
print(square)

# __init__.py

# swap two number 

def swap_num(a,b):
    a = a+b
    b = a-b
    a = a-b
    return a,b

print(swap_num(2,3))


# reverse a string

str = "Rajat kumar Sahoo"
"""
print("Reverse String ", str[::-1])

# second approach

i = len(str)-1
rev = ""
while i>=0:
    rev = rev + str[i]
    i = i- 1
print("Reverse a String ", rev)    

"""
"""
count = {}
for ch in str:
    if ch in count:
        count[ch] += 1
    else:
        count[ch] = 1

print("Frequency of Charactors ", count)  

# max num from the list
import functools
num = [3,5,7,2,9,1]
max = functools.reduce(lambda a, b : a if a>b else b, num)
print(max)


list1 = ['a','b','c','d','e']
list2 = [1,2,3,4,5]

combine = {k:v for k,v in zip(list1, list2)}
print(combine)

a,b,c,d = int(input("Enter number").split(" "))
"""

"""
# input as a list(check)

# decorator
import time

def timer(func):
    def wrapper(*args):
        start = time.time()
        func(*args)
        print("time taken by ", func.__name__, start-time.time(), 'secs')
    return wrapper

@timer
def greet():
    print("good morning") 
    time.sleep(1)       


greet()

@timer
def power(a,b):
    print(a**b)
    time.sleep(2)

power(2,3)    


# multiple inheritance

class Person:
    def __init__(self, name):
        self.name = name

class Job:
    def __init__(self, salary):
        self.salary = salary        

class Employee(Person, Job):
    def __init__(self, name, salary, id):
        self.id = id
        Person.__init__(self, name)    
        Job.__init__(self, salary)

    def emp_info(self):
        print(f"{self.name} salary is {self.salary}")

e1 = Employee("rajat", "30000", 101)
e1.emp_info()                


def addToList(val, list=[]):
    list.append(val)
    return list
list1 = addToList(1)
list2 = addToList(123,[])
list3 = addToList('a')
print ("list1 = %s" % list1) # 1
print ("list2 = %s" % list2) # 123
print ("list3 = %s" % list3) # a

"""
# take input list from the user

mylist = input("Enter lists ").split()
print(mylist)

mylist1 = list(map(int, input("Enter number lists ").split()))
print(mylist1)